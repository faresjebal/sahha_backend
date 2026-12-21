"""Exercise the exact inline pipeline packer/validator using synthetic fixtures."""
import ast
from contextlib import contextmanager
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import textwrap
import types
import unittest
from unittest.mock import patch
import zipfile

REPO = Path(__file__).resolve().parents[1]
FIXTURES = REPO / 'infrastructure/.state/pipeline-validation/fixtures'
YAML = (REPO / 'azure-pipelines.yml').read_text(encoding='utf-8')
SCRIPTS = [textwrap.dedent(match.group(2)) for match in re.finditer(
    r"^([ ]*)python3 - <<'PY'\n(.*?)^\1PY[ ]*$", YAML, re.MULTILINE | re.DOTALL)]
PACKER = next(code for code in SCRIPTS if 'import zipfile' in code)
VALIDATOR = next(code for code in SCRIPTS if 'def validate_release(' in code)
BOOTSTRAP = next(code for code in SCRIPTS if 'from pathlib import Path' in code and "pg/'initdb'" in code)
CLEANUP = next(code for code in SCRIPTS if 'CI cleanup refused' in code)
COMMIT = 'a' * 40
BUILD_ID = '123'
BRANCH = 'refs/heads/feature/organisation-service'
MODULES = ['discovery-server', 'config-server', 'api-gateway'] + [name + '-service' for name in
    'auth organisation patient scheduling clinical communication notification file audit'.split()]


def validator():
    namespace = {'__name__': 'pipeline_validation_test'}
    # pwd is a Unix-only dependency of main(); validate_release is platform neutral.
    with patch.dict(sys.modules, {'pwd': types.ModuleType('pwd')}):
        exec(compile(VALIDATOR, 'pipeline-validator', 'exec'), namespace)
    return namespace['validate_release']


@contextmanager
def fixture():
    FIXTURES.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='fixture-', dir=FIXTURES) as temporary:
        root = Path(temporary).resolve()
        assert root.is_relative_to(FIXTURES.resolve())
        yield root


def create_release(root):
    files = []
    for name in [f'backend/{module}.jar' for module in MODULES] + ['frontend/index.html', 'frontend/assets/app.js']:
        path = root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        payload = ('synthetic ' + name).encode()
        path.write_bytes(payload)
        files.append({'path': name, 'size': len(payload), 'sha256': hashlib.sha256(payload).hexdigest()})
    manifest = {'schema': 'sahha-release-v1', 'release_id': f'b{BUILD_ID}-{COMMIT[:12]}',
                'source_commit': COMMIT, 'source_branch': BRANCH, 'build_id': BUILD_ID, 'files': files}
    save_manifest(root, manifest)
    return manifest


def save_manifest(root, manifest):
    (root/'manifest.json').write_text(json.dumps(manifest), encoding='utf-8')


def run_script(code, cwd, **env):
    return subprocess.run([sys.executable, '-c', code], cwd=cwd,
                          env={**os.environ, **env}, capture_output=True, text=True, timeout=30)


