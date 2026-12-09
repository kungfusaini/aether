# Codex release ownership

Codex now has a separate accepted-artifact release path. The broad deploy workflow
must not receive its content-update dispatch, build its default branch, publish a
mutable Codex tag, pull it, or recreate its service. All other workflow behaviour
is unchanged. This protection is installed, but a main push still triggers the
siblings' broad rollout. Codex-only source installation must disable/wait, push
with skip-ci, verify the explicit commit, and restore the original workflow state.

`docker-compose-prod.yml` now pins the verified accepted static ARM64 release,
with a read-only root and only ephemeral Nginx write paths. Publication was
separately approved and verified on 9 December 2026. Preserve the existing
`arcanecodex` service name, `aether-network`, gateway TLS/analytics/signup routes,
and the complete old Compose configuration for rollback.

The canonical package tooling, accepted artifact lock, three approval gates,
Codex-only Compose command and rollback procedure live in the Arcane Codex
repository at `public-site/release/README.md`. Its preparation does not upload,
publish, or activate this Aether change. The final cutover needs an explicitly
approved graceful gateway reload to refresh its static upstream DNS, not a gateway
rebuild/restart. Never prune the old image or redeploy unrelated services.

## Verified first cutover — 9 December 2026

The exact accepted code `87717597579d3710321a20f1b9dce4cf570c39fb`, artifact
`b45c2047d8616cdde689d1575b988e7245d0d243dce9523cb4f222071b025803`, is live at
https://arcanecodex.dev/. Registry delivery [run48372400580](https://github.com/kungfusaini/aether/actions/runs/48372400580)
verified immutable digest
`ghcr.io/kungfusaini/arcanecodex@sha256:c47f9637970c2aff94b349face620b8e749d080ed74b1d9b717a94b0026cf7cb`
and actual image config
`sha256:3808156985a4f015a5cbeb247b9ecfc416a56fbbe3c6e5ab05ba995b013137a9`.
Deployment configuration commit: `2e0362befdc9cc93a411f1e42c6130fab726d86e`.
Only Codex was replaced; the unchanged gateway was config-tested and gracefully
reloaded. All 32 original sibling containers retained their IDs, and the other
three Compose files remained unchanged.

Public verification passed all 54 browser cases plus 837 files, 79 routes,
322 references, 194 redirects, metadata/privacy/feeds/CORS and legacy media.
Browser traffic used a read-only loopback proxy to the real, certificate-verified
public HTTPS origin, with unchanged assertions and extra egress/write blocking;
the loopback browser hostname intentionally suppresses analytics. Separate public
analytics-script GET was byte-identical and signup OPTIONS remained 204. Real
subscriptions, mail delivery and analytics-event ingestion were not exercised.
Confirmation was persisted before disabling the temporary automatic rollback.
The independent CI rebuild remains an unaccepted candidate, not this release.

The actual previous Hugo image is retained as
`ghcr.io/kungfusaini/arcanecodex@sha256:aecb9885a06f26f4c501c15d8096e6fed711097a04f778300d7dfd3db14ad969`,
with a local rollback tag/archive and all four complete old Compose files under
`/var/www/containers/.codex-release/20261209-0e6cce8/`. Rollback must restore the
entire old effective Codex service, including removing new hardening/entrypoint
settings, not merely replacing the image string. Reject conflicting Compose
changes instead of overwriting another owner's work. Refresh gateway resolution
and verify its HTTPS traffic before claiming restoration. Do not prune this
rollback material.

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

The committed publisher lock is deliberately specific to this initial cutover
and expects the old Hugo baseline still to be live. Re-running it after cutover
must fail closed; do not change the baseline just to bypass that guard. A future
accepted release requires separately reviewed image/source/input/baseline locks
and publication approval. The ongoing public build remains independently usable
and produces only unaccepted candidates.

Publisher checks (no network or publication):

```sh
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s scripts -p 'test_publish_codex.py' -v
python3 scripts/publish-codex-accepted.py --check-archive /absolute/accepted-image.tar
```

Existing dirty service-submodule pointers are unrelated and must not be included
in this change's commit or upload.
