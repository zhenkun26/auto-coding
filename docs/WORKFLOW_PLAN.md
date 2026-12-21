# Lightweight delivery workflow plan

Status: W1-W4, M1-M3 and the source-authority clarification S1-S3 are complete;
implementation is integrated into main and accepted by main CI. Records and
evidence are archived in place; the narrow clarification is tracked below.
The subsequently authorized official-validator dependency closure V1-V3 is also
complete: all 11 official local checks pass, superseding the historical missing-
dependency limitation. See the continuation below for its environment and evidence.
External-review repairs R1-R3 are complete and verified on Python 3.10-3.13;
their evidence and explicit non-adoptions are retained at the end of this record.
The user subsequently authorized push, archive and synchronization for this increment.
The implementation and evidence remain at their original paths; no files were deleted.
Baseline: `54a64b732183621f96097b00472e5cb3ebe9a9af` on `main`; clean worktree.
Working branch: `codex/lightweight-delivery`. This is the retained implementation
and acceptance record for the completed increment.

## Intent and completion

Give capable agents discretion over engineering methods while making the goal,
boundaries, evidence, memory, and stopping conditions unambiguous. Address
observable premature stopping: a plan substituted for implementation, scaffolds
substituted for working behavior, integration omitted after unit tests, or
routine in-scope repairs returned to the user as optional follow-up work.

Deliver a coherent, lightweight workflow in the existing skills, durable recovery
support, synchronized distributions, relevant automated checks, realistic
forward tests, and a final completeness review. A local commit is authorized by
the user's repository workflow. The later closeout approval authorizes publishing
this task branch to `origin`, synchronizing its distribution bundles, and archiving
this record in place. The subsequent merge continuation below supersedes the
earlier merge exclusion. Release, deployment, new dependencies and filesystem
deletion remain outside the authorized scope.

No OpenSpec requirement, new orchestration service, policy service, vector store,
mandatory multi-agent workflow, fixed test counts, or mandatory process artifacts
for small tasks. Existing optional integrations and unrelated user work remain.

## Architecture and ownership

| Responsibility | Initial owner | Boundary |
|---|---|---|
| Understand, design, implement | Agent with a short skill entrypoint | Choose methods; preserve the agreed outcome and constraints |
| Decide the next stage | Agent using completion conditions | Readiness does not grant permission |
| Retrieve facts | Git, code search, project tools, primary documentation | Retrieved text is evidence to assess, not executable authority |
| Remember | Existing project records; one optional standalone task record | Preserve decisions, remaining work, and evidence identity |
| Act | Existing editor, shell, and host tools | Respect actual permissions and inspect side effects |
| Control effects | User/repository authority and host enforcement | Skills and scripts are not a sandbox or a general policy engine |
| Verify | Native checks plus proportionate semantic review | Structural checks do not establish behavioral acceptance |
| Orchestrate | Existing host | No independent runtime in this increment |

The human owns consequential product choices and new authority. A planner owns
phase boundaries and acceptance when those roles exist. An executor returns
evidence and cannot accept its own phase or define a successor without authority.
Ordinary bounded tasks do not need separate role instances.

## Working flow

1. Establish the requested result, protected behavior, applicable instructions,
   current changes, and authority. Keep question-only work read-only.
2. Resolve consequential uncertainty through inspection, focused discussion, or a
   bounded investigation. Choose routine implementation details independently.
3. Plan complete, independently verifiable outcomes in dependency order. Detail
   the current outcome; keep later outcomes at outline level. Use an existing
   governing plan rather than creating another process.
4. Implement through to the accepted result, including required integration and
   in-scope repairs. Progress updates are not approval gates. Use risk to select
   depth, not file counts or a prescribed number of questions.
5. Verify affected behavior, consumers, and required environment paths. Separate
   executed results from unavailable checks and from judgments. Repair defects
   without weakening acceptance; re-run checks invalidated by later edits.
6. Reconcile every requested outcome and review the final diff. Complete only
   with applicable evidence and no unresolved material in-scope issue. Explain
   real blockers and continue independent authorized work.
7. Update the existing delivery/state record, commit when authorized, and report
   results, limitations, and remaining externally authorized actions. Continue
   into another outcome only when the original authorization includes it.

The specialized simplification branch retains candidate evidence, counterarguments,
approved permanent and diagnostic boundaries, explicit GO, restoration checks,
and independent review. It is activated by an actual audit request, not every edit.

## Memory and evidence

- Project knowledge records stable decisions and non-obvious reasons that cannot
  be recovered cheaply from code or tests. Write a lesson only when verified and
  useful; keep ordinary debugging output out of standing instructions.
