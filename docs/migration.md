# Consolidation migration

## Approved initial step

User selected Direct and approved creation of `/Users/sebastianstrandberg/work/git/agent-tools`, copying both current working trees into platform subfolders, keeping originals and live installations unchanged, and verifying the copies. Local Git initialization was approved; commit, remote, push, installer execution, installation and cutover were not.

## Preserved inputs

- `claude-tools`: revision `137884490da84a7c106c0aec636835d4e0a96cd8`; clean source working tree when copied.
- `pi-toolkit`: revision and dirty working-tree status are recorded in the manifest. All non-excluded working files, including unfinished and untracked work, were copied.

The new repository does not carry either original Git history. Both originals retain that history. Nested Git metadata was excluded, including metadata in Claude's existing external reference clone; its working files were retained.

## Copy validation

Passed for both platform copies:

- Independent source/destination file inventory comparison.
- SHA-256 content comparison.
- Symlink target and file permission comparison.
- Source Git status unchanged before/after copying.

Claude: 122 verified entries, 545,621 bytes.
Pi: 21,401 verified entries, 236,826,089 bytes.

See `migration-copy-manifest.json` for per-file evidence and source state.

### Exclusions

Excluded directory names at any depth: `.git`, `node_modules`, `node-compile-cache`, `__pycache__`.
Excluded filename: `.DS_Store`.
Actual excluded paths are recorded per source in the manifest.

Personal Claude settings and advisory state were copied for preservation, but ignored by the new root Git configuration. They have not been inspected for secrets or approved for publication. Other copied fixtures, logs, external files and artifacts have not received a publication/privacy audit.

## Current limitations

This was a preservation step, not functional migration acceptance. No installers, test suites, agents, hooks, extensions, or external repository scripts were executed. Source-relative paths, absolute old-repository paths, platform assumptions and skill discovery remain to be validated.

The large Pi copy includes existing historical evidence and experimental workspaces. They were retained because the approved scope was preservation, not cleanup. Future archival or removal needs a separate decision.

## Next decisions, not approved implementation

1. Compare overlapping skills and identify genuinely shared content.
2. Agree on placement and ownership of supporting references and portable utilities.
3. Promote shared content without breaking platform paths or discovery.
4. Adapt installer/resource resolution for the new layout.
5. Validate in isolated destinations, then perform approved live trials.
6. Approve cutover only after validation; retain originals until then.

Repository consolidation does not authorize workflow-policy changes.

## Approved shared batch and publication

The user approved promotion of 11 skills, README creation/update, and commit/push to `https://github.com/Sebstrdigital/agent-tools.git`.

Shared skills under `skills/productivity/`: brand-voice, component, page, prd, product-context, refine, ui, ux-audit, ux-copy, grill-me, zoom-out. The first nine preserve the Claude source behavior with neutral invocation/argument wording; the last two match their Pi sources byte-for-byte. Platform variants remain intact. No installers or live configurations were changed.

The publication includes active platform source, tests, vendors with their notices, shared skills and migration documentation. Personal settings/state, historical trial workspaces and logs, external reference clones, the detailed local preservation manifest, and the copied machine-specific Pi CLAUDE.md are excluded from Git. The source handover note is likewise local-only. All preserved copies remain on disk; exclusion is not deletion.

The manifest is intentionally local, so its relative link may not resolve in a fresh remote clone. It is copy evidence, not a required runtime input. Some copied documentation still references historical local evidence; migration must distinguish these from installation/runtime dependencies.

Validation passed for all 11 shared skill names/frontmatter, the exact permitted content transformations, and supporting Markdown links. All preserved platform-file hashes still match the original copy manifest, and the original repositories' Git status is unchanged.

The initial publication set contains 182 files, approximately 1.35 MB. A targeted scan of staged text for private keys, common token formats, credential URLs, and quoted credential assignments found zero matches. This is not an exhaustive privacy/security audit; no dedicated secret scanner was available. Publication exclusions were checked explicitly.

Git's whitespace check reports two intentional Markdown hard-break lines in the preserved `platforms/pi/skills/duadigital-pdf-maker/FORMAT.md` (lines 10–11); those source bytes were deliberately retained. No harness discovery, behavior trials, installer execution, or live cutover is claimed.

