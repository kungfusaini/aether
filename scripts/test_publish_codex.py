import hashlib
import importlib.util
import json
from pathlib import Path
import tarfile
import tempfile
import io
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('publisher', ROOT / 'scripts/publish-codex-accepted.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class PublisherBoundary(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.lock = json.loads(module.LOCK.read_text())
        self.config = {'os':'linux','architecture':'arm64','config':{'Entrypoint':['nginx'],'Labels':{'org.opencontainers.image.revision':self.lock['codeCommit'],'dev.arcanecodex.artifact-manifest':self.lock['artifactManifestHash']}}}

    def archive(self, config=None):
        data = json.dumps(config or self.config).encode()
        self.lock['imageConfigId'] = 'sha256:' + hashlib.sha256(data).hexdigest()
        archive = self.root / 'image.tar'
        with tarfile.open(archive, 'w') as output:
            for name, content in [('config.json',data),('manifest.json',json.dumps([{'Config':'config.json','RepoTags':['arcane-codex-cutover:test'],'Layers':[]}]).encode())]:
                info = tarfile.TarInfo(name);info.size=len(content);output.addfile(info,io.BytesIO(content))
        self.lock['archiveSha256'] = hashlib.sha256(archive.read_bytes()).hexdigest()
        return archive

    def test_exact_archive_and_drift(self):
        archive = self.archive()
        self.assertEqual(module.verify_archive(archive,self.lock),self.config)
        with archive.open('ab') as output: output.write(b'drift')
        with self.assertRaises(ValueError): module.verify_archive(archive,self.lock)

    def test_platform_revision_manifest_and_entrypoint_fail_closed(self):
        for change in ('platform','revision','manifest','entrypoint'):
            config = json.loads(json.dumps(self.config))
            if change == 'platform': config['architecture']='amd64'
            if change == 'revision': config['config']['Labels']['org.opencontainers.image.revision']='0'*40
            if change == 'manifest': config['config']['Labels']['dev.arcanecodex.artifact-manifest']='0'*64
            if change == 'entrypoint': config['config']['Entrypoint']=['sh']
            with self.subTest(change=change):
                archive=self.archive(config)
                with self.assertRaises(ValueError):module.verify_archive(archive,self.lock)

    def test_no_local_or_automatic_publication(self):
        with patch.dict(module.os.environ,{},clear=True):
            with self.assertRaises(ValueError): module.publish(self.root/'never-created',self.lock)
        self.assertFalse((self.root/'never-created').exists())

    def test_hugo_must_be_running_and_not_restarting_or_paused(self):
        state = {'image':self.lock['oldHugoImageId'],'running':True,'restarting':False,'paused':False,'status':'running'}
        module.require_hugo_state(state,self.lock['oldHugoImageId'])
        for change in ({'running':False,'status':'exited'},{'restarting':True,'status':'restarting'},{'paused':True,'status':'paused'},{'image':'sha256:'+'0'*64}):
            with self.subTest(change=change):
                with self.assertRaises(ValueError): module.require_hugo_state({**state,**change},self.lock['oldHugoImageId'])

    def test_remote_auth_has_independent_lifetime_and_cleanup_before_receipt(self):
        source=(ROOT/'scripts/publish-codex-accepted.py').read_text()
        self.assertIn('--property=RuntimeMaxSec=240',source)
        self.assertIn('--property=KillMode=control-group',source)
        self.assertIn('--property=ExecStopPost=/usr/bin/rm -rf -- ',source)
        self.assertLess(source.index("ssh('test ! -e ' + remote_auth)"),source.index("(output / 'publication.json').write_text"))
        self.assertLess(source.index('remove_registry_auth(auth)'),source.index("(output / 'publication.json').write_text"))

    def test_auth_is_only_in_private_task_file_and_removed(self):
        auth=self.root/'auth';auth.mkdir(mode=0o700)
        module.write_registry_auth(auth,'test-actor',b'not-a-real-token')
        content=json.loads((auth/'config.json').read_text())
        self.assertEqual(set(content),{'auths'})
        self.assertEqual((auth/'config.json').stat().st_mode & 0o777,0o600)
        module.remove_registry_auth(auth)
        self.assertFalse(auth.exists())

    def test_only_codex_digest_reference(self):
        self.assertEqual(module.reference_for(self.lock,'sha256:'+'a'*64),self.lock['repository']+'@sha256:'+'a'*64)
        for bad in ('latest','sha256:'+'g'*64,'sha256:'+'a'*64+'\n'):
            with self.assertRaises(ValueError):module.reference_for(self.lock,bad)
        with self.assertRaises(ValueError):module.reference_for({**self.lock,'repository':'ghcr.io/kungfusaini/vulkan'},'sha256:'+'a'*64)

    def test_manual_workflow_has_separate_registry_permission_and_no_cutover(self):
        workflow=(ROOT/'.github/workflows/publish-codex-accepted.yml').read_text()
        self.assertIn('workflow_dispatch:',workflow)
        self.assertIn('packages: write',workflow)
        self.assertNotIn('\n  push:',workflow)
        self.assertNotIn('repository_dispatch:',workflow)
        source=(ROOT/'scripts/publish-codex-accepted.py').read_text()
        self.assertNotIn("'docker', 'compose'",source)
        self.assertNotIn('nginx -s',source)
        self.assertIn('StrictHostKeyChecking=yes',source)
        self.assertIn('write_registry_auth(auth, actor, token)',source)
        self.assertNotIn('delete:packages',workflow)


if __name__=='__main__':unittest.main()