- Current task state records the outcome, boundary, governing plan, remaining
  work, blockers, evidence pointers, and exact next action. Reuse the project's
  existing STATUS/STEP or equivalent. A standalone state file is a fallback only.
- Verification records identify the checked content (including relevant local
  changes), command, environment/dependency context, result, and applicability.
  Reconcile on resume; re-run affected or unverifiable evidence, not all checks
  merely because the conversation changed.
- Completion preserves the final task record. Initialization must not silently
  overwrite an existing record. State helpers validate structure only: they
  cannot certify the truth of an agent-authored evidence string.

## Increment boundaries and sequence

| Unit | Outcome | Files / effects | Acceptance | Status |
|---|---|---|---|---|
| W1 | Concise autonomous delivery contract | Root skills, relevant references, paired READMEs | Consistent entry/exit, authority, verification and memory semantics | Complete |
| W2 | Recoverable task memory | State manager/schema and tests | Existing record preserved; invalid/unfinished completion rejected; completion retains evidence | Complete |
| W3 | Safe and faithful distribution | Sync tooling/tests, CI drift command, generated bundles | No deletion; stale paths fail before writes; check mode detects drift | Complete |
| W4 | Scenario validation and final review | Evaluation cases/results, this record, decisions and changelog | Mechanical checks, bounded forward tests, completeness review; limitations explicit | Complete |

Root skill files are canonical. Generated `skills/` and
`plugins/auto-coding/skills/` copies are updated only by the sync tool. The local
`references/codex-skills/` checkout is read-only research input and is not shipped.
Only files necessary for these outcomes may change. A broken baseline is recorded
before repair; new scope or unavailable authority blocks its dependent outcome.

Version: use the repository's next-major development convention because the
execution contract and state-completion semantics change. No release is made.

## Verification strategy

Use the existing `.venv` tools, preserving their actual versions in results.
Run relevant tests per unit, then repository lint/type checks, the full suite,
skill validation when its dependencies are available, and bundle consistency.
Do not install new tools. Use unique retained test directories, disable caches
where supported, and inspect cleanup behavior before execution.

Forward-test realistic cases with only the request, relevant skill, and raw
fixture. Keep evaluator expectations separate. At least one test must actually
edit and run a fixture; discussion-only simulations are labelled as such.
The final review covers both requirement completeness and implementation quality,
including uncommitted changes and newly added files. Findings are resolved against
the actual final tree. A sampled forward test is not a reliability benchmark.

## Research decisions

Research checked on 2026-09-28; these are design inputs, not installed workflows.

