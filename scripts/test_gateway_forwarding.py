"""Verify proxy-IP behavior against the existing packaged Gateway/Spring classes."""
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import unittest
import zipfile

REPO = Path(__file__).resolve().parents[1]
SOURCE = r'''
import java.net.InetSocketAddress;
import java.time.Duration;
import com.sahha.gateway.filter.GatewayRequestContextFilter;
import org.springframework.mock.http.server.reactive.MockServerHttpRequest;
import org.springframework.mock.web.server.MockServerWebExchange;
import org.springframework.web.server.adapter.ForwardedHeaderTransformer;
import org.springframework.http.server.reactive.ReactorHttpHandlerAdapter;
import reactor.netty.http.server.HttpServer;
import reactor.netty.http.client.HttpClient;
import reactor.core.publisher.Mono;

public class ForwardingContract {
    static void check(boolean condition) {
        if (!condition) throw new IllegalStateException("Proxy/client-IP contract failed");
    }
    public static void main(String[] args) {
        var original = MockServerHttpRequest.get("http://127.0.0.1:8079/api/v1/auth/login")
            .remoteAddress(new InetSocketAddress("127.0.0.1", 41234))
            .header("X-Forwarded-For", "198.51.100.24")
            .header("X-Forwarded-Proto", "https")
            .header("X-Forwarded-Host", "sahha-demo-fares.spaincentral.cloudapp.azure.com")
            .header("X-Forwarded-Port", "443")
            .header("X-Sahha-Client-IP", "203.0.113.99")
            .build();
        var filter = new GatewayRequestContextFilter();
        filter.filter(MockServerWebExchange.from(original), exchange -> {
            check("127.0.0.1".equals(exchange.getRequest().getHeaders().getFirst("X-Sahha-Client-IP")));
            return Mono.empty();
        }).block(Duration.ofSeconds(3));
        var forwarded = new ForwardedHeaderTransformer().apply(original);
        check("https".equals(forwarded.getURI().getScheme()));
        check(forwarded.getRemoteAddress().isUnresolved());
        var exchange = MockServerWebExchange.from(original).mutate().request(forwarded).build();
        filter.filter(exchange, next -> {
            var headers = next.getRequest().getHeaders();
            check("unavailable".equals(headers.getFirst("X-Sahha-Client-IP")));
            return Mono.empty();
        }).block(Duration.ofSeconds(3));
        var server = HttpServer.create().host("127.0.0.1").port(0).forwarded(true)
            .handle(new ReactorHttpHandlerAdapter((inbound, response) -> {
                check("https".equals(inbound.getURI().getScheme()));
                var incoming = MockServerWebExchange.from(original).mutate().request(inbound).build();
                return filter.filter(incoming, next -> {
                    var headers = next.getRequest().getHeaders();
                    check("198.51.100.24".equals(headers.getFirst("X-Sahha-Client-IP")));
                    check(headers.getFirst("X-Forwarded-For") == null);
                    check(headers.getFirst("X-Forwarded-Proto") == null);
                    check(headers.getFirst("Forwarded") == null);
                    return Mono.empty();
                }).then(response.writeWith(Mono.just(response.bufferFactory().wrap("verified".getBytes()))));
            })).bindNow(Duration.ofSeconds(5));
        try {
            var result = HttpClient.create().host("127.0.0.1").port(server.port())
                .headers(headers -> {
                    headers.set("X-Forwarded-For", "198.51.100.24");
                    headers.set("X-Forwarded-Proto", "https");
                    headers.set("X-Forwarded-Host", "sahha-demo-fares.spaincentral.cloudapp.azure.com");
                    headers.set("X-Forwarded-Port", "443");
                    headers.set("X-Sahha-Client-IP", "203.0.113.99");
                }).get().uri("/api/v1/auth/login")
                .responseSingle((response, body) -> body.asString()).block(Duration.ofSeconds(5));
            check("verified".equals(result));
        } finally {
            server.disposeNow();
        }
        System.out.println("PASS: native Netty forwarding and packaged Gateway preserve sanitised external IP and remove forged client headers.");
    }
}
'''


class Forwarding(unittest.TestCase):
    def test_packaged_gateway_native_netty_forwarding_and_framework_regression(self):
        java = shutil.which('java')
        jar = REPO/'api-gateway/target/api-gateway-0.0.1-SNAPSHOT.jar'
        if not java or not jar.is_file():
            self.skipTest('Existing packaged Gateway and Java 21 required')
        state = REPO/'infrastructure/.state/forwarding-tests'
        state.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(prefix='fixture-', dir=state) as temporary:
            root = Path(temporary)
            libraries = root/'lib'
            libraries.mkdir()
            with zipfile.ZipFile(jar) as archive:
                names = archive.namelist()
                core = next(name for name in names if re.fullmatch(r'BOOT-INF/lib/spring-core-[0-9.]+\.jar', name))
                version = Path(core).name.removeprefix('spring-core-').removesuffix('.jar')
                spring_test = Path.home()/'.m2/repository/org/springframework/spring-test'/version/('spring-test-'+version+'.jar')
                if not spring_test.is_file():
                    self.skipTest('Matching cached Spring test library is required')
                for name in names:
                    if re.fullmatch(r'BOOT-INF/lib/[A-Za-z0-9_.+-]+\.jar', name):
                        with archive.open(name) as source, (libraries/Path(name).name).open('xb') as target:
                            shutil.copyfileobj(source, target)
                relative = Path('com/sahha/gateway/filter/GatewayRequestContextFilter.class')
                with zipfile.ZipFile(libraries/'gateway-context.jar', 'w') as context:
                    context.writestr(relative.as_posix(), archive.read('BOOT-INF/classes/'+relative.as_posix()))
            source = root/'ForwardingContract.java'
            source.write_text(SOURCE, encoding='ascii')
            environment = dict(os.environ)
            for name in ('JAVA_TOOL_OPTIONS', 'JDK_JAVA_OPTIONS', '_JAVA_OPTIONS'):
                environment.pop(name, None)
            classpath = os.pathsep.join((str(libraries/'*'), str(spring_test)))
            result = subprocess.run([java, '--class-path', classpath,
                                     str(source)], capture_output=True, text=True, timeout=60, env=environment)
            self.assertEqual(result.returncode, 0, result.stdout+'\n'+result.stderr)
            self.assertIn('PASS: native Netty forwarding', result.stdout)
            print(result.stdout.strip())


if __name__ == '__main__':
    unittest.main()
