# Codex release ownership

## Current accepted release — Classical Music in Atelier, 17 December 2026

Journey Through Classical Music is now assigned to `art-and-culture` (Atelier),
so existing discovery places its canonical card on Home and `/spaces/atelier/`.
This changes only that page's `primarySpace`: no new Experiment type, reader
classification/project presentation change, manual featuring, prose/media/clock
change or global homepage-rule change. All other public data, including the
three approved editorial dates from the preceding release, is unchanged.

Isolated source `1d38a430f23b7dd172f6157824550f08a2a640fa` is the live `5652e1c`
snapshot plus one source-hash pin; newer Colour Book work is excluded. Native
ARM64 build [50023821965](https://github.com/kungfusaini/arcane-codex/actions/runs/50023821965)
passed 65 browser cases. Eleven staged-browser cases include three new
Home→reader→Atelier→reader/reload tests at 320/390/1440. The entire public bundle
was compared to its predecessor and differs only at this page's placement.

Input `7d8ac9552437002b09f456f5e2028c697cd181c37798d6b0ed2005b65d5dd70e`;
manifest `f7f5ac6b32bebc5d478863128608fb0efc424697b4de8a4b3d049cd3bd2a20f4`.
Scoped publisher [50027836098](https://github.com/kungfusaini/aether/actions/runs/50027836098)
delivered immutable image
`ghcr.io/kungfusaini/arcanecodex@sha256:79059f443bca0e53286373056ba25c823e9ab1de25b8be0edca719d83467ff3f`,
config `sha256:caf622c7c3220028cb5e320f2446bd121ce8ed494d7a9ed5aadbe2a3219cfdd2`.
Production source `9b1a4f2a834a1d4810c867bb7f251fda101bbd58` was independently
verified before both apply and confirmation; broad workflow state was preserved.

The autonomous server-side public audit verifies all 997 files (996 exact raw
bodies plus the exact retained managed robots response), 82 canonical HTML bodies,
80 routes, 476 references, 196 redirects, privacy/feeds/CORS, exactly one canonical
card on Home under Atelier and one on the Space page, and exactly one feed-field
change. All other fields of all 34 feed rows remain unchanged. Analytics script
GET and signup OPTIONS remain unchanged; no real signup/event was sent. Final
acceptance uses exact public byte identity of the native-validated UI; no public
browser matrix is claimed. All 42 pre-existing sibling container IDs and other
Compose inputs were preserved; only Codex was recreated and the unchanged gateway
config-tested and gracefully reloaded. Active container
`9073ea5df8f93ef8aaf357509e3a068b09d39673864e45b6e13e5fada0bd28fa` is hardened/read-only.
Confirmation was persisted before the rollback timer was disarmed.

Evidence and complete immediate rollback (prior full-main image `8ac00f67`/
config `a5ec4c7d`, image archive and all four Compose files) are retained under
`/var/www/containers/.codex-release/20261217-classical-atelier-1d38a43/`.
No private repin, unrelated rollout, CDN purge or pruning occurred.

## Current accepted release — editorial dates and full main, 16 December 2026

The full committed-main release is live. It preserves the Classical Music reader,
147-work timeline, listening controls, all selected writing/media, and the
34-record Space-aware feed. Only three author-selected editorial dates change:
Artists First? — 22 June 2026; Drive — 6 September 2026; AI Emoji Generator —
15 December 2026. Book/older article dates, every other feed field and record order
are unchanged. These are editorial labels, not verified first-publication dates;
private source creation/update clocks were not rewritten or repinned.

Exact source `5652e1c60f7b9a28f9f6f1d3b387c412071a9877`, public input
`b79aebe2d71994d642270c837bba0be92e57261ba116410d74a75ebcc74bfb5c`,
[native ARM64 CI 49865173904](https://github.com/kungfusaini/arcane-codex/actions/runs/49865173904).
Manifest `1021cd86c5157165305005b619ff94714a6ed61bdc39d7b1efda303a53366442`;
image archive `b94b22ea426d04d3af85a3593cd5d7366c821de54b4994a3255c751c592a96d8`.
[Scoped publisher 49935484758](https://github.com/kungfusaini/aether/actions/runs/49935484758)
delivered immutable image
`ghcr.io/kungfusaini/arcanecodex@sha256:8ac00f67cdac297939ce2f5641334324a56c8eabcdbb82992604af56e57c8a67`,
config `sha256:a5ec4c7de34eb35cbf21199feceaa51ee2e3d904a4b0d40142edf102c05ccae0`.
Temporary registry authentication was removed. Lock `4f474070097b25552dc77b6e485d19550379a110`
and image-only production commit `b3503202a5e191b9cb5d37b0ecdcc89e45c405c2`
were installed by scoped overlays with broad deployment disabled/waited and its
original active state restored. No all-services deployment was dispatched.
Canonical production source was independently revalidated against GitHub before
both switching and confirmation; sibling configuration and local dirty work were
preserved.

Validation: 62 unit tests, 17 Python boundary tests, typecheck, 65 local browser
cases, 65 native CI cases and 11 focused Aether-staged browser cases pass.
Final server-side public HTTPS verification checks all 997 served files
(996 byte-identical plus the exact existing managed robots response), 82 canonical
HTML bodies, 80 routes, 476 references and 196 redirect checks, privacy/feeds/CORS,
unchanged analytics-script GET and signup OPTIONS 204. The actual public feed is
byte-identical to the native candidate and independently checked for precisely the
three dates. **No completed public-browser matrix is claimed**: final acceptance
uses exact public-byte identity of the native-browser-validated UI.

Confirmed server transaction and audit are retained at
`/var/www/containers/.codex-release/20261216-full-main-5652e1c/publication-server/`
and adjacent `server-audit/`. Active container
`057d9c3d067acfa259834e1c1b71aa3e2b239bb2629c16577455523a951e0051`
is read-only with no-new-privileges, three ephemeral tmpfs and no private mounts.
All 41 pre-existing sibling container IDs were preserved; gateway received only a
config-tested graceful reload. Confirmation was persisted before rollback-timer
disarm. Local evidence is pinned at
`~/.cache/arcane-codex/public-release/full-main-editorial-20261216-v1/`.

Immediate rollback is the prior confirmed Classical image `faed3bf4`/config
`91e58c29`; its exact image tag/archive and all four complete Compose files are
hash-verified and retained under the new release root. No real signup/events,
private repin, CDN purge, pruning or adjacent-site changes.

## Verified release — Classical Music, 16 December 2026

[Journey Through Classical Music](https://arcanecodex.dev/journey-through-classical-music/)
is live with its selected artwork, writing, both playlists, and the shared
147-work timeline. Four recording links match the previously approved playlist
replacements. All 49 previously selected documents remain unchanged; all 33
previous feed records (including Space membership), discovery, legacy URLs,
Music Player and sibling services are preserved. Private data remains excluded.

Exact source `d6f02537e6f524ad0406de88978e8f275dbb92df`, input
`7cfea3edf64b9c9bbc000a9e9a37d60742658bdb293930f5af7ab3621e541aa7`, manifest
`be5ed27f6840ca440b02cced1691107981c79f895092b79fb5c1d672c99cbf03`;
[native ARM64 build 49786972011](https://github.com/kungfusaini/arcane-codex/actions/runs/49786972011).
[Scoped publisher 49791367196](https://github.com/kungfusaini/aether/actions/runs/49791367196)
delivered immutable image
`ghcr.io/kungfusaini/arcanecodex@sha256:faed3bf4cceffb6483b4b2822874a337e919d2ad31f0ad224388b1611c03cf14`,
config `sha256:91e58c292d8f6a462797cfa051f1e6d0fde5c5069c1e8c8b5924a834f370c5af`.
Production source `4ed2d256107a60db528a610afe575857e20c9c3f` changes only Codex's
image and preserves the parent feed release's documentation. Controlled source
installation retained broad CI protection and unrelated local history.

Native verification passes 58 unit tests, typecheck, 16 Python boundary tests,
the full browser regression suite, and 11 focused staged-browser cases including
all 147 guides/images at 320/390/1440. Final server-side public HTTPS verification
checks all 997 served files (996 byte-identical plus the exact existing managed
robots response), 82 canonical HTML bodies, 80 routes, 476 references, 196 redirect
checks, privacy/feeds/CORS, unchanged analytics-script GET and signup OPTIONS 204.
No real subscriptions or analytics events. Final acceptance uses exact public
byte identity of the native-validated UI; **no completed public-browser matrix is
claimed**. Laptop network/verification-proxy failures caused earlier safe
rollbacks; their evidence is retained. No website rebuild or content/hash exception
was used to bypass them.

The independent server transaction is confirmed at
`/var/www/containers/.codex-release/20261216-classical-d6f0253/publication-server/`;
public evidence is in the adjacent `server-audit/`. Active container
`ef743e8c14e6520ba83a6bddfcb8b3c9aea1d04ab4f197cf9cbac65653f235ab` is read-only,
with no-new-privileges and only ephemeral tmpfs writes; all 40 pre-existing sibling
container IDs were preserved at switch. Gateway received only a tested graceful
reload. Confirmation was persisted before disarming the rollback timer.

Immediate rollback is the confirmed parent writing-feed image `32a5255`/config
`b7d7513`, with its image archive and all four complete Compose files retained at
`/var/www/containers/.codex-release/20261216-classical-d6f0253/`.
Older recoveries and failed attempts remain retained; no pruning.

## Verified release — writing Space membership, 16 December 2026

The approved feed-only release was confirmed live at https://arcanecodex.dev/index.json.
This is its retained acceptance record; a subsequent approved release may supersede it.
All 33 existing records retain their exact fields and order, with additive
`primarySpace`: 16 `art-and-culture`, 9 `matrix`, 7 `fieldnotes`, and `null`
for About. The discovery feed and current Music Player release are preserved;
Classical Music content and unreleased listening controls are not included.

Isolated source `e741b0372e5437499edb9b4dbceef53b15790611` is the previous live
`418413d` source plus only the feed change. Its approved public-input payload is
byte-identical to the previous release; only the code binding differs. Input
SHA256 `7dc9600eb2b5d7fcdb59052ed4bac0dc7c7e2a5b4f9e85b4826d8ef47402cfe1`;
[native ARM64 build 49781398704](https://github.com/kungfusaini/arcane-codex/actions/runs/49781398704).

Manifest `1068b09b52618c8bfd1f138ad1f79b4c75fa87cdf5c3753d062c726156f21fac`;
immutable image
`ghcr.io/kungfusaini/arcanecodex@sha256:32a525525fb69f470083ee49aae45dfb475aceebc70882ff1b17831e0568da14`;
image config `sha256:b7d7513b0f36f76c08efea288f658a41c617f6ac646af3c07ea6f5dc3cb0eefb`.
[Scoped publisher 49787068201](https://github.com/kungfusaini/aether/actions/runs/49787068201)
delivered the exact verified image archive without rebuilding; temporary registry
authentication was removed. Production commit
`0619dcb58f1621feb10d850e7f6b822076ba8f71` changes only Codex's image and preserves
all current upstream sibling fields. The broad workflow was disabled/waited,
explicit skip-ci scoped overlays installed and verified, then its active state
restored. No broad deployment or unrelated local history was uploaded.

Real public HTTPS passed all 62 browser cases and full 79-route/324-reference/
194-redirect/privacy/feed/CORS verification. All 838 served files are verified:
837 raw byte-identical files plus the exact existing Cloudflare-managed robots
response, and 81 canonical HTML hashes. The actual public JSON matches the native
accepted feed byte-for-byte, preserving every previous field. Verification uses
a read-only IPv4 keepalive proxy with verified public TLS and blocked writes,
tracking and third-party egress; signup tests retain their mocks. Separate public
analytics script GET is unchanged and signup OPTIONS is 204. No actual subscriber
or deliberate analytics event was created, no CDN purge or private repin occurred.

Active container `a100ae9f427e08a3398f82235b8c47b7eab2a0a2e09ef73b931531c5c7a6d24d`
is read-only/no-new-privileges, with only `/tmp`, `/var/cache/nginx`, `/var/run`
tmpfs and no private mounts. All 39 pre-existing sibling container IDs and the
other three Compose files are unchanged. Gateway received only a config-tested
graceful reload. Canonical production persistence was verified before switching
and again before confirmation; the controller requires the matching source
receipt. Confirmation was persisted before disarming automatic rollback.

Immediate rollback is the prior Music Player image `32e70eb`/config `f439021`,
with its exact image tag/archive and all four complete hardened Compose backups at
`/var/www/containers/.codex-release/20261216-writing-space-e741b03/`.
Older recovery images and evidence remain retained; no pruning.
Arcane Codex parent TASK-47 holds the release result. Local evidence is retained
and pinned under `writing-space-feed-e741b03-20261216` and
`writing-space-public-https-32a5255-20261216` in the public release cache.

## Historical accepted release — Music Player, 15 December 2026

The approved slim Music Player is live at https://arcanecodex.dev/drive/:
orange play/pause, in-button waiting spinner, quiet original YouTube attribution,
and inline music-note timestamp links. Only the saved `Listen With Me` heading
was removed from Drive; its title, recording, other writing and timestamps remain.
The separately approved https://arcanecodex.dev/discovery.json endpoint is live.

Exact code `418413d04db0339792315203f316c4cd5502de67`, manifest
`46f89a58734991f21abd77d8af0440261caef412b9767b7e407ea1e6eea03949`, immutable image
`ghcr.io/kungfusaini/arcanecodex@sha256:32e70eb62e84c475ddb3c65a75295255fa2e7f89b260adf30e6e3e71af180b0e`,
config `sha256:f4390211fa237bd70c1c8e25265e15f195df17cf25e5826f6debd7273dd20931`.
[Scoped publisher 49552519395](https://github.com/kungfusaini/aether/actions/runs/49552519395)
delivered the exact native-verified ARM64 CI image; no local site rebuild or
unrelated private content repin. Production commit
`696b8e80af13d6b95fae061f9f1f9e71edc657d5` changes only Codex's image and preserves
all newer upstream sibling fields. Broad CI was disabled/waited, only explicit
skip-ci path overlays were installed, then its original active state restored.
Unrelated local Aether history and dirty submodule pointers were not uploaded.

Real public HTTPS passed all 62 browser cases and full 79-route/324-reference/
194-redirect/privacy/feed/CORS checks. All 838 served files are verified:
837 raw files byte-identical to the accepted image plus the exact existing
Cloudflare-managed robots response, and 81 canonical HTML hashes. Public cohort remains 32 readers and
11 catalogue-only entries. Automated browsing used a read-only, verified-public-TLS
IPv4 loopback proxy with egress/writes blocked and signup mocks retained; separate
public stats-script GET is unchanged and signup OPTIONS is 204. No real subscription
or deliberate analytics ingestion was tested. The existing original-recording
2:27 YouTube provider failure remains separately unresolved.

Active container `7d60372c4cdfc73543222ce5915c992fb2d9058b642e87cc91ad78459fb3df74`
is read-only, no-new-privileges, with only `/tmp`, `/var/cache/nginx` and `/var/run`
tmpfs paths, no private mounts, and the existing `aether-network`. All 38 pre-existing
sibling container IDs and other three Compose files are unchanged; gateway received
only a config-tested graceful reload. Public confirmation was persisted before
disarming the independent rollback timer.

Immediate rollback is the prior divider image `0ff182f`/config `82fbcad`, including
the exact image tag/archive and all four complete hardened Compose files at
`/var/www/containers/.codex-release/20261215-music-418413d/`.
Older recovery images/evidence remain retained; no pruning. Stream evidence:
Arcane Codex / Music Player, TASK-7 and snapshots/music-release-418413d;
full public audit at `music-public-https-32e70eb-20261215` in the local release cache.

## Historical accepted release — homepage divider, 10 December 2026

The user-approved homepage divider is live at https://arcanecodex.dev/: code
`b4c9c33adb967738a812b75630e23a0ca1e02709`, manifest
`79bc5b7344a73689b73c8a86f347dc915df2695e90360b48bc3e30b34edf2dc9`, immutable image
`ghcr.io/kungfusaini/arcanecodex@sha256:0ff182f117b928e1214a5f9da4a23f50cce3cc2781694136ef1968f507d2c181`,
config `sha256:82fbcadf281852275baaeafd16aaaf8d8f3d8d6320e67fa6524ece78ae4192ef`.
[Scoped publisher 48520332483](https://github.com/kungfusaini/aether/actions/runs/48520332483)
delivered the exact accepted artifact without rebuilding or refreshing private content.
Production commit `ed9a618726bc86ce244985e9635bd99faa48dd01` changes only the Codex
image and preserves newer upstream Babbi configuration. The broad workflow was
disabled/waited, explicit skip-ci commits installed and verified, then restored.

All 62 public browser cases passed (16.7 minutes), including five new divider
cases at 320–1440px, with full 79-route/324-reference/194-redirect/privacy/feed/CORS
checks. Independent public hashes verify 836 unchanged raw files, the one exact
previously pinned Cloudflare-managed robots response, and 81 canonical HTML
responses. Analytics script GET is unchanged and signup OPTIONS remains 204;
no real subscription or event ingestion. Native ARM64 staging first verified all
837 image files, configuration and eight focused browser cases.

The first public verification attempt exposed unreachable IPv6 upstreams and
connection timeouts in the laptop's verification proxy, and the current book
release was restored with its complete hardened configuration. The unchanged
image passed a fresh transaction using a current DNS-verified public IPv4 address
and upstream keepalive; Host/SNI/certificate verification, no-cache policy and
write/egress guards remain intact. No application rebuild, assertion removal,
CDN purge or production network/crawler change. Failed evidence is retained.
The controller additionally revalidates all persisted Compose inputs before
confirmation; seven mocked regressions pass. Confirmation precedes timer disarm.

Final active container `d91a8943697c2090e6eef9a78babdd53023ea1bef2b6a6a84c919f8f9263cfd8`
is read-only, with three tmpfs paths, no private mounts, no-new-privileges and the
existing network. All 35 pre-existing sibling containers and the other three
Compose files are unchanged; gateway received only a graceful config-tested reload.
The immediate rollback is e419/config709, including its full hardened service,
image tag/archive and all four configuration backups at
`/var/www/containers/.codex-release/20261210-divider-b4c9c33/`.
Older c47 and original Hugo recovery material remain retained. No pruning.
The fresh transaction is `publication-retry1`; its rollback timer is inactive.
Parent Arcane records: TASK-43 and snapshots/divider-publication-20261210.

## Historical accepted release — book placements, 10 December 2026

The approved book-placement artifact is live: code `3d0024c7c6428e152f3715bd9c8ecf8dc8e44a0b`,
manifest `0ea9c12b9b6c47c5fce90bb84f791de66fe6765116d0a36d8708510620a9be82`,
image `ghcr.io/kungfusaini/arcanecodex@sha256:e419a78931d16aeb03fbe49fdc4efc205f36aee9e7a10d3ec5617f64a7ea7af6`,
config `sha256:709540b190a81b7705c86983b0ae44be8a4595f48e805c4e11ec8e4d039e0a53`.
[Scoped registry delivery](https://github.com/kungfusaini/aether/actions/runs/48434341619)
verified the exact existing artifact, not a rebuild. Deployment configuration is
`f72bb027898c4c0d2cccebbdfe1808ca139c5d6f`; only Codex's image changed.

All 57 public browser cases and full route/privacy checks pass. Independent public
byte verification covers 836 byte-identical files, 81 canonical HTML responses,
and one explicitly pinned edge-managed robots.txt response. Cloudflare's existing
managed prefix and complete public response are hash-pinned, and its 68-byte
origin suffix matches the accepted robots file exactly. No general hash stripping,
crawler-policy change or cache purge. The initial strict audit rejected that
pre-existing edge transform and actually restored c47/full configuration; the
same image then passed the narrowly corrected audit. Recovery evidence is retained.
All 34 pre-existing sibling container IDs remained unchanged. Confirmation was
persisted before the retry rollback timer was disarmed.

The previous accepted c47/config380 site is now the immediate rollback, including
its **complete hardened service configuration**, image tag/archive and all four
Compose files at `/var/www/containers/.codex-release/20261209-books-3d0024c/`.
Restore that full configuration, not the original Hugo-era writable settings.
Original Hugo image/archive/configs at the first-cutover path remain retained too.
No real subscription/mail test or analytics event was sent; public analytics
script GET and signup OPTIONS routing probes passed unchanged. The browser audit
uses a read-only verified-public-TLS loopback proxy with tracking/writes blocked.

Codex now has a separate accepted-artifact release path. The broad deploy workflow
must not receive its content-update dispatch, build its default branch, publish a
mutable Codex tag, pull it, or recreate its service. All other workflow behaviour
is unchanged. This protection is installed, but a main push still triggers the
siblings' broad rollout. Codex-only source installation must disable/wait, push
with skip-ci, verify the explicit commit, and restore the original workflow state.

`docker-compose-prod.yml` now pins the verified accepted static ARM64 release,
with a read-only root and only ephemeral Nginx write paths. Publication requires
separate explicit approval and verification, including for later metadata releases. Preserve the existing
`arcanecodex` service name, `aether-network`, gateway TLS/analytics/signup routes,
and the complete old Compose configuration for rollback.

The canonical package tooling, accepted artifact lock, three approval gates,
Codex-only Compose command and rollback procedure live in the Arcane Codex
repository at `public-site/release/README.md`. Its preparation does not upload,
publish, or activate this Aether change. The final cutover needs an explicitly
approved graceful gateway reload to refresh its static upstream DNS, not a gateway
rebuild/restart. Never prune the old image or redeploy unrelated services.

## Historical first cutover — 9 December 2026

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

Each committed publisher lock is specific to its reviewed release and positively
verified live baseline. The historical `oldHugoImageId` field now denotes that
reviewed baseline (c47/config380 for the book release), not permission to disable
the check. Re-running after a successful switch must fail closed. Do not change
the baseline merely to bypass the guard: a new release requires explicit approval,
reviewed exact image/source/input/baseline locks and native verification first. The ongoing public build remains independently usable
and produces only unaccepted candidates.

Publisher checks (no network or publication):

```sh
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s scripts -p 'test_publish_codex.py' -v
python3 scripts/publish-codex-accepted.py --check-archive /absolute/accepted-image.tar
```

Existing dirty service-submodule pointers are unrelated and must not be included
in this change's commit or upload.