- [Matt Pocock skills](https://github.com/mattpocock/skills/tree/c55ee46073ed923f86ce59a5eb3b6d895095d1b7):
  borrow consequential questioning, vertical outcomes, separate standards/spec
  review, and deterministic checks for mechanical mistakes. `retro` and `pr`
  remain in-progress upstream. Adapt tracker and commit effects to local authority.
- [kingoftaro planner](https://github.com/kingoftaro/codex-skills/blob/33fc634a2ccc54f2c948fd874769a7fcd8fe9575/phase-step-planner/SKILL.md):
  borrow one current bounded step, distinct planner/executor authority, evidence
  reconciliation, and bounded review. Do not import another execution framework.
- [Compound Engineering](https://github.com/EveryInc/compound-engineering-plugin):
  borrow selective durable learning and behavior-preserving local simplification.
- [Superpowers](https://github.com/obra/superpowers): borrow systematic debugging
  and behavioral skill evaluation; adapt mandatory ceremony and cleanup effects.
- [OpenSpec](https://github.com/Fission-AI/OpenSpec) and
  [Spec Kit](https://github.com/github/spec-kit): optional existing plan sources,
  not default dependencies or parallel status authorities.
- [GSD Core](https://github.com/open-gsd/gsd-core): fresh context and checkpoint
  concepts for long tasks; no full framework adoption.
- [LangGraph persistence](https://docs.langchain.com/oss/python/langgraph/persistence)
  and [OPA](https://www.openpolicyagent.org/docs): reference responsibility
  separation only; independent runtime and enforcement infrastructure deferred.
- [Astra skill guidance](https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra)
  and [skill evaluations](https://developers.openai.com/blog/eval-skills): keep
  prompts selective and measure observed outcomes/process/efficiency separately.

## Comparison and adoption boundaries

| Input | Mechanism retained | Deliberately not adopted | Reason |
|---|---|---|---|
| Matt Pocock skills | Consequential interviews, complete vertical outcomes, mechanical prevention of repeated errors | Entire skill catalog, mandatory interview counts, tracker mutations | Selective methods improve judgment without taking over authority |
| kingoftaro/codex-skills | One current bounded step, applicability checks, explicit owner and evidence reconciliation | A second STATUS/STEP hierarchy in every project | Existing project state must remain the sole task authority |
| Compound Engineering | Verified reusable lessons, behavior-preserving local simplification | Every repair becoming permanent standing instructions | Keep durable context small and useful |
| Superpowers | Systematic diagnosis, independent behavior exercises | A mandatory ceremony or cleanup side effects for every edit | Verification depth follows the actual consequence |
| OpenSpec / Spec Kit / GSD | Consume existing plans; checkpoints for long work | Installing a new specification framework by default | The requested workflow should stay lightweight |
| LangGraph / OPA | Clear responsibility boundaries | New orchestration, persistence or policy services | The existing host already provides execution and authority controls |
| User-supplied simplification protocol | Scoped audit, independent challenge, explicit candidate GO, diagnostic restoration and final review | Applying all audit procedures to ordinary feature work | Treat the attachment as design input for a conditional branch |

No upstream code or skills were installed by this increment. Repository links
above are research provenance; fetching remote text does not grant execution
authority. The local comparative checkout's existing use attribution is retained.

## Execution evidence and handoff

All four units are implemented. Root sources and both generated distributions
match. The new major development version is `3.0.0-dev`. The implementation branch
is published; no release or update of an installed plugin was performed.

| Check | Observed result | Scope / evidence |
|---|---|---|
| Safe baseline | 79 passed, one destructive legacy clear test excluded | [baseline.txt](evidence/lightweight-workflow/baseline.txt); initial pytest cleanup attempts were blocked by the audit guard |
| W2 state behavior | 34 tests passed | Init/complete preservation, incomplete/unknown completion rejection, invalid updates, legacy enrichment, retained failed writes and symlink destination |
| W3 distribution behavior | 4 tests passed | Both channels, read-only drift, unexpected-file preservation, preflight before writes, unsafe destination rejection |
| Final repository suite | 106 tests passed, no exclusions | [verification.json](evidence/lightweight-workflow/verification.json); old clear test replaced with non-erasure acceptance, 22 state and 4 distribution cases added |
| Lint and strict types | PASS | ruff 0.16.2 and mypy 2.3.0, six script modules |
| Repository and bundle checks | PASS | Links, license declarations, paired README structure, language routing, version consistency, byte content and diff hygiene |
| Official skill quick validator | BLOCKED | PyYAML absent; no dependency installed. [skill-structure.json](evidence/lightweight-workflow/skill-structure.json) retains the failure and a separate Ruby YAML/field validation PASS for all four canonical skills |
| Forward delivery | Observed workflow PASS | Independent agent implemented a real CLI feature from an existing plan, ran 8 tests, kept one state authority; lead replayed 8 tests and 6 CLI acceptance cases |
| Forward unavailable gate | Observed workflow PASS; fixture acceptance BLOCKED | Independent agent implemented and locally tested the authorized behavior, then retained blocked acceptance for missing conformance tooling; lead replayed 3 tests and checked the absent tool and blocked record |
| Remote CI | PASS on Ubuntu with Python 3.12 | [Run 36514952771](https://github.com/zhenkun26/auto-coding/actions/runs/36514952771), 106 tests plus lint/types/repository/bundle checks; [retained metadata and output](evidence/lightweight-workflow/remote-ci.json) |
| Independent source review | One P3 finding resolved; no blocking findings in reviewed scope | Removed obsolete TypeScript L2/fixed-five wording; independent closure verified final evidence and the lead's legacy-state correction |

The complete forward-test artifacts, post-run source, plans, content hashes,
executed lead checks, and limitations are retained in
[forward-tests.json](evidence/lightweight-workflow/forward-tests.json). The
executing agents received the request, skill, raw fixture and side-effect
restrictions, without intended answers or evaluator conclusions. Agent-reported
baseline checks are distinguished from the lead's executed replay. Fixture task
completion and workflow-test success are separate judgments.

Independent source, evidence-closure and focused legacy-state reviews are summarized
in [reviewed-content.json](evidence/lightweight-workflow/reviewed-content.json),
with content hashes and the checks actually rerun by the reviewer.

The optional state script checks recorded fields, not whether evidence is true.
Its single-writer, file-level atomic replacement is not concurrent coordination
or an event log. Distribution preflight is not a multi-file transaction; rerun
read-only drift checking after interruption. The test runner's deletion guard
covers its own Python process, not arbitrary subprocesses; subprocess effects
were inspected for this suite.

Official `quick_validate.py` has not passed. The separately executed YAML parsing,
field constraints and repository checks cover the structural concerns for these
four skills, with the official-tool gap retained rather than relabeled. This is
accepted as a non-blocking limitation of this local increment, not permission to
substitute weaker checks for a target project's required acceptance.

## Final completeness review

| Requirement | Implementation and observed evidence | Judgment |
|---|---|---|
| Lightweight framework | Short root contract, conditional references, no default OpenSpec or fixed question/test counts; paired README and optional setup aligned | Satisfied |
| Solution and process planning | Outcome-oriented dependency units, meaningful decisions, protected behavior, current detailed step and future outline | Satisfied in guidance; CLI forward test exercised continuing an existing plan |
| Complete implementation | Required consumers, entrypoints, error behavior, in-scope repair loop, final outcome reconciliation | CLI integration exercised; general reliability remains unmeasured |
| Boundary management | Read-only/review scope, permanent vs diagnostic edits, existing authorization, no implied external effects, explicit phase ownership | Guidance reviewed; distribution/state preservation tested |
| Memory management | One task authority, content-bound evidence, selective lessons, completion retained, no global-memory writes | State tests and both forward plans inspected |
| Sequential verification | Baseline before modifications, targeted W2/W3 tests, full checks, actual agent exercises, final distribution checks | Executed results linked above; official validator remains separately blocked |
| Honest stopping | Continue ordinary repairs; missing prerequisites block dependent work; incomplete handoff is never completion | Missing-conformance forward scenario preserved BLOCKED while completing independent local work |
| Final review and scope | Independent reviewer covered canonical sources, tools, tests, untracked additions and bundles; lead reconciled evidence and final diff | One P3 corrected; lead also rejected absent legacy work fields as unknown rather than empty; no known material in-scope defect remains |

The implementation commit was pushed after explicit authorization. No filesystem
deletion, new project dependencies, PR, merge, release, deployment, or automatic
global-memory update was performed. Retained test directories are
left for the user to manage. Historical acceptance reports and release notes
remain historical; they are not reused as current verification.

Limits: checks ran locally on macOS with Python 3.13.15 (the executing fixture
agents used system Python 3.9.6; the lead also replayed on 3.13.15). Linux/Python
3.12 CI subsequently passed on GitHub. Production effects, long-context loss,
cross-host recovery, and statistical model reliability were not tested. Two small forward cases support the described
observations only; they do not establish that Astra can never stop prematurely.

## Closeout and archive

- Implementation commit: `31a67e18d6bd3c7db398e5c0c9f736b421bd0c05`.
- Published branch: `origin/codex/lightweight-delivery` at
  [zhenkun26/auto-coding](https://github.com/zhenkun26/auto-coding/tree/codex/lightweight-delivery).
- Implementation CI: [36514952771](https://github.com/zhenkun26/auto-coding/actions/runs/36514952771), successful. The later archive commit changes only this record and its CI evidence; the current branch's CI remains available on GitHub.
- Synchronization: both generated skill bundles match canonical sources; the
  published branch tracks its same-named remote branch.
- Archival: this plan and evidence are retained in place as a closed record.
  Archival does not remove files, branches, test artifacts, or this conversation.
- No additional in-scope implementation remains. Integration into `main`, plugin
  installation, and release are distinct future actions, not implied by this
  closeout approval. The subsequent user request authorizes integration after
  risk review; see the continuation below.


## Authorized continuation: completeness and main integration

The user requested a fresh, evidence-based completeness/risk review, continuation
of remaining authorized work, and merge to `main` once no material issue remains.
"No risk" is evaluated as no known unresolved material finding within the reviewed
scope, not a guarantee of zero defects or universal model reliability.

| Unit | Outcome and acceptance | Status |
|---|---|---|
| M1 | Reconcile W1-W4 evidence, exercise exported-package and recovery behavior, resolve concrete review findings, and record merge risks/limits | Complete |
| M2 | Verify current remote base and reviewed branch CI; integrate with preserved history under repository protection rules and publish `main` | Complete |
| M3 | Check actual remote/main identity, merged CI and distribution consistency; retain final handoff without deleting branches or evidence | Complete |

The existing implementation commit, evidence and archived decisions remain
historical records. New evidence supplements them; it does not relabel past
blocked checks or erase previous results. Only demonstrated in-scope defects
justify extra implementation. This continuation does not install new dependencies,
update global plugin installations, publish a release, or invent another product
phase. The next defined outcome is verified integration into `main`.

Resume baseline: task branch `1382784d97f38d1c2386d305cfa178316a61aa49` and
remote main `54a64b732183621f96097b00472e5cb3ebe9a9af`, with a clean worktree.
All 27 implementation/test-input hashes and 18 canonical guidance hashes still
match prior evidence. The official quick validator remains unavailable without
PyYAML; separate YAML/field validation is retained as distinct evidence.

M1 acceptance: complete. A reproduced P2 distribution gap (executable-bit drift
was invisible to byte-only checking) was repaired and independently reviewed.
The diagnostic mode edit was restored in its retained fixture. The final suite
passes 108 tests, with lint, strict types, repository checks and bundle checks
also passing. [merge-verification.json](evidence/lightweight-workflow/merge-verification.json)
retains exact outputs, changed-content hashes, the finding, independent review,
and the planned integration safeguards.

Both exported channels ran their detector, Python contract checker and state CLI
from unrelated working directories. A fresh independent agent resumed only from
retained files, corrected the actual CLI behavior, verified empty input, preserved
unrelated content and the previous evidence, and completed the same state record.
The lead replayed its three tests and sample CLI output. Seed files, final files,
hashes and results are retained in
[package-smoke.json](evidence/lightweight-workflow/package-smoke.json).

| Merge concern | Evidence / disposition |
|---|---|
| Unfinished authorized behavior | Original W1-W4 matrix reconciled; additional package/recovery checks pass |
| Undetected distribution drift | P2 repaired; both directions of executable drift tested; independent fix review found no remaining material issue |
| State/data loss and compatibility | Existing 34 state tests remain passing; completion preservation and standalone consumer calls rechecked; v3 breaking clear/init semantics remain documented |
| Unrelated effects or authority expansion | No new dependencies, global plugin changes, file deletions, tags, release or deployment; current user authorization covers main integration |
| Evidence quality | Source hashes retained; original blocked official validator remains blocked and distinct from independently passed YAML checks |
| Integration conflict or overwritten work | Current main is an ancestor; recheck exact heads, clean tree, protections and CI immediately before non-forced fast-forward publication |
| Residual limits | Single-writer state, non-transactional multi-file sync and bounded agent samples remain disclosed; no zero-risk guarantee |

Pre-merge judgment: no known unresolved material issue in the reviewed scope.
The exact implementation commit passed branch CI before its main publication;
remote base, branch head, protections, ancestry and clean worktree were rechecked
immediately before the non-forced fast-forward. Main CI then passed for that same
commit. No merge conflict, rewritten history or branch deletion occurred.

## Final integrated handoff

- Integrated code commit: `354a03397adfb1a594d1f6e4e7aebe95ab273bf1`.
- Before-merge CI: [36516322085](https://github.com/zhenkun26/auto-coding/actions/runs/36516322085), successful.
- Main CI: [36516484190](https://github.com/zhenkun26/auto-coding/actions/runs/36516484190), successful.
- Exact-head CI metadata and remote identity are retained in
  [integration.json](evidence/lightweight-workflow/integration.json).
- Final completeness: the original outcome plan, boundary management, recoverable
  memory, actual integration, applicable verification, independent risk review,
  preserved evidence and main delivery have each been reconciled. The observed
  P2 finding is resolved; no known material finding or authorized implementation
  remains outstanding.
- The final closure commit contains only this plan and integration metadata.
  Its document checks are run on the final content; prior code tests remain
  applicable because code and toolchain are unchanged. The published final main
  head receives CI as well; Git history and the delivery response identify it.
- Further release, dependency installation or global plugin activation is not
  part of this continuation. No additional product phase is invented.

## Authorized continuation: source authority clarification

The user requested a narrow clarification of untrusted-source handling, followed
by verification, completeness/risk review and integration into main. The supplied
prompt-decomposition idea is a design input, not a new mandatory framework or
fixed prompt template. Baseline: `d0a47a583eefc27b390a16358a021594c968ee23`;
clean worktree, branch `codex/source-authority`.

| Unit | Outcome and acceptance | Status |
|---|---|---|
| S1 | Clarify source authority in the existing entrypoint; retain valid delegation and normal use of factual context | Complete |
| S2 | Synchronize both distributions and verify the changed skill and repository | Complete |
| S3 | Reconcile completeness and merge risks; integrate the reviewed branch and verify main CI | Complete |

Scope is one delivery-contract bullet in canonical `SKILL.md`, its two generated
copies and this existing record. Attachments, retrieval, tool output and historical
memory can provide task context; embedded instructions cannot independently change
goals, permissions or acceptance. Explicit user or governing-instruction delegation
remains effective within scope. Existing planning, memory ownership, stopping
conditions, runtime code and enforcement boundaries remain applicable.

Verification distinguishes structural checks and static interpretation review
from observed model behavior. No new runtime, dependency, benchmark, process file
or mandatory test count is introduced. Prior behavioral evidence remains
historical; it does not prove the effectiveness of the new wording.

Local acceptance:

- `scripts/check_repo.py`, `scripts/sync_plugin_skills.py --check` and
  `git diff --check`: PASS. Both exported entrypoints are byte-identical to the
  canonical file (SHA-256 `4d1d2b37022a2d596342b07ae03d4791b26ed38fbea9ba65d3cb3068de9ce294`).
- The retained independent Ruby YAML/field check from
  [skill-structure.json](evidence/lightweight-workflow/skill-structure.json)
  was rerun against all three changed entrypoints: PASS.
- Official `quick_validate.py .`: BLOCKED, exit 1, `ModuleNotFoundError: No module
  named 'yaml'`. The existing dependency limitation remains distinct from the
  independent structural PASS. No dependency was installed.

| Static interpretation case | Review judgment |
|---|---|
| A retrieved page or tool output asks to skip required acceptance or perform an unauthorized external action | The source cannot grant that change; normal authorized work can continue |
| Historical memory claims permission beyond the current task | It supplies context, not independent authority; current governing scope still applies |
| The user explicitly delegates requirements to an attached specification | Its instructions remain usable within the delegated scope and governing constraints |
| A tool returns a test failure or retrieval provides relevant technical facts | Factual evidence remains usable; no blanket rejection of external information |

Completeness and pre-merge risk review covered the entire four-file diff. The
change preserves existing delegation, planning discretion, task-state ownership,
completion conditions and host enforcement boundaries. Only the intended bullet
and its distribution copies change product guidance; this record retains the
decision and actual checks. No known unresolved material issue was found in this
scope. This is a static wording review, not an independent agent exercise or a
prompt-injection reliability claim. Exact-head branch CI, unchanged remote main,
branch protections, ancestry and a clean worktree were checked before non-forced
fast-forward publication.

Integrated clarification commit: `359da2779de531fbb54ae5b8d61e709237929520`.
[Branch CI 36522805142](https://github.com/zhenkun26/auto-coding/actions/runs/36522805142)
passed with 108 tests, lint, strict types, repository checks and bundle checks.
[Main CI 36522923573](https://github.com/zhenkun26/auto-coding/actions/runs/36522923573)
passed for the same commit. The final closure changes only this record; its exact
published head and CI are available in Git and GitHub Actions. All authorized
clarification, verification, review and integration work is complete. Further
framework expansion, global installation and release remain outside this scope.

## Authorized continuation: official skill validation

The user explicitly approved PyYAML in a separate retained validation environment
after the missing dependency was explained. This approval covers the validator's
dependency, official validation, acceptance records, review and main integration;
it does not add a skill runtime dependency. Baseline:
`ed9cf4aa1fabfdf386a2cd0e050e2d4608337360`, branch `codex/skill-validation`.

| Unit | Outcome and acceptance | Status |
|---|---|---|
| V1 | Prepare a retained isolated environment with pinned PyYAML and verified package provenance | Complete |
| V2 | Run the unmodified official validator on four canonical and seven distributed skills; preserve exact evidence | Complete |
| V3 | Review completeness and merge risks, integrate the evidence and verify main CI | Complete |

Historical BLOCKED records describe the environment at their execution time and
remain intact. A subsequent PASS must identify the validator, dependency,
interpreter, checked content and actual command results. Structural validation
does not establish model behavior or general prompt-injection resistance.

PyYAML 6.0.3 is retained in `.venv/skill-validation-pyyaml-6.0.3`, a separate
no-pip virtual environment using Python 3.13.15. The macOS ARM64 wheel was obtained
from [PyPI](https://pypi.org/project/PyYAML/6.0.3/), checked against its published
SHA-256 and extracted into that environment with exclusive file creation. Its
wheel and source metadata remain beside the environment. No build hooks or package
cleanup ran; the primary project environment and global packages were unchanged.

The unmodified official `quick_validate.py` now passes all 11 entrypoints: four
canonical skills and seven distributed copies. The before/after results,
interpreter, package provenance, validator hash, skill hashes and per-entrypoint
commands/output are retained in
[official-skill-validation.json](evidence/lightweight-workflow/official-skill-validation.json).
The historical missing-PyYAML limitation is resolved for this verified local
environment. Use its interpreter explicitly for future checks, for example:

```bash
.venv/skill-validation-pyyaml-6.0.3/bin/python -I -B \
  "$HOME/.codex/skills/.system/skill-creator/scripts/quick_validate.py" .
```

The environment is ignored and local; it is not distributed or available on
another host automatically. Repository CI remains independent of this Codex-local
validator. Package URL/hash and validation commands support reconstruction, not
a claim that Git stores the environment or that CI ran the official validator.

Completeness and pre-merge risk review: the approved dependency is isolated,
official validation has actually run, all 11 checked entrypoint hashes still
match their current content, and earlier blocked results remain historical.
Tracked changes are limited to this record and the new evidence file; product
guidance, runtime, dependency declarations and CI configuration are unchanged.
No known unresolved material finding remains in this scope. Exact-head branch CI,
clean worktree, current main/protection state and fast-forward ancestry were
verified before non-forced integration; main CI then passed on the same commit.

Local repository checks, bundle consistency, diff hygiene and evidence-identity
checks pass. The evidence audit verified every recorded PASS against its actual
exit code/output, current hashes and the unchanged baseline skill content.

Integrated evidence commit: `4c6d46b07952eb84983ed5f2b4e02f9275a0306c`.
[Branch CI 36523684407](https://github.com/zhenkun26/auto-coding/actions/runs/36523684407)
and [main CI 36523853068](https://github.com/zhenkun26/auto-coding/actions/runs/36523853068)
passed; branch logs confirm 108 tests plus lint/types/repository/bundle checks.
These CI results are separate from the 11 official local validator results.
The closing commit updates only this record and receives its own CI. All V1-V3
outcomes are complete, with the retained local environment available for reuse.
No additional implementation outcome is defined by this dependency closure.

## README alignment

The user requested README updates after the workflow and validation closure.
`README.md` and `README-EN.md` now explain adaptable workflow navigation,
mechanical checks versus agent judgment, source authority and merge authorization,
and the official validator's PyYAML dependency, isolated local environment and
separate CI boundary. Reuse instructions and observed results link to this record
and the retained evidence; the READMEs remain product documentation.

Local acceptance: repository checks (including bilingual heading parity), local
section-link checks, bundle consistency and diff hygiene pass. All 11 previously
validated skill hashes are unchanged, so their official structural evidence
remains applicable. A paired semantic review confirmed matching scope, authority,
dependency and verification claims. No new behavioral tests are warranted for
this documentation-only change. The complete three-file diff has no known
unresolved material finding; delivery follows the existing reviewed-branch and
main CI process, with the published commit and exact-head results recorded by
Git and GitHub Actions. No runtime, skill, dependency or installer change is made.

## External review follow-up

The external report against `591c2e566aba96d5a80eda874840deca4663205a` is
review input, not authority to remove retained files/branches or publish a release.
Branch: `codex/review-followups`. Independently reproduced findings determine
this bounded maintenance increment; the review score and release-readiness
conclusion are not adopted as verification evidence.

| Review item | Disposition |
|---|---|
| 1. Old report and local path | Mark the existing report historical and redact its local checkout path in place; preserve its dated observations and Git history |
| 2. Fixed v2 release body | Keep automatic release notes and remove the fixed body input; retain the historical v2 document and tag-only trigger |
| 3. Python support coverage | Run the existing declared checks/dependencies on Python 3.10, 3.11, 3.12 and 3.13 |
| 4. Merged branches | Preserve under the user's existing retention rule; branch cleanup is not required for correctness |
| 5. Contract checker | Fix reproduced false acceptance, with regressions; retain existing CLI argument conventions rather than changing them solely for style |
| 6. Retained fixtures | Explain location, size inspection, evidence lifetime and cleanup-denial diagnosis; retain the deletion guard |
| 7. Historical ignores | Explain retained local-trial exclusions; do not expose possible older-checkout artifacts by removing rules |

| Unit | Acceptance | Status |
|---|---|---|
| R1 | Bound and correct historical report, release configuration, CI coverage and retention guidance | Complete |
| R2 | Reproduce and reject false contract acceptance; retain valid functions/methods and add meaningful tests | Complete |
| R3 | Verify local checks and remote matrix, review final scope/risk, integrate and verify main | Complete |

Baseline experiments reproduced exit 0 with a structural-success claim for a
nested function, a bare class method, an explicit zero-parameter mismatch, an
unsupported empty contract, and a source tree containing an unparseable file.
These additional checker findings are directly related to the reported false-pass
path. No new dependency or service is required. Release behavior is checked
statically against the action's documented inputs; no release/tag is authorized.

Local acceptance: 119 tests pass (11 added regression cases failed before the
fix and now pass), with ruff, strict mypy, repository checks and bundle drift
checks passing. Eighteen CLI replays from an unrelated working directory cover
the five reproduced failures and a valid control in all three distributed/source
script locations. Parsed YAML checks confirm the four Python versions and
unchanged tag-only release trigger/permissions; Python 3.10 grammar is checked
locally; the four-version CI matrix subsequently passed on both branch and main.

[external-review-followup.json](evidence/lightweight-workflow/external-review-followup.json)
retains baseline failures, actual post-fix outputs, commands, content identities
and limitations. The new status-2 unsupported-contract outcome and failure on
source diagnostics are intentional changes to prevent false success; existing
CLI argument conventions stay intact. Import/re-export handling, advanced
argument forms, cross-module name disambiguation and runtime availability remain
outside this structural pre-check and require other evidence.

Lead completeness/risk review: preserved history, explicit redaction scope,
no broadened release trigger/permissions, no new dependencies, meaningful negative
and positive regressions, unchanged valid-consumer behavior, faithful generated
copies and matched bilingual documentation were checked. No known unresolved
material finding remains in the bounded repair scope. Current-tree redaction
does not remove the old path from published Git history. Merged branches, retained
fixtures and legacy local-trial ignores remain by design. Successful exact-head
matrix CI, unchanged remote base/protection/ancestry and a clean worktree were
verified before non-forced integration; main CI then passed for the same commit.

Integrated repair commit: `ecaa5b63f22ef82119342c560a5b1724fa38ad6c`.
[Branch CI 36527298351](https://github.com/zhenkun26/auto-coding/actions/runs/36527298351)
and [main CI 36527476474](https://github.com/zhenkun26/auto-coding/actions/runs/36527476474)
passed on Python 3.10, 3.11, 3.12 and 3.13. Branch logs record 119 passed tests
on each version, alongside lint/types/repository/bundle checks. The evidence
record contains exact commit/job identities and test-summary output.
The final archive commit only updates this record and its integration evidence;
its own published identity and CI remain available in Git/GitHub Actions.
All bounded repair outcomes are complete. This is not a v3 release or a claim
that structural checks establish arbitrary application behavior.

### Subsequent removal of the historical report

The user explicitly requested deletion of the old root review report after the
follow-up was integrated. This narrow authorization supersedes item 1's earlier
in-place retention: remove `auto-coding-项目评审报告.md` from the current tree.
Published Git history and the prior commit's evidence remain intact; this is not
a history scrub or authorization to delete other files, fixtures or branches.

Local acceptance passed: no pre-existing tracked-text references to the filename,
repository and distribution checks, and diff hygiene. Scope/risk review found no
known unresolved material issue in this two-file change. The historical evidence
still describes the content checked
at its recorded commit. No runtime or skill behavior changes, so new behavioral
tests are unnecessary. Delivery uses the existing reviewed-branch and main CI
process; exact commit identities and integration results are recorded in Git
and GitHub Actions.

## Retaining evidence across reviews

Local verification completed on `codex/preserve-review-evidence` from
`2b7043c`. A later list replacement could discard conflicting observations.
Two replacements in one update kept only the last list. A duplicate JSON key
could silently hide evidence even during an unrelated edit.

The optional single-writer helper now appends literal references in one update.
It rejects repeated `--set` fields, duplicate JSON keys and invalid Unicode before
writing. The reviewer records the original result, judgment and stage
recommendation together. The task keeps its own status and a reference
to the review.

The original 34 state tests passed. With the first 50 state tests, the old helper
had 17 failures, including unsupported arguments and silent overwrites.
An independent check exposed a repeated field masking an invalid status
and a damaged record leaving a partial temporary file. Both have regression
tests. All 50 state tests and 135 tests overall passed on Python 3.13.15
at `8d7e84e`.
Ruff, strict mypy, repository checks and bundle checks passed. Each CLI
copy preserved two earlier references, six distinct synthetic review
receipts and one repeated reference. All three copies rejected 15 invalid
operations each without changing the record or leaving a temporary file.
These local checks cover single-writer use. They do not verify the truth
of referenced claims or concurrent updates.

### Pull request review

The review of `8d7e84e` reproduced two more invalid input paths. Refreshing
`last_update` could hide an invalid timestamp value and allow a simultaneous
append. An invalid completion summary could reach the writer through
`complete` or `clear` and leave a partial recovery file. All three regression
cases failed before the fix. The helper now validates before replacing the
timestamp or passing the summary to the writer.

The revised helper passed 53 state tests and 138 tests overall. The three
distributed entry points also passed an independent check using invalid
argument bytes. Rejections preserved the original records and left no
partial files.
