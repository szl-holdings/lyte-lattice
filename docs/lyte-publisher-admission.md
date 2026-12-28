# Canonical Lyte publisher source admission

## Publisher review at `00684853aee14f1b7b1d8177178d64c65e2df38e` (2026-12-28)

[A11oy #4807](https://github.com/szl-holdings/a11oy/pull/4807) merged after the
[previous passing ownership check](https://github.com/szl-holdings/lyte-lattice/actions/runs/52213294260).
Rechecking all 24 registered paths at the signed A11oy review commit above
changed one Git blob from the previous review at `251b8902f9a1b5325698ce4e5017d083f147b0d9`.
The workflow, entrypoint, Lyte publisher and 20 other dependencies are identical.
The same 24 identities were present at `183ebca6e171e3c7d7810ac439fe4c7a55863d00`.

### Finance proxy review

The old `scripts/hf_finance_read_proxy.py` blob was `78168275981e8f67fd9bd3e9464ab3f803e3ee86`.
The new blob is `49aa5eda4147149fe278171ad0ab6fbe0e813c87`. All changed bytes are inside the
`FINANCE_PROXY` source literal. The publisher still reads the same two component
manifests. The emitted Finance code adds a standard-library HTTP date parser,
process-local locks and a shared cooldown after an upstream HTTP 429. It bounds
retry hints at 300 seconds and defaults to 60 seconds. Concurrent replies cannot
shorten an existing cooldown. A throttled data request returns 429. Readiness
and overview probes report unavailability with 503 and may include a retry hint.
A previous successful readiness sample can appear as dated diagnostic evidence.
It cannot authorize a current success or override a throttled response.

The Finance origin, allowed routes, request limits, component checks and
execution-disabled response remain unchanged. The shared cooldown can suppress
other Finance reads in the same process, even if only one route was throttled.
It provides no coordination across processes. This source review grants no
provider rights and makes no live deployment or runtime readiness claim. The
backend signature, current-tip checks, 17 required checks, source graph and
workflow validation remain mandatory. Revert this change and review the full
closure again if a publisher identity changes.

### Complete admitted closure

| Admitted path | Git blob at the reviewed candidate |
| --- | --- |
| `.github/workflows/hf-sync.yml` | `9d19075125803361c6d6075963aceac52de71e08` |
| `scripts/_hf_publish_vertical_flagships_v4_impl_base.py` | `419931621a3d7de4da233840762761c4207007f5` |
| `scripts/estate_child_completion.py` | `202a41f5557fa5c9a121729e8e7b07fb271917e2` |
| `scripts/estate_repair_dispatch.py` | `0ba5f87268c43b60cb85fd0bcc519b6be7b94633` |
| `scripts/hf_exact_main_ownership.py` | `6e95133ac74f0d05d5372ed68022a691ceaa15c2` |
| `scripts/hf_existing_space_guard.py` | `ebab5d507ba589bb64d01a45bf32a03c2b52cb45` |
| `scripts/hf_finance_functional_gate.py` | `7d1d1bb9a7d44add13e7f06d8ed5904d8fddb21b` |
| `scripts/hf_finance_projection_manifest.py` | `4d00c2d0b1005c4f23f37c810754bdeb7eff4453` |
| `scripts/hf_finance_read_proxy.py` | `49aa5eda4147149fe278171ad0ab6fbe0e813c87` |
| `scripts/hf_finance_research_workspace.py` | `18ba3c0a1feb776e7f12f46c5b69b6069b597180` |
| `scripts/hf_finance_signed_workspace.py` | `febc20a7dc1391d35397bb81e38222135eb3d100` |
| `scripts/hf_finance_workspace.py` | `6bf54deb552bdf94578cef45f84ead8a2318c3aa` |
| `scripts/hf_flagship_runtime_contract.py` | `d9394a81a7407ca36e55ed1b068fbf11f3b2acc8` |
| `scripts/hf_publish_lyte_enterprise.py` | `d789bf63ac8a80529069941b6fd1d66dbe460fa4` |
| `scripts/hf_publish_vertical_flagships_v4.py` | `a880b18a9ffef789886ad1b395fbaedc562d4b81` |
| `scripts/hf_publish_vertical_flagships_v4_impl.py` | `6fe5cd9e3616dedf949a24b03a87f6ab6434d5f3` |
| `scripts/hf_publish_vertical_services.py` | `3f51f74299235e99d3a1fce3b1eae3163014beba` |
| `scripts/hf_publish_vertical_services_frontier_v3.py` | `69b19505d307f22faeee49a98d11c97a58abd603` |
| `scripts/hf_publish_vertical_services_intelligence_v4.py` | `1b70e6fdb96f71613a1fb49cbb71c274d3c68f31` |
| `scripts/hf_sentra_khipu_runtime.py` | `f8598334c108360c5cdc0ec055d912da2763d640` |
| `scripts/hf_sentra_upstream.py` | `30c2987acada1c0b70bf252a13506dfd873ef67b` |
| `scripts/hf_vertical_native_presentation.py` | `a4a1b1dc0598b08438770e8771709521b28cddbb` |
| `scripts/lyte_enterprise_live_contract.py` | `494116f65b24ea5b8a516abde31668be2248cbf4` |
| `scripts/szl_release_guard.py` | `f6c7bc02df02076388be5fa0b6949d8929cc2ba2` |

## Reviewed-source candidate at `251b8902f9a1b5325698ce4e5017d083f147b0d9` (2026-12-28)

The ownership job [161453228811 in run 52210557068](https://github.com/szl-holdings/lyte-lattice/actions/runs/52210557068/job/161453228811)
on presentation main `515ee4b4d8bc841e1cc29c42183a36e672217636` failed at
`publisher_closure`, before backend evidence lookup, because the publisher no
longer matched its reviewed blob. That refusal was correct.

This candidate re-anchors source review from A11oy
`e618056eed98899d0a681a34f53db2b808446f25` to
`251b8902f9a1b5325698ce4e5017d083f147b0d9`. GitHub reports the new commit's
signature as verified with reason `valid`. All 24 old pins were independently
resolved from the old Git tree and matched the existing registry. The new
identities below were resolved from the new tree and checked against exact
source bytes. Five files changed; 19, including the entrypoint, are identical.
This is a source review candidate for human review, not runtime acceptance.

### Complete changed-source inventory

| Path | Old Git blob | New Git blob |
| --- | --- | --- |
| `.github/workflows/hf-sync.yml` | `e8b69e8fd5ca4de4d73c46db207bb1f079dcfe4a` | `9d19075125803361c6d6075963aceac52de71e08` |
| `scripts/hf_finance_read_proxy.py` | `56ec9cd7df6eef37e59395ce35e010637487211c` | `78168275981e8f67fd9bd3e9464ab3f803e3ee86` |
| `scripts/hf_publish_lyte_enterprise.py` | `4cd4fb98f32526881147574a97be93499c945b3a` | `d789bf63ac8a80529069941b6fd1d66dbe460fa4` |
| `scripts/hf_publish_vertical_flagships_v4_impl.py` | `a74a106f4ff2538bdd0c1c1929bcd7ba3d9c95fa` | `6fe5cd9e3616dedf949a24b03a87f6ab6434d5f3` |
| `scripts/hf_sentra_upstream.py` | `11e799ca6c8feb270888209188088a7f86c44fe3` | `30c2987acada1c0b70bf252a13506dfd873ef67b` |

### Execution and effect review

- **Lyte publisher.** `EXPECTED_VERSION` changes from `4.0.1` to `4.0.2`.
  The new `require_runtime_version()` parses the admitted backend checkout's
  `lyte/__init__.py` as AST, without importing or executing it. It refuses a
  symlinked module or parent, missing/non-file input, or size over 4096 bytes;
  after an optional docstring it accepts exactly one literal assignment of
  `__version__` to the reviewed version. It runs after detached-HEAD equality
  and before controller preflight and publication. This changes which version
  is admitted; it does not turn the backend version file into publisher code.
  Signed current-tip admission, all 17 source checks, native workflow/job
  qualification, current producer/publisher rechecks, durable-persistence gate,
  operation journal, existing Space target and controller byte pin are unchanged.
- **Finance overlay and proxy.** The overview probe and the projection's fixed
  origin move from `https://szlholdings-a11oy.hf.space` to
  `https://a-11-oy.com`, the documented product origin. This changes the network
  recipient, including the existing bounded caller-supplied POST bodies for
  portfolio analysis, receipt verification and research audit; it is not merely
  a GET-only change. Route/method/query allowlists, the 160000-byte request cap,
  response bounds and contract/identity validation are unchanged. The client
  forwards no caller authentication/cookies or provider credentials, disables
  environment proxies and redirects, and refuses incompatible responses.
  Existing `SAMPLE`, `MODELED`, `REPORTED`, unsigned receipt and no-authorization
  distinctions remain intact. No trading or connector authority is added.
- **Sentra observation and emitted responses.** The request-budget helper parses
  only a bounded exhausted Hub quota window (`r=0`, at most nine decimal digits,
  header length at most 128), clamps its delay to the existing 300-second cap,
  and combines it with the existing retry delay only on HTTP 429. The overlay
  emits a rounded `Retry-After` hint only for unavailable Sentra observations
  with upstream HTTP 429 and a positive bounded delay. The result remains HTTP
  503 when unavailable; a delay never identifies the issuer, verifies a receipt,
  changes accepted states, extends cached evidence lifetime or grants authority.
  These edits are emitted runtime strings inside already-bound publisher files;
  they are covered by those blobs and are not classified as unbound data.
- **Workflow.** The entire `publish-vertical-flagships` job and workflow-level
  environment/permissions are byte-identical. The top-level concurrency group
  separates unsuccessful `workflow_run` completions from active publications;
  cancellation remains disabled. Canonical A11oy preflight retries a timed-out
  build-identity GET once, discards partial responses, bounds bytes, rejects
  duplicate JSON keys and requires a full lowercase revision. Other jobs add
  metadata-read credential references, retain pin-refresh evidence after
  failure unless cancelled, tee fresh-pin results, and pass those results to
  failure classification. Those helpers execute in separate jobs outside this
  default-estate process closure. The whole workflow is still bound exactly;
  this review neither exercises nor authorizes those operations.

### Complete admitted closure

| Admitted path | Git blob at the reviewed candidate |
| --- | --- |
| `.github/workflows/hf-sync.yml` | `9d19075125803361c6d6075963aceac52de71e08` |
| `scripts/_hf_publish_vertical_flagships_v4_impl_base.py` | `419931621a3d7de4da233840762761c4207007f5` |
| `scripts/estate_child_completion.py` | `202a41f5557fa5c9a121729e8e7b07fb271917e2` |
| `scripts/estate_repair_dispatch.py` | `0ba5f87268c43b60cb85fd0bcc519b6be7b94633` |
| `scripts/hf_exact_main_ownership.py` | `6e95133ac74f0d05d5372ed68022a691ceaa15c2` |
| `scripts/hf_existing_space_guard.py` | `ebab5d507ba589bb64d01a45bf32a03c2b52cb45` |
| `scripts/hf_finance_functional_gate.py` | `7d1d1bb9a7d44add13e7f06d8ed5904d8fddb21b` |
| `scripts/hf_finance_projection_manifest.py` | `4d00c2d0b1005c4f23f37c810754bdeb7eff4453` |
| `scripts/hf_finance_read_proxy.py` | `78168275981e8f67fd9bd3e9464ab3f803e3ee86` |
| `scripts/hf_finance_research_workspace.py` | `18ba3c0a1feb776e7f12f46c5b69b6069b597180` |
| `scripts/hf_finance_signed_workspace.py` | `febc20a7dc1391d35397bb81e38222135eb3d100` |
| `scripts/hf_finance_workspace.py` | `6bf54deb552bdf94578cef45f84ead8a2318c3aa` |
| `scripts/hf_flagship_runtime_contract.py` | `d9394a81a7407ca36e55ed1b068fbf11f3b2acc8` |
| `scripts/hf_publish_lyte_enterprise.py` | `d789bf63ac8a80529069941b6fd1d66dbe460fa4` |
| `scripts/hf_publish_vertical_flagships_v4.py` | `a880b18a9ffef789886ad1b395fbaedc562d4b81` |
| `scripts/hf_publish_vertical_flagships_v4_impl.py` | `6fe5cd9e3616dedf949a24b03a87f6ab6434d5f3` |
| `scripts/hf_publish_vertical_services.py` | `3f51f74299235e99d3a1fce3b1eae3163014beba` |
| `scripts/hf_publish_vertical_services_frontier_v3.py` | `69b19505d307f22faeee49a98d11c97a58abd603` |
| `scripts/hf_publish_vertical_services_intelligence_v4.py` | `1b70e6fdb96f71613a1fb49cbb71c274d3c68f31` |
| `scripts/hf_sentra_khipu_runtime.py` | `f8598334c108360c5cdc0ec055d912da2763d640` |
| `scripts/hf_sentra_upstream.py` | `30c2987acada1c0b70bf252a13506dfd873ef67b` |
| `scripts/hf_vertical_native_presentation.py` | `a4a1b1dc0598b08438770e8771709521b28cddbb` |
| `scripts/lyte_enterprise_live_contract.py` | `494116f65b24ea5b8a516abde31668be2248cbf4` |
| `scripts/szl_release_guard.py` | `f6c7bc02df02076388be5fa0b6949d8929cc2ba2` |

The unchanged workflow roots are `scripts/estate_child_completion.py`,
`scripts/estate_repair_dispatch.py`, `scripts/hf_exact_main_ownership.py`, and
`scripts/hf_publish_vertical_flagships_v4.py`. Static AST derivation from these
roots yields exactly the 23 registered Python sources, with zero missing or
extra paths; the full workflow is the 24th bound file. Default scope is
`estate`; workflow scope is `estate`; admitted scopes remain `estate` and
`lyte`. The default route still runs generated flagships, Lyte and combined
vertical-services in one process. No publisher or emitted runtime was imported,
executed, tested or sent a request during this source review.

The complete per-file code/data reference graph is identical at both commits.
The derived unbound data references remain:

- `deployments/vertical-forge/terra/build-receipt.json`
- `deployments/vertical-forge/terra/fleet-receipt.json`
- `deployments/vertical-forge/terra/index.html`
- `deployments/vertical-forge/terra/source-lock.json`
- `hf-vertical-flagships-receipt.json`
- `scripts/hf_vertical_native.css`
- `verticals/puriq-markets/runtime/components/finance_v2/source.json`
- `verticals/puriq-markets/runtime/components/puriq_verity/source.json`

Descriptor-based canonical design/icon data under `console/assets/szl/` remain
an additional disclosed data read, as in the previous review. Data is not
promoted to execution authority or newly blob-bound. The external backend
version file is parsed as data from the qualified producer checkout.

The unchanged external controllers remain outside the repository closure:
Lyte uses `.github@163a61fd9759e5ecc3c2daf13e528f7b281ff81d`, controller blob
`3fa968416a3623d66b5b5b64abf8b830cc854e1c`; combined vertical-services uses
`.github@c889276e51e7d954c4bba8b216f86fc7577721fa`, controller blob
`9d5b90b8bbf04e6d46ef0f971fc65604e1323b1b`. Both publisher sources enforce
their pins before controller execution. Producer sources, third-party actions,
and the provider SDK remain the previously disclosed external dependencies.

### Validation and retained limits

The cloud review uses the hash-pinned PyYAML requirement and the existing
`python -I scripts/test_hf_ownership.py` and
`python -I scripts/test_hf_failure_evidence.py` suites. It also validates both
real source snapshots with static closure derivation, rejects the new source
under the old registry, and mutates or omits each of the 24 real-source files
under the candidate registry to confirm exact binding. These are verifier tests,
not publisher execution. Hosted ownership validation independently reads actual
backend evidence and rechecks its tip before an admitted receipt.

At review time backend main was signed commit
`d8de002a03c04415f4cea6e3fcb925e3a61e8455`; all 17 required GitHub Actions
source check names passed on that exact head. This observation is not a frozen
backend pin and cannot substitute for the verifier's fresh evidence reads.

The presentation caller, backend admission functions, static derivation,
data/authority schemas and failure-receipt behavior are unchanged. The caller
still has read-only contents permission, no provider secrets and no writer.
Sibling create-on-absence, non-atomic uploads, external controller scope and
availability limits disclosed below remain. The retired `SZLHOLDINGS/lyte-lattice`
Space stays retired. A passing source-authority receipt does not establish
runtime readiness, provider publication, clinical authorization or production
acceptance. No merge, deploy or upstream-source change is part of this candidate.

## LAP 121 re-admission at `e618056eed98899d0a681a34f53db2b808446f25` (2026-12-25) - PENDING HUMAN REVIEW

A11oy main advanced 62 commits past the LAP 120 anchor `65eb8162`. GitHub reports a
**valid verified signature** for `e618056eed98899d0a681a34f53db2b808446f25` (`verification.reason: valid`).
Twenty of the 23 blobs admitted at LAP 120 are byte-identical; three moved and **one new
executed file joins the closure**, taking it to 24.

| Admitted path | Blob at `e618056e` |
|---|---|
| `.github/workflows/hf-sync.yml` | `e8b69e8fd5ca4de4d73c46db207bb1f079dcfe4a` |
| `scripts/_hf_publish_vertical_flagships_v4_impl_base.py` | `419931621a3d7de4da233840762761c4207007f5` |
| `scripts/estate_child_completion.py` | `202a41f5557fa5c9a121729e8e7b07fb271917e2` |
| `scripts/estate_repair_dispatch.py` | `0ba5f87268c43b60cb85fd0bcc519b6be7b94633` |
| `scripts/hf_exact_main_ownership.py` | `6e95133ac74f0d05d5372ed68022a691ceaa15c2` |
| `scripts/hf_existing_space_guard.py` | `ebab5d507ba589bb64d01a45bf32a03c2b52cb45` |
| `scripts/hf_finance_functional_gate.py` | `7d1d1bb9a7d44add13e7f06d8ed5904d8fddb21b` |
| `scripts/hf_finance_projection_manifest.py` | `4d00c2d0b1005c4f23f37c810754bdeb7eff4453` |
| `scripts/hf_finance_read_proxy.py` | `56ec9cd7df6eef37e59395ce35e010637487211c` |
| `scripts/hf_finance_research_workspace.py` | `18ba3c0a1feb776e7f12f46c5b69b6069b597180` |
| `scripts/hf_finance_signed_workspace.py` | `febc20a7dc1391d35397bb81e38222135eb3d100` |
| `scripts/hf_finance_workspace.py` | `6bf54deb552bdf94578cef45f84ead8a2318c3aa` |
| `scripts/hf_flagship_runtime_contract.py` | `d9394a81a7407ca36e55ed1b068fbf11f3b2acc8` |
| `scripts/hf_publish_lyte_enterprise.py` | `4cd4fb98f32526881147574a97be93499c945b3a` |
| `scripts/hf_publish_vertical_flagships_v4.py` | `a880b18a9ffef789886ad1b395fbaedc562d4b81` |
| `scripts/hf_publish_vertical_flagships_v4_impl.py` | `a74a106f4ff2538bdd0c1c1929bcd7ba3d9c95fa` |
| `scripts/hf_publish_vertical_services.py` | `3f51f74299235e99d3a1fce3b1eae3163014beba` |
| `scripts/hf_publish_vertical_services_frontier_v3.py` | `69b19505d307f22faeee49a98d11c97a58abd603` |
| `scripts/hf_publish_vertical_services_intelligence_v4.py` | `1b70e6fdb96f71613a1fb49cbb71c274d3c68f31` |
| `scripts/hf_sentra_khipu_runtime.py` | `f8598334c108360c5cdc0ec055d912da2763d640` |
| `scripts/hf_sentra_upstream.py` | `11e799ca6c8feb270888209188088a7f86c44fe3` |
| `scripts/hf_vertical_native_presentation.py` | `a4a1b1dc0598b08438770e8771709521b28cddbb` |
| `scripts/lyte_enterprise_live_contract.py` | `494116f65b24ea5b8a516abde31668be2248cbf4` |
| `scripts/szl_release_guard.py` | `f6c7bc02df02076388be5fa0b6949d8929cc2ba2` |

### What changed, and why each change is admission-relevant

**1. `hf_publish_lyte_enterprise.py` - pre-publish durable-persistence gate (TIGHTENS publication).**
Adds `PersistenceUnavailable`, `read_persistence_build()` and `require_durable_persistence()`,
and calls it inside `phase("recheck-source", prepublish)` **before** `publish-files`. The gate
requires `/api/build-info` to report schema `szl.lyte-build/v2`, service
`lyte-signal-lattice`, a matching `source_repository`, persistence `state: READY`,
`truth_label: MEASURED`, `schema.ready: true`, `tenant_workspace_scoped: true`, and
`(backend, durability)` in `{(postgresql, DEPLOYMENT_MANAGED), (sqlite, DURABLE_VOLUME)}`.
`PersistenceUnavailable` is added to the cause-mapping tuple, so the receipt records `FAILED`.
This can only make publication **refuse**; it cannot widen what is published or restarted. It
passes for the currently measured lyte Space (`postgresql` / `DEPLOYMENT_MANAGED` / `READY`).

**2. `.github/workflows/hf-sync.yml` - deploy-surface changes.**
`REPORT_PATH` moves to `tools/readiness-harness/reports/canonical-a11oy-relock-v4.json`; the
reusable deploy workflow pin moves `816b8326` -> `12fd7665`; `smoke-paths` gains
`/assets/landing-honest-bind.js`. The reusable-workflow bump is a new upstream identity for the
deploy path and is recorded here for that reason; publication scope, permissions and the
publisher command are unchanged.

**3. `hf_publish_vertical_flagships_v4_impl.py` + NEW `hf_sentra_khipu_runtime.py` - Sentra runtime.**
The implementation now loads `scripts/hf_sentra_khipu_runtime.py` through
`spec_from_file_location` (the same sibling pattern already reviewed for the finance and
native-presentation modules), refuses generic per-file uploads of Sentra runtime paths
(`RUNTIME_PATHS`), and renders Sentra from the augmented app/Dockerfile/requirements so
`/khipu/*` and `/metrics` survive the render. That new module is an executed closure file, so
it is admitted by blob above; the static derivation picks it up from the literal path, and
`git rev-parse e618056eed98899d0a681a34f53db2b808446f25:scripts/hf_sentra_khipu_runtime.py` resolves to
`f8598334c108360c5cdc0ec055d912da2763d640`.

### Verification performed

- Every row above re-resolved from the commit tree (`git/trees/e618056e?recursive=1`), not from a checkout.
- The static closure derivation was re-run against a clean worktree at
  `e618056eed98899d0a681a34f53db2b808446f25`: derived 23 non-workflow sources == admitted 23, with no
  derived-but-unadmitted and no admitted-but-underived path.
- Entrypoint blob, scope variable, admitted scopes and the 17 source gates are otherwise
  unchanged; `SZL_FLAGSHIP_SCOPE` semantics (`estate` default, `lyte` subset) are untouched.

### Limits unchanged from LAP 120

Exact blob binding means any change to any of these 24 files turns this verifier red until it is
reviewed again. Data inputs remain disclosed, not bound. Out of scope: external controller
bytes, `vertical-services`/`lyte-services` sources, third-party actions, and the
`huggingface_hub` package.

## Proposed LAP 120 re-admission at `65eb8162e9adc844c22bbafe644de237a008adf3` (2026-12-14) - PENDING HUMAN REVIEW

Draft only. A11oy main advanced past the LAP 119 anchor `8877e762` and two of
the 23 registered blobs changed; the other 21 are byte-identical at `65eb8162`
(re-resolved with `git rev-parse <commit>:<path>`).

| Admitted path | Blob at `8877e762` | Blob at `65eb8162` |
|---|---|---|
| `.github/workflows/hf-sync.yml` | `42f268c889fa235b1e8342152f12f7944971c432` | `51785d4363aaa7044c698fda64c80b7a7b0c27a9` |
| `scripts/hf_publish_vertical_flagships_v4.py` | `431cf201e7e268f18ac3d4f0dace1c71ac49b6a8` | `a880b18a9ffef789886ad1b395fbaedc562d4b81` |

Upstream changes in `8877e762..65eb8162` for these paths:

- a11oy #4414 (`95ca5aa9`): stage the passive readiness verdict with `if: always()`.
- a11oy #4403 (`67c76bcf`): **adds a `workflow_run` trigger on "Solo Green Merge"
  (completed, success only), so publishing also runs after a solo-green-lane merge,
  not only on push. This changes when publication triggers; review it most closely.**
- a11oy #4425 (`1ab511ad`): `mkdir -p` the evidence dir and retain the readiness
  artifact with `if: always()`.
- a11oy #4410 (`5867058d`): the entrypoint admits four named Sentra runtime files
  (`LICENSE`, `szl_content_address.py`, `szl_dsse.py`, `szl_logging.py`) in the
  exact-set publication contract; no new imports.

## Combined LAP 119 re-admission at `8877e762e89ea0c23f13b4da7c9265c043492ddd` (2026-12-11)

GitHub reports a valid verified signature for this A11oy commit. At
review time A11oy main first stood exactly at this anchor and then
advanced to a newer head; the seat re-resolved all 23 registered blobs at
the newer main head as well and they are byte-identical to the reviewed
closure, so the anchor remains the review record and the newer checkout
is recorded here. Compared with the previous review anchor
`6a057e609851f18ec855dc430482ca014fa3b622`, 21 of the 23 reviewed blobs
are byte-identical and exactly two changed:

| Admitted path | Blob at `6a057e60` | Blob at `8877e762` |
|---|---|---|
| `.github/workflows/hf-sync.yml` | `df78f023c5485d8aae8226dd4c831e4e7ce6b17d` | `42f268c889fa235b1e8342152f12f7944971c432` |
| `scripts/hf_publish_vertical_flagships_v4_impl.py` | `421188ba9e1dcce78bf2503e4b10ead3e126bded` | `a0926abb76732250ed00ff27af949b43c5dcda15` |

Both changed blobs were re-resolved at the exact reviewed snapshot and
independently recomputed with `git hash-object` from the exact byte
streams, including line endings.

### Workflow change (LAP 119, a11oy #4213)

`hf-sync.yml` adds a post-deploy `execution-pin-refresh` job and fresh
repository-variable reads at `execution-handoff` (a11oy #4213). After a
successful deploy it re-admits exact protected main, requires the
measured revision to match the attested SHA, and refreshes
`A11OY_EXECUTION_HF_REVISION` and `A11OY_EXECUTION_BOOT_ID` through
`.github/scripts/advance_execution_pins.py` with read-back verification
and best-effort rollback. The handoff reads the three execution
variables through the REST API at handoff time
(`.github/scripts/read_execution_pins.py`) rather than the earlier `vars`
snapshot. `publish-vertical-flagships` is unchanged: condition,
dependencies, permissions, secrets, publisher command, entry point
invocation, scope selection and action pins are identical to the
previous admission. The pin helpers run in other jobs, stay outside the
derived Lyte publisher execution closure, and are not registered; the
closure remains 23 files. The two steps newly receiving
`secrets.SZL_ORG_PAT` are step-scoped repository-variable reads and
writes, not a new Lyte or HF credential, and are not added to
`publish-vertical-flagships`.

### Generated-flagship overlay change (a11oy #4201 via `fe6f150`)

`scripts/hf_publish_vertical_flagships_v4_impl.py` changes
`421188ba9e1dcce78bf2503e4b10ead3e126bded` to
`a0926abb76732250ed00ff27af949b43c5dcda15` in a11oy
`fe6f150926a2a4f41039a7a0cf6b7729da48c90d` (2026-12-06T12:47:11Z, a11oy
#4201, parent `95af39aa1c8ce95864434a2d92d7d4f715ad964b`, GitHub
signature verified: valid). The +25/-1 diff injects the canonical
`SZL-ESTATE-CARD:v2` banner into the generated README rendering for the
existing `terra`, `sentra`, `counsel` and `finance` Spaces: the banner is
inserted once after the YAML front matter and before the presentation
lead when absent, passes through byte-exact when already canonical, and
`_estate_banner_state` fails closed (`ValueError`) on partial,
duplicated, or noncanonical marker states. No import, subprocess, network
call, credential, target, scope, or publisher/entrypoint identity
changes. The commit merged between the two review anchors, which is why
it was outside the LAP 119 diff first reviewed. The verifier's fail-fast
on the stale workflow blob masked this drift while the workflow entry was
wrong; the corrected pre-landing identity check re-resolves all 23 blobs
at the review anchor and at the current main head and no longer depends
on that ordering.

### Admission review record

2026-12-11: estate ops seat under owner CTO green light (lap
PR-DRAIN-FA4TK-V3) with resident Kimi Pro advisory reviews, nonces
`SZL-KIMI-LAP-FA4TKV2-READMIT-3EA3F533` (parent verdict: ADMIT for the
workflow re-admission) and
`SZL-KIMI-LAP-FA4TKV2-READMIT-ADDENDUM-7C1B4E9A` (addendum verdict:
ADMIT-WITH-CONDITIONS for one combined atomic landing of both blobs;
advisory-never-gating). Seat-run validation: 23-blob identity check at
the anchor (21 match, 2 updated) and re-resolved byte-identical at the
current main head; `git hash-object` recomputation of both changed
blobs from exact bytes; anchor commit signature verified; offline suite
`python -I scripts/test_hf_ownership.py` green
(`scripts/hf-ownership-requirements.txt` installed); the lyte-lattice
`hf-deploy` run on the landing commit performs the live read-only
ownership validation and its identity is recorded in the lap receipts
under mesh/2026-12-11/ouroboros/pr-drain-fa4tk-v3/ in
SZLHOLDINGS/wave-logs. The old registry rejected the new workflow
(lyte-lattice main red since 2026-12-07, e.g. runs 47936982694,
48211440220, 48810991120) and the stale impl entry would have rejected
`a0926abb...` next; the corrected registry accepts the exact reviewed
23-file closure and still fails closed on mutations, unknown workflows,
missing files, and extra registered files.

A11oy operational evidence, recorded without gating this source
admission: at the reviewed anchor the deploy, source-bind and attestation
checks report success, while the new `execution-pin-refresh` check
reports failure. That failure sits in the A11oy execution-handoff lane
disclosed below; it does not create a new Lyte write lane and does not
affect source ownership.

This admission covers Lyte source ownership only. It does not authorize
the LAP 119 runtime path, prove a green A11oy handoff, or cure the
disclosed A11oy operational risks (PIN_ATTESTED_REVISION_MISMATCH
exposure, missing `if: always()` on the pin-refresh artifact step,
best-effort rollback limits, externally mutable estate-banner-v2.svg).
A rendering exception in the generated-flagship publisher, which runs
before Lyte in the same estate process, can prevent Lyte publication:
an availability risk, not an authority change. A successful Lyte
delegation receipt establishes source authority only, not banner
rendering, generated-card publication, handoff, or runtime readiness.


## Workflow review at `6a057e609851f18ec855dc430482ca014fa3b622`

[Run 46521033462](https://github.com/szl-holdings/lyte-lattice/actions/runs/46521033462)
rejected the whole workflow at the exact-blob check. GitHub verifies the
signature on the inspected A11oy commit. Compared with the November 25
admission, 22 of 23 files match byte for byte. Only `.github/workflows/hf-sync.yml`
changed, from `ad029ab35e92c91e153358882944949066e0a4a3` to
`df78f023c5485d8aae8226dd4c831e4e7ce6b17d`.

The complete YAML diff changes one job, `deploy`, whose target is
`SZLHOLDINGS/a11oy`. It advances the reusable deploy workflow from
`5f140bab8adb64fe25252d8832b67b1f43a56c36` to
`816b83265b2eb5e4b73f6dab21e67eb28d53381f` and supplies four release inputs.
They identify the manifest, served HTML, API contract, and model revision
binding. The job retains its previous condition, dependencies, permissions,
secrets and existing inputs. The `publish-vertical-flagships` job and every
publisher code file used by the Lyte verifier match the preceding admission.
The verifier continues to require the entire workflow blob and all 23 exact
file identities. This review covers Lyte source ownership.


## Closure admission at `dd3198d427d2a28dd060b54f4de693ab4f39a9ca`

GitHub reports a valid verified signature for this A11oy commit. Compared with
`222fad393de3c66ddba365bbc47b477568ac570b`, 21 of the 23 reviewed Git blobs are
identical. Two blobs changed. The exact-blob gate is unchanged: the previous
registry rejects both, which is why lyte-lattice main stayed red.

### Why run 45632842303 failed

Lyte-lattice run
[45632842303](https://github.com/szl-holdings/lyte-lattice/actions/runs/45632842303)
(2026-11-25T14:20Z, main `4ae9a16`) exited in `validate_publisher_closure`
before any backend source read:

`Publisher dependency requires a reviewed exact Git blob: .github/workflows/hf-sync.yml`

The workflow checks out `szl-holdings/a11oy` at `main`. At that minute the
workflow blob was `46d91291729b9496ebbffe0499d89661f15fda48`, from a11oy #3876
(`0d611051c638`, "chore(deps): bump the actions group with 5 updates"). Against
the previously admitted blob that diff is one line, inside
`publish-vertical-flagships`: `step-security/harden-runner` moves from
`1d88384fd173af6ecb012dfd0264a306b711241a` (v2.22.4) to
`aebdcf6156ab6691adf63218240e476564a1ed4c` (v2.23.0). `egress-policy` stays
`audit`. No other job, permission, secret, scope, publisher command, or Space
target changes in that commit. The Lyte publisher blob was still
`7c533d753a2b913a77bb71074f04aa5b753b0392`.

### Workflow bytes admitted now

`.github/workflows/hf-sync.yml` moves from
`ad029ab35e92c91e153358882944949066e0a4a3` to
`df78f023c5485d8aae8226dd4c831e4e7ce6b17d`. That blob is first present at
a11oy `6e44661bab` (a11oy #3770 via .github #1074) and is the file at
`6a057e609851f18ec855dc430482ca014fa3b622`. Relative to
`ad029ab35e92c91e153358882944949066e0a4a3` the complete diff is:

- **'deploy-source-bind-attest'.** The reusable workflow pin moves from
  'szl-holdings/.github/.github/workflows/reusable-hf-deploy.yml@5f140bab' to
  '@816b832' (.github #1074). Four new inputs bind the
  publisher-generated release manifest: 'release-manifest-file'
  ('.szl-release-manifest.json' committed placeholder), 'release-served-artifact'
  ('console/index.html'), 'release-api-contract' ('docs/api-contract.md'),
  and 'release-model-identity-args' ('A11OY_ALLOY_GGUF_REPO@A11OY_ALLOY_GGUF_REV').
  No permission, secret, scope, or Space write changes; the smoke-path set is
  unchanged. The prior admitted move ('2dd85646' to 'ad029ab3': #3876
  harden-runner pin plus #3861/#3935 rerun evidence aliases) stays in the cumulative
  history.

Admission review 2026-11-30: estate ops seat with resident Kimi Pro advisory
(GO, high confidence, no gate weakening, no authority expansion); all 20 pinned
closure scripts plus publisher and entrypoint verified byte-identical between
the prior admission and a11oy main 6a057e6098 before re-admitting the workflow blob.

### Lyte publisher bytes admitted now

`scripts/hf_publish_lyte_enterprise.py` moves from
`7c533d753a2b913a77bb71074f04aa5b753b0392` to
`5d938ce3406ca6464c290e42bb31723017afa23c` in a11oy #3928
(`a254266019b856a950aeaca7c52e2d40eceaba21`). The diff is two lines:
`EXPECTED_VERSION` `"4.0.0"` to `"4.0.1"`, and the adjacent comment that names
the application version. `HF_REPOSITORY` stays `SZLHOLDINGS/lyte`, `ORIGIN`
stays `https://szlholdings-lyte.hf.space`, `SOURCE_REPOSITORY` stays
`szl-holdings/lyte-services`, and `SOURCE_REQUIRED_CHECKS` is unchanged.
`szl-holdings/lyte-services` `lyte/__init__.py` on main
(`6a456fc61323b063547cc97cc1a2f09d9ef5af51`, signature verified) defines
`__version__ = "4.0.1"`. The controller pin stays
`szl-holdings/.github@163a61fd9759e5ecc3c2daf13e528f7b281ff81d` (blob
`3fa968416a3623d66b5b5b64abf8b830cc854e1c`). No visibility, credential, or
target change.

The entrypoint blob and the other 20 dependency blobs are unchanged. This
records agent source review of those bytes, not a GitHub review approval,
human-owner approval, independent execution, or production authorization.
Admitting the previous workflow blob alone would still fail: a11oy main no
longer has it, and the publisher blob has also moved.

## Shared entrypoint change at `222fad393de3c66ddba365bbc47b477568ac570b`

GitHub reports a valid verified signature for this A11oy commit. Compared with
`02fe78903c859aa7ef570b96bcb36724b5d59bb4`, 22 of the 23 reviewed Git blobs are identical. The remaining
entrypoint, `scripts/hf_publish_vertical_flagships_v4.py`, changed from
`199cd4d30e86c6b0e01aeb7818803bb7d68d6a70` to `431cf201e7e268f18ac3d4f0dace1c71ac49b6a8` in [A11oy #3835](https://github.com/szl-holdings/a11oy/pull/3835).
The complete diff adds the standard-library import `urllib.parse`, named Sentra
check contexts and an App ID, and revises `_sentra_source_admission`.

The explicit Sentra route requires a consistent inventory of positive,
App-bound protection contexts. It verifies checks for the main revision by
name and App identity. Two PR-only checks are required in the protection
policy and excluded from that main check-run lookup. This concerns the
explicit `sentra` route. Lyte admits the default `estate` and explicit `lyte`
routes, whose dispatch, publisher, source checks and target have identical
bytes to the previous review. A regression test exercises the verifier's
rejection of an explicit Sentra workflow scope before reading source evidence.

This record covers the read-only Lyte source verifier. Sentra check authority,
provider publication and runtime verification require separate evidence.

## Previous workflow admission

The presentation package's read-only ownership verifier admits exact Git blobs
from `szl-holdings/a11oy`. The complete 23-file closure below received agent
source review at verified commit `02fe78903c859aa7ef570b96bcb36724b5d59bb4`
on 2026-11-19 UTC. It supersedes the admission at
`382683add52d47abfd9e3f773e2e5373f9d383b7`: only the bound workflow blob changed,
from `b7c70df2948bee1b9a37ebe36ea90b3452a4a212` to
`2dd856466cf59ffb5e4eafb95803144e74348168`. The other 22 files, including both
dynamic blobs, are unchanged and no executable dependency was added or
removed. The closure analyzer, exact-byte rejection rules and source-evidence
gates are unchanged. This records agent source review of those bytes, not a
GitHub review approval, human-owner approval, independent execution, or
production authorization.

### Changes reviewed for the previous workflow admission

- **Canonical A11oy preflight deploy window: automatic-release freeze.** All
  three hunks of the `b7c70df2` -> `2dd85646` diff are in `preflight`, in the
  closed-window step. It reads repository variable
  `A11OY_AUTOMATIC_RELEASE_FREEZE` as `RELEASE_FREEZE`; when the Space is
  `RUNNING` with a known live revision and the variable is set to anything
  other than empty or `false`, the step exits 1 with
  `PUBLICATION_HELD_AUTOMATIC_RELEASE_FREEZE` before any capture or admission.
  It only adds a hold: the paused-Space, `open_deploy_window` dispatch and
  fenced-admission paths are otherwise unchanged. The
  `publish-vertical-flagships` job is byte-identical in both blobs (124
  lines), so no Lyte publisher, entrypoint, sibling publisher, publication
  target, scope, permission, secret, or Space visibility changes. The hunk
  arrived in a11oy #3727 (`850dcf6a`).

Validation re-ran the full closure comparison against a11oy `02fe7890`
(23 files; only the workflow blob differed) and the offline ownership suites
with the updated registry. The previous registry rejects the workflow blob,
so the next lyte-lattice main run would fail.

## Previous admission

Commit `382683add52d47abfd9e3f773e2e5373f9d383b7` (2026-11-18 UTC) admitted
workflow blob `b7c70df2948bee1b9a37ebe36ea90b3452a4a212`, superseding
`0797ad096736b77bd45330ca5ebe0f14e82875ec`. That review is not reopened. Its
reviewed changes were:

- **Canonical A11oy preflight deploy window.** Every hunk of the
  `a30d6ca3` -> `b7c70df2` diff is in `preflight`. When the Space stage is
  `RUNNING` and a live revision was read, the closed-window step now runs
  `.github/scripts/await_hf_configuration_handover.py capture` and
  `.github/scripts/admit_hf_fenced_runtime.py`, and continues only if that
  admission of a CLEAN/FENCED writer succeeds; every other closed-window state
  still exits 1 with `PUBLICATION_BLOCKED_DEPLOY_WINDOW_CLOSED`. The step's
  comment is rewritten to match and the two admission reports are uploaded.
  Both helpers run only in `preflight` and stay outside this closure. The
  `publish-vertical-flagships` job is byte-identical in both blobs (124
  lines), so no Lyte publisher, entrypoint, sibling publisher, publication
  target, scope, permission, secret, or Space visibility changes. The hunk
  arrived in a11oy #3685 (`382683a`), whose GitHub review list is empty.

Validation re-ran the full closure comparison against a11oy `382683a`
(23 files; only the workflow blob differed) and the offline ownership suites
with the updated registry. The previous registry rejected the workflow blob
(the failure on lyte-lattice main at `196b48d`, which landed seconds after
#3685).

Earlier admission:

Commit `0797ad096736b77bd45330ca5ebe0f14e82875ec` (2026-11-18 UTC) admitted
workflow blob `a30d6ca31f69fe58816180888ea53b12ce6380b8` and combined intelligence
publisher blob `1b70e6fdb96f71613a1fb49cbb71c274d3c68f31`, superseding
`06fecb6a836d5c10d04e638ab91df4e6db79ce52`. That review is not reopened. Its
reviewed changes were:

- **Workflow, canonical A11oy jobs only.** Every hunk of the
  `f091a186` -> `a30d6ca3` diff is in `preflight` or `runtime-config`. Both
  jobs gain longer timeouts (15 -> 50 and 20 -> 55 minutes), capture the
  serving writer before each Series-A and GDW configuration write, wait for
  the writer handover after it through
  `.github/scripts/await_hf_configuration_handover.py`, and upload the four
  extra reports. That helper runs only in those two jobs and stays outside
  this closure. The `publish-vertical-flagships` job is byte-identical in both
  blobs (124 lines), so no Lyte publisher, entrypoint, sibling publisher,
  publication target, scope, permission, secret, or Space visibility changes.
  The hunks arrived in a11oy #3608 (`b9d0d11`, blob `d77744da`) and #3626
  (`0aba9e7`, blob `a30d6ca3`). Both GitHub review lists are empty.
- **Combined intelligence publisher.** The `c4191e7f` -> `1b70e6fd` diff adds
  the `khipu-governed-public` model alias (the same
  `SZLHOLDINGS/SZL-Khipu-1.5B-GGUF` repository as `khipu-gguf-public`) and,
  for the `lyte` vertical only, expects that alias in the profile models and
  five profile tasks instead of four. These are read-only verification
  expectations after publication; no write target, credential or Space
  changes. The hunk arrived in a11oy #3651 (`3c8ee43`), whose GitHub review
  list is empty.

Validation re-ran `scripts/verify-hf-ownership.py` against a11oy
`0797ad09` with the updated registry. The previous registry rejected the
workflow blob (the failure on lyte-lattice main at `8e0f798`).

Earlier admission:

Commit `06fecb6a836d5c10d04e638ab91df4e6db79ce52` (2026-11-05 UTC) admitted
workflow blob `f091a186c46ccb1db48803862a5167c78d685265` and superseded
`d3aee5e86b57def71addc04c0510a7b23c752cff`. That review is not reopened. Its
reviewed changes were:

The diff of `.github/workflows/hf-sync.yml` against the previous admitted blob
is two hunks. No Lyte publisher, entrypoint, sibling publisher, publication
target, scope, permission, secret, or Space visibility changes.

- **Canonical A11oy preflight.** In `preflight`, "Require an open deploy
  window while SQLite lives on the bucket mount" no longer warns and continues
  when the window is closed. A `PAUSED` stage or an explicit
  `open_deploy_window` dispatch still sets `open=true`. Otherwise, when the
  stage is `RUNNING`, the step reads `$CANONICAL_ORIGIN/api/build-info`
  (`https://szlholdings-a11oy.hf.space`, Space `SZLHOLDINGS/a11oy`) and sets
  `open=false` only if `build.revision` equals `GITHUB_SHA`. Every other
  closed-window state exits 1 with
  `PUBLICATION_BLOCKED_DEPLOY_WINDOW_CLOSED`. This is the canonical A11oy
  Space job, not the Lyte publisher. The hunk arrived in a11oy #3221
  (`bb950a8b65b8633a5ada713c6bc250c40a79c31b`), whose GitHub review list is
  empty. That commit's workflow blob was
  `d9a115a3f9d14e9a4129bfd3016663dcce2d488f`.
- **Flagship job action pin.** `publish-vertical-flagships` changes one
  action pin: `step-security/harden-runner` from
  `dc2769abcc0fcfbadfc1df54081c1608579ef6b2` (v2.22.2) to
  `46b06cea07f9e64621fdf066ba77ac6915163d43` (v2.22.3), still
  `egress-policy: audit`. The job condition, needs, concurrency, secrets, and
  publisher command are unchanged. The hunk arrived in a11oy #3166
  (`d0226bb82b38255bc58131a8436fd4196e320402`), a Dependabot merge whose
  GitHub review list is empty. That commit is where blob
  `1f0b9f80893f1df021870df3608c424a40df96ab` first appears. The same blob is
  still the file on `06fecb6a`.

Validation used the exact 23 files from `06fecb6a`. The previous registry
rejected the workflow blob; the updated registry derives the same complete
closure and rejects mutations of all 23 files, including an unknown workflow.
Offline authority and failure-receipt regressions remain required. The
fixture evidence and static closure check do not execute publisher code,
install provider SDKs, contact Hugging Face, or establish that backend
checks currently pass.

Earlier admission:

Commit `d3aee5e86b57def71addc04c0510a7b23c752cff` (2026-11-03 UTC) admitted
workflow blob `2bd1510285ad7d40dc2af3f11420de927438b329` and superseded
`deb1aa4f24252747b72edfe77905fe7567d11716`. That review is not reopened. Its
workflow delta was inside `execution-handoff`: failure outputs through
`GITHUB_OUTPUT`, a separate failure-receipt path, and split success and
blocked artifacts. `publish-vertical-flagships` was byte-identical in that
delta. The handoff helper blob `d7c7a15df68c73f6c264948e43ef3035feb92315` and
collector blob `85246d7d9b1b6057c5141889944f9a4c19b50fd8` stay outside this
closure.

## Admitted scope: the default estate route, not Lyte alone

The `publish-vertical-flagships` job in `hf-sync.yml` runs
`scripts/hf_publish_vertical_flagships_v4.py` without `SZL_FLAGSHIP_SCOPE`.
The entrypoint therefore takes its default `estate` route. That route runs
three publishers in one Python process, loading each with `exec_module`:

1. the generated-flagship publisher (Terra, Sentra, Counsel and Finance shells);
2. the source-owned Lyte publisher;
3. the combined vertical-services intelligence publisher.

Earlier admissions covered only the Lyte files. They did not cover the sibling
publishers that run before and after Lyte in the same process. This admission
binds the whole route, plus the job's own gates: the exact-main ownership
check, the vertical plan gate and the completion helper. An explicit
`SZL_FLAGSHIP_SCOPE=lyte` runs a subset of this closure and is also admitted.
Every other scope (`finance`, `sentra`, `terra`, `counsel`) does not publish
Lyte and fails closed. So does any non-literal scope value.

| Path | Git blob | Role |
| --- | --- | --- |
| `.github/workflows/hf-sync.yml` | `51785d4363aaa7044c698fda64c80b7a7b0c27a9` | Workflow; job invokes the entrypoint with the default scope |
| `scripts/hf_publish_vertical_flagships_v4.py` | `a880b18a9ffef789886ad1b395fbaedc562d4b81` | Entrypoint and scope dispatch |
| `scripts/hf_publish_lyte_enterprise.py` | `5d938ce3406ca6464c290e42bb31723017afa23c` | Lyte publisher (`SZLHOLDINGS/lyte`) |
| `scripts/szl_release_guard.py` | `f6c7bc02df02076388be5fa0b6949d8929cc2ba2` | Lyte release primitive |
| `scripts/lyte_enterprise_live_contract.py` | `494116f65b24ea5b8a516abde31668be2248cbf4` | Lyte live contract |
| `scripts/hf_existing_space_guard.py` | `ebab5d507ba589bb64d01a45bf32a03c2b52cb45` | Existing-Space guard on `HfApi.create_repo` |
| `scripts/hf_exact_main_ownership.py` | `6e95133ac74f0d05d5372ed68022a691ceaa15c2` | Job gate: exact protected main |
| `scripts/estate_repair_dispatch.py` | `0ba5f87268c43b60cb85fd0bcc519b6be7b94633` | Job gate: approved vertical plan |
| `scripts/estate_child_completion.py` | `202a41f5557fa5c9a121729e8e7b07fb271917e2` | Job gate: completion receipt |
| `scripts/hf_publish_vertical_flagships_v4_impl.py` | `a0926abb76732250ed00ff27af949b43c5dcda15` | Generated-flagship overlay (runs before Lyte) |
| `scripts/_hf_publish_vertical_flagships_v4_impl_base.py` | `419931621a3d7de4da233840762761c4207007f5` | Generated-flagship writer |
| `scripts/hf_finance_read_proxy.py` | `56ec9cd7df6eef37e59395ce35e010637487211c` | Finance projection emitted into the Space app |
| `scripts/hf_flagship_runtime_contract.py` | `d9394a81a7407ca36e55ed1b068fbf11f3b2acc8` | Generated Space Dockerfile and requirements |
| `scripts/hf_finance_workspace.py` | `6bf54deb552bdf94578cef45f84ead8a2318c3aa` | Finance presentation |
| `scripts/hf_finance_research_workspace.py` | `18ba3c0a1feb776e7f12f46c5b69b6069b597180` | Finance presentation |
| `scripts/hf_finance_signed_workspace.py` | `febc20a7dc1391d35397bb81e38222135eb3d100` | Finance presentation |
| `scripts/hf_finance_functional_gate.py` | `7d1d1bb9a7d44add13e7f06d8ed5904d8fddb21b` | Read-only Finance public witness |
| `scripts/hf_finance_projection_manifest.py` | `4d00c2d0b1005c4f23f37c810754bdeb7eff4453` | Finance manifest and immutable Hub readback |
| `scripts/hf_vertical_native_presentation.py` | `a4a1b1dc0598b08438770e8771709521b28cddbb` | Source-owned presentation projection; no provider access |
| `scripts/hf_sentra_upstream.py` | `11e799ca6c8feb270888209188088a7f86c44fe3` | Emitted Sentra observation budget and bounded cache |
| `scripts/hf_publish_vertical_services_intelligence_v4.py` | `1b70e6fdb96f71613a1fb49cbb71c274d3c68f31` | Combined publisher, intelligence layer (runs after Lyte) |
| `scripts/hf_publish_vertical_services_frontier_v3.py` | `69b19505d307f22faeee49a98d11c97a58abd603` | Combined publisher, frontier layer |
| `scripts/hf_publish_vertical_services.py` | `3f51f74299235e99d3a1fce3b1eae3163014beba` | Combined writer (`SZLHOLDINGS/vertical-services`) |

## What the sibling publishers do

- **Generated flagships.** This route writes the existing `SZLHOLDINGS/terra`,
  `sentra`, `counsel` and `finance` Spaces. Each file is a separate
  `upload_file` commit with no parent compare-and-swap, followed by
  `restart_space`. The route then polls public endpoints for up to 30 minutes.
  The entrypoint strips Lyte and Vessels from this writer.
- **Space creation on this route.** On the estate route the existing-Space guard
  reuses an existing Space. It delegates to `create_repo` only after an exact
  404, so both sibling writers can still create a missing public Space. Only
  the selected single-target scopes block creation.
- **Combined vertical-services.** This route writes `SZLHOLDINGS/vertical-services`.
  It creates the `SENTRA_SIGNING_KEY` Space secret only when absent (a random
  value, never printed) and sets the `SZL_SOURCE_REVISION` Space variable. It
  checks out `szl-holdings/vertical-services` at the tip resolved by the
  entrypoint, which must pass that repository's Python contract suite. It then
  runs a separately pinned controller,
  `szl-holdings/.github@c889276e51e7d954c4bba8b216f86fc7577721fa`
  (blob `9d5b90b8bbf04e6d46ef0f971fc65604e1323b1b`), in a subprocess.
  Publishing (`--require-default-branch-tip`), restart and attestation all
  happen in that subprocess.
- **Finance helpers.** Most of these files are presentation strings or code
  emitted into the Space. The functional gate and the projection manifest only
  read: they make fixed public HTTP requests and immutable Hub readbacks, with
  no credentials.

The Lyte publisher still targets only backend `szl-holdings/lyte-services` and
the existing Space `SZLHOLDINGS/lyte`. It requires a verified current backend
commit, all 17 source check names, the GitHub Actions app identity, and its
separately pinned controller,
`szl-holdings/.github@163a61fd9759e5ecc3c2daf13e528f7b281ff81d`
(`.github/scripts/hf_deploy_from_dockerfile.py`, blob
`3fa968416a3623d66b5b5b64abf8b830cc854e1c`). Both controllers are checked
against their blobs before execution.

## How the verifier binds the route

The verifier's offline tests require the pinned YAML parser in
`scripts/hf-ownership-requirements.txt`. Install it with
`python -I -m pip install -r scripts/hf-ownership-requirements.txt`, then run
`python -I scripts/test_hf_ownership.py`. The read-only workflow installs the
same requirement before its tests and ownership check.

Caller permissions and credential references are inspected after YAML parsing.
Workflow permissions must explicitly grant `contents: read`; job overrides may
only reduce permissions or retain read access. Duplicate keys, merge keys,
anchors, aliases and explicit tags are rejected. Secret contexts are checked in
decoded scalar values, including bracket indexing and YAML escapes. These checks
validate the declared caller contract; they do not execute or prove arbitrary
action and shell code safe. Authority JSON with duplicate keys is rejected.
Authority manifests must contain object-shaped
public bodies and policy, with canonical slugs represented as a list of nonempty
strings. These validation rules do not change the admitted publisher blobs.

Before it looks up evidence, reads checkout revisions or writes an admitted receipt, the
verifier makes four checks:

1. Every admitted path must have its exact reviewed blob; CRLF and LF bytes are
   distinct identities. The supplied workflow must equal the admitted copy.
2. The entrypoint must read `SZL_FLAGSHIP_SCOPE` exactly once, through
   `os.environ.get` or `os.getenv` with the literal default `estate`. `os` must
   be the genuine module: imported, never rebound, shadowed by a parameter,
   patched (`os.environ = ...`) or passed on. That read must be the only binding
   of its name inside a module-level function, and that function must be what
   `if __name__ == "__main__":` runs, with no exit before the selector. The
   verifier then evaluates the dispatch for each admitted value. `estate` must
   fall through every scope test to the estate route, and `lyte` must leave
   through the return of `if scope == "lyte":`. Scope tests may compare with a
   literal (`==`, `!=`) or test membership (`in`, `not in`) in a literal set or
   a single literal module constant. Anything else fails closed: an
   unevaluable test, a scope use inside a loop, `try` or nested function, or a
   branch that captures either value first. The invoking job and the
   workflow-level env may select only `estate` or `lyte`.
3. The workflow roots are every repository program the invoking job runs, and
   the closure is derived from them statically, with AST only and no
   execution. The derivation follows `__file__`-anchored paths (`HERE / "x.py"`,
   `with_name`, `parents[n]`), `scripts/...` literals, sibling imports,
   `importlib`/`runpy` targets and `-m` module arguments, transitively.
   Python, shell and JavaScript/TypeScript suffixes are all code, including
   `.jsx`, `.tsx`, `.mts` and `.cts`. The following fail closed:
   - a relative import, or a path escaping the repository;
   - any import outside the standard library and `huggingface_hub`;
   - a loader target unless it is a literal, a `__file__`-anchored path, or a
     parameter whose every same-module call site resolves the same way (the
     entrypoint's `load_module` chain). The anchor must be exact where the
     loader runs. Every binding the load can observe in its own scope must be
     an anchored assignment. An anchor in an unrelated function, or one
     overwritten by any other binding (assignment, loop, `with`, `except`,
     walrus, augmented assignment, import, `global`, parameter), does not
     count. Neither does a rebound `__file__`, a non-genuine `os.path` or a
     shadowed `pathlib` constructor;
   - any directory enumeration (`os.listdir`, `os.scandir`, `os.walk`,
     `glob.glob`/`iglob`, `Path.glob`/`rglob`/`iterdir`/`walk`), anchored or
     not, because the job runs at the repository root. Listing is recognised
     by name on any receiver, and through aliases: `import os as o`,
     `from os import listdir as ls`, `from os import *`, `L = os.listdir`, and
     by string through `getattr`, `methodcaller` or subscripts. A listing
     module may appear only as an attribute receiver or in a literal
     `getattr` probe, such as the release guard's `getattr(os, "O_NOFOLLOW", 0)`.
     Only the genuine `ast` module's `walk` is exempt. The one exception is a
     glob on an unanchored path whose literal pattern ends in a concrete,
     wildcard-free, non-code suffix. That covers the Lyte publisher's
     run-local `*.json` replay-journal check, which cannot select code.
4. The derived closure must equal the admitted registry exactly. An
   unreferenced registered file is rejected, and so is an unregistered helper.

The receipt records the closure under `publisher_execution_closure`: the
reviewed commit, workflow roots, scopes, every admitted path and blob,
`lyte_only: false`, and the repository data files the route reads without a
blob binding. Unrelated publisher-repository commits remain admissible only
while this entire closure is byte-identical; the exact checkout revision is
recorded.

## Remaining limits

The workflow opts into a separate `szl.lyte.canonical-delegation-failure/v1`
receipt with `--failure-output` when verification fails. Its state is `BLOCKED`,
source authority is unverified, and no provider write or runtime acceptance is
asserted. It records the failed stage and hashes of inputs already read before
the failure. It does not claim checkout identities or run any new subprocess,
source read or network request during failure handling. Exception text and
source contents are excluded. The original exception still exits nonzero, and
the workflow attempts artifact retention even after failure. Without this
explicit option, the CLI still writes no receipt on rejected admission. The
failure and admitted output paths must differ. A failure receipt does not admit
a new publisher blob or replace the review required below.


- Exact blob binding means any change to any of these 23 files, including
  unrelated Terra, Finance or vertical-services edits, turns this verifier red
  until it is reviewed again.
- Data inputs are disclosed, not bound. These are the Terra forge bundle under
  `deployments/vertical-forge/terra/`, the Finance component manifests under
  `verticals/puriq-markets/runtime/components/`, the run's own flagship receipt, `scripts/hf_vertical_native.css`, and the
  canonical design/icon data under `console/assets/szl/`. The descriptor-based
  native asset reads are not enumerated in `unbound_data_references`; this
  admission discloses them explicitly. The publishers parse them as data and check the Terra bundle's
  hash chain themselves.
- Out of scope: the external controller bytes (pinned by blob inside admitted
  code), the `vertical-services` and `lyte-services` sources, third-party
  actions and the `huggingface_hub` package.
- The derivation is static. It cannot see paths passed indirectly through
  helper parameters from non-literal sources, so exact-blob review remains the
  authority for that. The same applies to dynamic namespace writes
  (`globals()[...]`, `exec`), attribute names computed on objects other than
  a listing module, in-process environment mutation before the scope read,
  and what each dispatch branch's call does once reached.
- The generated-flagship publisher runs before Lyte in the same process and can
  poll for up to 30 minutes inside a 50-minute job. That is an availability
  risk for the Lyte publication, not an authority change.
- This admission records what the route does. It does not approve the sibling
  writers' create-on-absence or non-atomic per-file uploads for the other
  Spaces.

No provider code is executed by this presentation verifier. Its source checks,
current-tip recheck, canonical-target policy, read-only permissions, and
prohibition on local publisher credentials remain required. The retired
`SZLHOLDINGS/lyte-lattice` Space remains retired. A successful delegation receipt
establishes source ownership only, not runtime readiness or live deployment.
