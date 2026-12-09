#!/usr/bin/env python3
"""Manual registry delivery of the accepted image. Never updates live services."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shlex
import subprocess
import tarfile
from codex_registry_pull import require_hugo_state, state_command, write_registry_auth, remove_registry_auth

LOCK = Path(__file__).with_name('codex-accepted-release.json')


def verify_archive(archive, lock):
    digest = hashlib.sha256()
    with archive.open('rb') as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b''): digest.update(chunk)
    if digest.hexdigest() != lock['archiveSha256']: raise ValueError('Archive hash differs')
    with tarfile.open(archive) as source:
        manifest = json.load(source.extractfile('manifest.json'))
        if len(manifest) != 1: raise ValueError('Require one image')
        config_bytes = source.extractfile(manifest[0]['Config']).read()
        config = json.loads(config_bytes)
        if 'sha256:' + hashlib.sha256(config_bytes).hexdigest() != lock['imageConfigId']: raise ValueError('Image config differs')
        if config['os'] + '/' + config['architecture'] != lock['platform']: raise ValueError('Image platform differs')
        labels = config['config']['Labels']
        if labels.get('org.opencontainers.image.revision') != lock['codeCommit'] or labels.get('dev.arcanecodex.artifact-manifest') != lock['artifactManifestHash']:
            raise ValueError('Image source/acceptance differs')
        if config['config']['Entrypoint'] != ['nginx']: raise ValueError('Unexpected entrypoint')
        return config


def run(args, *, data=None, env=None):
    # Credentials use private files/stdin, never command arguments or receipts.
    result = subprocess.run(args, input=data, stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=env)
    if result.returncode:
        # Do not echo authentication input or the entire environment on failure.
        raise RuntimeError(f'{args[0]} failed ({result.returncode}): ' + result.stderr.decode(errors='replace')[-4000:])
    return result.stdout.decode()


def reference_for(lock, digest):
    if not re.fullmatch(r'sha256:[0-9a-f]{64}', digest): raise ValueError('Invalid registry digest')
    if lock['repository'] != 'ghcr.io/kungfusaini/arcanecodex': raise ValueError('Unapproved image repository')
    return lock['repository'] + '@' + digest


def publish(work, lock):
    reference_for(lock, 'sha256:' + '0' * 64)
    if not re.fullmatch(r'accepted-[0-9a-f]{7}-[0-9]{8}', lock['tag']): raise ValueError('Require unique accepted-release tag')
    if not re.fullmatch(r'/var/www/containers/\.codex-release/20[0-9]{6}-[A-Za-z0-9_-]+/accepted/image\.tar', lock['archive']): raise ValueError('Unapproved archive path')
    required = {'GITHUB_ACTIONS': 'true', 'GITHUB_EVENT_NAME': 'workflow_dispatch', 'GITHUB_REF': 'refs/heads/main', 'GITHUB_REPOSITORY': 'kungfusaini/aether'}
    if any(os.environ.get(k) != v for k, v in required.items()): raise ValueError('Manual trusted Aether workflow only')
    host, user = os.environ['AETHER_HOST'], os.environ['AETHER_USER']
    if not re.fullmatch(r'[A-Za-z0-9.-]+', host) or not re.fullmatch(r'[A-Za-z0-9_-]+', user): raise ValueError('Invalid SSH endpoint')
    actor = os.environ['GITHUB_ACTOR']
    if not re.fullmatch(r'[A-Za-z0-9-]+', actor): raise ValueError('Invalid registry actor')
    token = os.environ['REGISTRY_TOKEN'].encode()
    run_id = os.environ['GITHUB_RUN_ID']
    if not re.fullmatch(r'[0-9]+', run_id): raise ValueError('Invalid run identity')
    work.mkdir(mode=0o700, parents=True, exist_ok=False)
    output = work / 'output'; output.mkdir()
    key = Path(os.environ['CODEX_SSH_KEY_FILE'])
    if key.stat().st_mode & 0o077: raise ValueError('SSH key permissions too broad')
    known = work / 'known_hosts'
    known.write_text('codex-aether-approved ' + lock['sshHostKey'] + '\n')
    options = ['-i', str(key), '-o', 'BatchMode=yes', '-o', 'IdentitiesOnly=yes', '-o', 'StrictHostKeyChecking=yes', '-o', 'HostKeyAlias=codex-aether-approved', '-o', 'HostKeyAlgorithms=ssh-ed25519', '-o', f'UserKnownHostsFile={known}', '-o', 'ConnectTimeout=15', '-o', 'ForwardAgent=no']
    target = f'{user}@{host}'
    def ssh(command, data=None): return run(['ssh', *options, target, command], data=data)
    def hugo():
        require_hugo_state(json.loads(ssh(shlex.join(state_command()))), lock['oldHugoImageId'])
    hugo()
    archive = work / 'image.tar'
    run(['scp', *options, f'{target}:{lock["archive"]}', str(archive)])
    verify_archive(archive, lock)
    run(['docker', 'load', '--input', str(archive)])
    image = json.loads(run(['docker', 'image', 'inspect', lock['imageConfigId']]))[0]
    if image['Os'] + '/' + image['Architecture'] != lock['platform']: raise ValueError('Loaded image differs')
    # A config ID binds layers; additionally check the exact served configuration.
    container = f'codex-publish-inspect-{run_id}'
    run(['docker', 'create', '--name', container, '--network', 'none', lock['imageConfigId']])
    config = work / 'nginx.conf'
    run(['docker', 'cp', container + ':/etc/nginx/conf.d/default.conf', str(config)])
    if hashlib.sha256(config.read_bytes()).hexdigest() != lock['packagedNginxConfigHash']: raise ValueError('Packaged Nginx differs')
    auth = work / 'registry-auth'; auth.mkdir(mode=0o700)
    docker = ['docker', '--config', str(auth)]
    remote_auth = '/run/codex-registry-' + run_id
    receipt = None
    try:
        write_registry_auth(auth, actor, token)
        tag = lock['repository'] + ':' + lock['tag']
        # Never overwrite a pre-existing release tag, even on an accidental rerun.
        probe = subprocess.run([*docker, 'manifest', 'inspect', tag], capture_output=True)
        if probe.returncode == 0: raise ValueError('Release tag already exists; inspect rather than overwrite')
        error = probe.stderr.decode().lower()
        if not any(text in error for text in ('manifest unknown', 'no such manifest', 'not found')):
            raise RuntimeError('Cannot establish release-tag absence: ' + error[-2000:])
        run(['docker', 'tag', lock['imageConfigId'], tag])
        push_log = run([*docker, 'push', tag])
        (output / 'registry-push.log').write_text(push_log)
        inspect = json.loads(run(['docker', 'image', 'inspect', tag]))[0]
        refs = [value for value in inspect.get('RepoDigests', []) if value.startswith(lock['repository'] + '@sha256:')]
        if len(refs) != 1: raise ValueError('Ambiguous pushed digest')
        reference = reference_for(lock, refs[0].split('@', 1)[1])
        manifest = json.loads(run([*docker, 'manifest', 'inspect', reference]))
        if manifest.get('config', {}).get('digest') != lock['imageConfigId']: raise ValueError('Registry config differs')
        # PID1 bounds the entire login/pull process group and guarantees cleanup
        # even if the runner, SSH connection or Python process disappears.
        remote_source = Path(__file__).with_name('codex_registry_pull.py').read_text()
        command = ['systemd-run', '--quiet', '--pipe', '--wait', '--collect',
                   '--unit=codex-registry-pull-' + run_id,
                   '--property=RuntimeMaxSec=240', '--property=TimeoutStopSec=15',
                   '--property=KillMode=control-group',
                   '--property=ExecStopPost=/usr/bin/rm -rf -- ' + remote_auth,
                   '/usr/bin/python3', '-c', remote_source, reference,
                   lock['imageConfigId'], lock['oldHugoImageId'], remote_auth, actor]
        delivered = json.loads(ssh(shlex.join(command), data=token))
        if delivered != {'serverPulled': True, 'authenticationRemoved': True, 'hugoRunning': True}: raise ValueError('Incomplete remote delivery')
        ssh('test ! -e ' + remote_auth)
        hugo()
        receipt = {'image': reference, 'imageConfigId': lock['imageConfigId'], 'codeCommit': lock['codeCommit'], 'artifactManifestHash': lock['artifactManifestHash'], 'packagedNginxConfigHash': lock['packagedNginxConfigHash'], 'archiveSha256': lock['archiveSha256'], 'platform': lock['platform'], 'serverPulled': True, 'remoteAuthenticationRemoved': True, 'publicTrafficSwitched': False, 'gatewayReloaded': False, 'runId': run_id}
    finally:
        remove_registry_auth(auth)
    # A successful receipt is emitted only after remote and local auth cleanup.
    (output / 'publication.json').write_text(json.dumps(receipt, indent=2) + '\n')
    print(json.dumps(receipt, indent=2))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--check-archive', type=Path)
    group.add_argument('--publish', type=Path, metavar='NEW_WORK')
    args = parser.parse_args(); lock = json.loads(LOCK.read_text())
    if args.check_archive:
        verify_archive(args.check_archive, lock); print('Exact accepted archive verified; no publication performed.')
    else: publish(args.publish, lock)


if __name__ == '__main__': main()