class PipelineTests(unittest.TestCase):
    def setUp(self):
        self.environ = patch.dict(os.environ, {'BUILD_SOURCEBRANCH': BRANCH})
        self.environ.start()
        self.addCleanup(self.environ.stop)
        self.validate = validator()

    def test_all_inline_python_is_syntax_valid(self):
        self.assertEqual(len(SCRIPTS), 4)
        for code in SCRIPTS:
            ast.parse(code)

    def test_valid_release_binds_complete_backend_frontend_and_provenance(self):
        with fixture() as root:
            create_release(root)
            self.assertEqual(self.validate(root, COMMIT, BUILD_ID), f'b{BUILD_ID}-{COMMIT[:12]}')

    def test_changed_artifact_bytes_fail_checksum_validation(self):
        with fixture() as root:
            create_release(root)
            (root/'backend/auth-service.jar').write_bytes(b'tampered')
            with self.assertRaisesRegex(ValueError, 'checksum|size'):
                self.validate(root, COMMIT, BUILD_ID)

    def test_wrong_provenance_fields_fail(self):
        with fixture() as root:
            manifest = create_release(root)
            for field in ('schema', 'release_id', 'source_commit', 'source_branch', 'build_id'):
                with self.subTest(field=field):
                    save_manifest(root, {**manifest, field: 'unexpected'})
                    with self.assertRaisesRegex(ValueError, 'provenance'):
                        self.validate(root, COMMIT, BUILD_ID)

    def test_duplicate_manifest_entry_fails(self):
        with fixture() as root:
            manifest = create_release(root)
            manifest['files'].append(manifest['files'][0])
            save_manifest(root, manifest)
            with self.assertRaisesRegex(ValueError, 'duplicate'):
                self.validate(root, COMMIT, BUILD_ID)

    def test_path_traversal_noncanonical_and_hidden_inputs_fail(self):
        with fixture() as root:
            manifest = create_release(root)
            for name in ('../outside', '/etc/passwd', 'frontend/../../outside', 'frontend\\index.html',
                         'frontend/./index.html', 'frontend/.env', 'frontend/.private/data.json', 'frontend/app.map'):
                with self.subTest(name=name):
                    entry = {'path': name, 'size': 1, 'sha256': 'a' * 64}
                    save_manifest(root, {**manifest, 'files': manifest['files'] + [entry]})
                    with self.assertRaises(ValueError):
                        self.validate(root, COMMIT, BUILD_ID)

    def test_unlisted_files_fail_even_when_all_checksums_match(self):
        with fixture() as root:
            create_release(root)
            (root/'unexpected.txt').write_text('synthetic')
            with self.assertRaisesRegex(ValueError, 'unlisted'):
                self.validate(root, COMMIT, BUILD_ID)

    def test_required_backend_and_frontend_cannot_be_removed(self):
        for name in ('backend/auth-service.jar', 'frontend/index.html'):
            with self.subTest(name=name), fixture() as root:
                manifest = create_release(root)
                (root/name).unlink()
                manifest['files'] = [entry for entry in manifest['files'] if entry['path'] != name]
                save_manifest(root, manifest)
                with self.assertRaisesRegex(ValueError, 'incomplete'):
                    self.validate(root, COMMIT, BUILD_ID)

    def test_invalid_manifest_structures_fail(self):
        with fixture() as root:
            manifest = create_release(root)
            for invalid in ([], {**manifest, 'files': None}, {**manifest, 'files': [None]},
                            {**manifest, 'files': [{'path': 123}]}):
                with self.subTest(invalid=type(invalid).__name__):
                    save_manifest(root, invalid)
                    with self.assertRaises(ValueError):
                        self.validate(root, COMMIT, BUILD_ID)

    def test_symlink_files_fail(self):
        with fixture() as root:
            create_release(root)
            try:
                (root/'frontend/link.js').symlink_to(root/'frontend/assets/app.js')
            except OSError:
                self.skipTest('Symlink creation is unavailable for this Windows account.')
            with self.assertRaisesRegex(ValueError, 'Symbolic'):
                self.validate(root, COMMIT, BUILD_ID)

    def test_hosted_bootstrap_and_cleanup_refuse_local_execution_before_writes(self):
        with fixture() as root:
            for code in (BOOTSTRAP, CLEANUP):
                result = run_script(code, root, TF_BUILD='False', AGENT_TEMPDIRECTORY=str(root))
                self.assertNotEqual(result.returncode, 0)
                self.assertIn('STOP:', result.stderr)
                self.assertFalse((root/'sahha-ci').exists())

    def test_packer_creates_exact_contract_and_excludes_private_repository_files(self):
        with fixture() as root:
            for module in MODULES:
                target = root/module/'target'
                target.mkdir(parents=True)
                with zipfile.ZipFile(target/(module+'-0.0.1-SNAPSHOT.jar'), 'w') as jar:
                    jar.writestr('META-INF/MANIFEST.MF',
                                 'Main-Class: org.springframework.boot.loader.launch.JarLauncher\n'
                                 'Start-Class: com.sahha.synthetic.Application\n')
            frontend = root/'frontend/dist'
            frontend.mkdir(parents=True)
            (frontend/'index.html').write_text('<html>synthetic</html>')
            (root/'.env.database.local').write_text('PRIVATE_TEST_SENTINEL=do-not-publish')
            output = root/'artifacts'
            result = run_script(PACKER, root, BUILD_SOURCEVERSION=COMMIT, BUILD_BUILDID=BUILD_ID,
                                BUILD_SOURCEBRANCH=BRANCH, BUILD_ARTIFACTSTAGINGDIRECTORY=str(output))
            self.assertEqual(result.returncode, 0, result.stderr)
            release = output/'sahha-release'
            manifest = json.loads((release/'manifest.json').read_text())
            self.assertEqual(len([entry for entry in manifest['files'] if entry['path'].startswith('backend/')]), 12)
            self.assertFalse((release/'.env.database.local').exists())
            self.assertEqual(self.validate(release, COMMIT, BUILD_ID), f'b{BUILD_ID}-{COMMIT[:12]}')


if __name__ == '__main__':
    unittest.main(verbosity=2)
