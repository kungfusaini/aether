"""Remote, time-bounded registry pull helper; no service lifecycle operations."""
import argparse
import base64
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys


def require_hugo_state(state, expected):
    if state.get('image') != expected or state.get('running') is not True or state.get('restarting') or state.get('paused') or state.get('status') != 'running':
        raise ValueError('Live Hugo is not the expected running, non-restarting baseline')


def state_command():
    template = '{"image":{{json .Image}},"running":{{json .State.Running}},"restarting":{{json .State.Restarting}},"paused":{{json .State.Paused}},"status":{{json .State.Status}}}'
    return ['docker', 'inspect', 'arcanecodex', '--format', template]


def write_registry_auth(auth, actor, token):
    # Standard Docker auth-file format, deliberately no credential helper or
    # persistent login outside this newly created, mode-0700 task directory.
    encoded = base64.b64encode(actor.encode() + b':' + token).decode()
    fd = os.open(auth / 'config.json', os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    with os.fdopen(fd, 'w') as output:
        json.dump({'auths': {'ghcr.io': {'auth': encoded}}}, output)


def remove_registry_auth(auth):
    shutil.rmtree(auth)
    if auth.exists(): raise ValueError('Registry authentication was not removed')


def pull(reference, image_id, old_hugo, auth, actor, token):
    if not re.fullmatch(r'ghcr\.io/kungfusaini/arcanecodex@sha256:[0-9a-f]{64}', reference): raise ValueError('Invalid reference')
    if not re.fullmatch(r'/run/codex-registry-[0-9]+', str(auth)): raise ValueError('Invalid auth path')
    if not re.fullmatch(r'[A-Za-z0-9-]+', actor): raise ValueError('Invalid actor')
    def run(args, data=None, timeout=180):
        result = subprocess.run(args, input=data, capture_output=True, timeout=timeout)
        if result.returncode: raise RuntimeError(result.stderr.decode(errors='replace')[-3000:])
        return result.stdout.decode()
    require_hugo_state(json.loads(run(state_command())), old_hugo)
    auth.mkdir(mode=0o700, exist_ok=False)
    try:
        write_registry_auth(auth, actor, token)
        run(['docker', '--config', str(auth), 'pull', reference])
        image = json.loads(run(['docker', 'image', 'inspect', reference]))[0]
        if image['Id'] != image_id or reference not in image.get('RepoDigests', []): raise ValueError('Aether digest/config differs')
        require_hugo_state(json.loads(run(state_command())), old_hugo)
    finally:
        # PID1's ExecStopPost independently repeats this if this process is killed.
        remove_registry_auth(auth)
    return {'serverPulled': True, 'authenticationRemoved': True, 'hugoRunning': True}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('reference', 'image_id', 'old_hugo', 'auth', 'actor'): parser.add_argument(name)
    args = parser.parse_args()
    result = pull(args.reference, args.image_id, args.old_hugo, Path(args.auth), args.actor, sys.stdin.buffer.read())
    print(json.dumps(result))


if __name__ == '__main__': main()