## Current-source refresh

The user approved refreshing the Pi preservation copy from its current working tree, including uncommitted source and workflow changes, while excluding personal data, logs and experimental evidence from publication. The original Pi source was at `5bc3bb043b339827f1b275c1150dc423f75a74f5` with uncommitted changes; the Claude source remained clean at `137884490da84a7c106c0aec636835d4e0a96cd8` and its tracked files matched the copy.

The refresh updated 45 and added 148 publishable Pi files, including supporting tests and vendor licenses. Previous tracked variants remain available at agent-tools commit `c7ddcc2`; the original repositories and live installations remain unchanged. The initial local manifest records the earlier snapshot, not the refreshed Pi tree. Historical and experimental evidence, logs, screenshots, drafts, retrospectives, trial documents and personal handover material were not published. Some imported documents may still reference excluded local evidence.

The 193 refreshed files matched their corresponding source bytes. A targeted credential and personal-path pattern scan produced no confirmed findings; it is not a comprehensive privacy audit. The isolated cleanup-inventory unit tests passed (7 tests). No copied installer, live integration or cutover was run or validated.

## Local source consolidation and OMP work profile

On Linux, the user approved preserving reusable capabilities from the local agent repositories, backing up personal settings in `dotfiles`, and trying a proportional OMP work profile. Original repositories, historical variants and live session data remain in place; no installers or hooks were run.

- `agentic-tools` at `137884490da84a7c106c0aec636835d4e0a96cd8`: compared with the existing Claude preservation copy; matching files were not duplicated.
- `ai-engineering` at `53b41df7c80e6c97b88e7fbda71804c1bacdfc86`: six reusable files preserved under `sources/ai-engineering/`.
- `claude-dot-files` at `4af04ca4dd179fe702145af20b77a9ec16ebca04`: 39 distinct capability and supporting files under `sources/claude-dot-files/`; identical files were not duplicated. Personal workflows and machine-specific settings were excluded.
- `pi-toolkit` at `5bc3bb043b339827f1b275c1150dc423f75a74f5`: 43 differing source files and relevant vendor notices under `sources/pi-toolkit/`; the later `platforms/pi/` preservation copy was not overwritten. Historical handoffs, retrospectives and evidence were excluded.

The 88 source-variant files were compared byte-for-byte with their source paths. These partial trees are not independently installable and may reference dependencies in the existing platform copies. No repository license was found for the `ai-engineering` or `claude-dot-files` inputs; inclusion is not permission to redistribute them. Filename and common credential-pattern checks are not a comprehensive privacy audit.

`platforms/omp/` contains the nine locally available OMP agent definitions and a work-profile rule revised for proportional delegation. The live `omp-work` profile links to that rule; the original saved rule remains under `~/.omp/disabled-rules/`. Personal settings, a rule snapshot, launcher and restoration notes were added to the separate `dotfiles` repository. Credentials, databases, history and caches were not copied. Both launch paths were exercised; no installer, cross-platform restoration or specialist execution was validated.

## Mobile UI skill source

Added the shared `mobile-ui` skill and its React Native/Expo reference, with conditional stack routing and platform guidance. The OMP frontend specialist points to it when available. On macOS, the user approved linking this skill into the `omp-work` profile; the frontend agent was already linked to this repository. OMP's skill catalog discovered it from the SimplyBRF wrapper. This is a local profile link, not a portable installer, package registry publication, or a general cutover.

## Claude source refresh from live macOS install

Refreshed nine `sources/claude-dot-files/` files (takt commands and `lib/takt/` prompts and runner) from the live `~/.claude` install, which had moved ahead of the preserved `4af04ca` copy. Added `lib/takt/devops-checks.sh` and the two jCodeMunch index-stamp hooks (`hooks/jcodemunch-stale.sh`, `hooks/jcodemunch-stamp.sh`). Shared agents, `codex-review.sh` and review docs under `platforms/claude-code/` already matched live. Personal workflows (`dua-pulse`, `swedish-post`) and settings stay in `dotfiles`. Copy only: no installer, hook activation or cutover.
