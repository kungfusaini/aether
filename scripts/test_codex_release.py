"""Read-only checks: the broad rollout must never own the Codex release."""
import json
from pathlib import Path
import subprocess
import unittest

ROOT = Path(__file__).resolve().parents[1]


class CodexBoundary(unittest.TestCase):
    def test_broad_workflow_does_not_trigger_build_pull_or_deploy_codex(self):
        workflow = (ROOT / '.github/workflows/deploy.yml').read_text()
        self.assertNotIn('arcanecodex', workflow)
        self.assertNotIn('repository_dispatch:', workflow)
        # Other services retain their existing trigger and deployment commands.
        self.assertIn('branches: [ main ]', workflow)
        self.assertIn('--scale gateway=1 gateway', workflow)
        self.assertIn('--scale vulkan=1 vulkan', workflow)

    def test_production_codex_is_digest_pinned_without_source_or_host_ports(self):
        command = ['docker', 'compose', '--env-file', '/dev/null']
        for file in ('docker-compose.yml', 'docker-compose-prod.yml', 'docker-compose-mailcow.yml', 'docker-compose-plausible.yml'):
            command.extend(['-f', str(ROOT / file)])
        command.extend(['config', '--no-interpolate', '--format', 'json'])
        config = json.loads(subprocess.check_output(command))
        codex = config['services']['arcanecodex']
        self.assertRegex(codex['image'], r'^ghcr\.io/kungfusaini/arcanecodex@sha256:[0-9a-f]{64}$')
        self.assertEqual(codex['container_name'], 'arcanecodex')
        self.assertEqual(set(codex['networks']), {'aether-network'})
        self.assertEqual(codex['restart'], 'unless-stopped')
        self.assertEqual(codex['platform'], 'linux/arm64')
        self.assertTrue(codex['read_only'])
        self.assertEqual(codex['entrypoint'], ['nginx'])
        self.assertEqual(codex['command'], ['-g', 'daemon off;'])
        self.assertEqual(set(codex['tmpfs']), {'/var/cache/nginx','/var/run','/tmp'})
        self.assertEqual(codex['security_opt'], ['no-new-privileges:true'])
        for key in ('build', 'volumes', 'ports', 'depends_on', 'environment'):
            self.assertFalse(codex.get(key), key)


if __name__ == '__main__':
    unittest.main()
