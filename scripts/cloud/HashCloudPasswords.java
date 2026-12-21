import java.io.BufferedReader;
import java.io.InputStreamReader;
import java.nio.charset.StandardCharsets;
import java.util.ArrayList;
import org.springframework.security.crypto.bcrypt.BCrypt;

/** Local operator utility only. Passwords enter via stdin, never command arguments. */
class HashCloudPasswords {
    public static void main(String[] args) {
        try {
            if (args.length != 0) throw new IllegalArgumentException();
            var values = new ArrayList<String>();
            var input = new BufferedReader(new InputStreamReader(System.in, StandardCharsets.UTF_8));
            String value;
            while ((value = input.readLine()) != null) {
                if (values.size() >= 8 || !value.matches("Cloud-Aa1![A-Za-z0-9_-]{32}")) throw new IllegalArgumentException();
                values.add(value);
            }
            if (values.size() != 8) throw new IllegalArgumentException();
            for (String password : values) {
                String hash = BCrypt.hashpw(password, BCrypt.gensalt(12));
                if (!BCrypt.checkpw(password, hash)) throw new IllegalStateException();
                System.out.println(hash);
            }
        } catch (Exception error) {
            System.err.println("Local password hashing refused; raw diagnostics suppressed.");
            System.exit(1);
        }
    }
}
