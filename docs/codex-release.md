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

Existing dirty service-submodule pointers are unrelated and must not be included
in this change's commit or upload.
