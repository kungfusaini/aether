# Codex release ownership

Codex now has a separate accepted-artifact release path. The broad deploy workflow
must not receive its content-update dispatch, build its default branch, publish a
mutable Codex tag, pull it, or recreate its service. All other workflow behaviour
is unchanged. Do not use a push to Aether main to test this change: until installed,
the old workflow still runs a broad production rollout.

`docker-compose-prod.yml` pins the currently verified Hugo rollback image. It
intentionally does **not** select the new site yet. Replace that pin only after
separately approved native staging and publication. Preserve the existing
`arcanecodex` service name, `aether-network`, gateway TLS/analytics/signup routes,
and the complete old Compose configuration for rollback.

The canonical package tooling, accepted artifact lock, three approval gates,
Codex-only Compose command and rollback procedure live in the Arcane Codex
repository at `public-site/release/README.md`. Its preparation does not upload,
publish, or activate this Aether change. The final cutover needs an explicitly
approved graceful gateway reload to refresh its static upstream DNS, not a gateway
rebuild/restart. Never prune the old image or redeploy unrelated services.

Read-only regression checks (requires Docker Compose, no containers started):

```sh
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s scripts -p 'test_codex_release.py' -v
```

## Accepted-image registry delivery

`Publish accepted Codex image` is a separate manual workflow with registry write
permission; the public build workflow remains read-only. It retrieves only the
already verified accepted image archive from Aether using the existing deployment
key and a pinned, independently verified ED25519 host key. Exact archive/config,
platform, source, artifact-manifest and Nginx hashes must match the committed
acceptance lock before a uniquely named GHCR tag is pushed. No rebuild or mutable
`latest` update is allowed. It pulls the immutable digest back onto Aether using
short-lived workflow authentication in an isolated `/run` Docker config. The
entire remote login/pull process group is bounded by a transient systemd service
with independent `ExecStopPost` cleanup, including after runner/SSH/process loss.
A receipt is emitted only after authentication removal is confirmed remotely and
locally, and Hugo is verified running, non-restarting and unpaused. Only public
receipts are retained. No Compose update, restart or gateway signal occurs here.

Registry delivery is not the traffic-switch operation. The operator still needs
explicit publication approval, checks the published receipt, persists the verified
digest/runtime settings in production source, then updates Codex only and performs
the separately approved graceful gateway reload plus external verification. Keep
the actual old image/archive and full old configuration for rollback.

Publisher checks (no network or publication):

```sh
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s scripts -p 'test_publish_codex.py' -v
python3 scripts/publish-codex-accepted.py --check-archive /absolute/accepted-image.tar
```

Existing dirty service-submodule pointers are unrelated and must not be included
in this change's commit or upload.
