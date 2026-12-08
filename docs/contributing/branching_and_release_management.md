### Branching and release management

We follow the nf-core branching model, with `dev` for development and `master` for the latest release. We add optional, temporary release branches to it so that `dev` never has to be frozen before a release.

#### Branches

| Branch              | Purpose                                                                       |
| ------------------- | ----------------------------------------------------------------------------- |
| `master`            | Latest stable release. Only updated through releases and patches.             |
| `dev`               | Development and integration branch. Target for all regular PRs. Always open.  |
| `release/<version>` | Optional, temporary branch for stabilizing a release (e.g. `release/0.14.0`). |
| `patch`             | Fixes to the latest release, see [Patch](#patch).                             |
| Feature branches    | Short-lived branches for individual changes, created from `dev`.              |

Keep feature branches short-lived. Merge changes into `dev` when they are ready; don't hold them back for a particular release.

#### Releases

Development is continuous and involves several teams and external contributors, so releases are not tied to fixed schedules or predefined scopes. For each release, the `genomic-medicine-sweden/nallo-devs` team agrees on a release responsible. That person decides when a release is warranted and what it should contain. GitHub Milestones may be used to communicate planned scope, but contributors don't need to assign their changes to milestones.

Small releases can be made directly from `dev` following the [nf-core release procedure](https://nf-co.re/docs/checklists/pipeline_release). For releases that need a stabilization period or more extensive testing, use a release branch.

After any release or patch, merge `master` back into `dev` so that no fixes are lost. Prefer merges over cherry-picking to keep a clear relationship between branches.

:warning: Never squash merge into `master`. Always use a merge commit for release and patch PRs. A squash merge creates a new commit with no link to the history of `dev`, so merging `master` back into `dev` causes conflicts and the branches drift apart.

##### Release branches

1. Create `release/<version>` from the agreed commit on `dev`.
2. On the release branch, bump the version (`nf-core pipelines bump-version <version>`) and set the release date in `CHANGELOG.md`.
3. On `dev`, bump to the next development version (e.g. `0.15.0dev`) and add a new section to the top of `CHANGELOG.md`. Changelog entries for PRs merged to `dev` from then on go in this new section.
4. Test and validate on the release branch. Only bug fixes and release-specific adjustments go into the release branch, with changelog entries in the release's section. Features and other improvements target `dev`.
5. Once approved, open a PR from `release/<version>` to `master`, merge it and create the GitHub release with its tag targeting `master` (see [Creating the GitHub release](#creating-the-github-release)).
6. Merge `master` back into `dev`, keeping the development version from `dev` on conflicts, and delete the release branch.

Fixes from the release branch can also be merged into `dev` before the release if they are needed there earlier. Release branches should stay short-lived and must not turn into parallel development branches.

##### Creating the GitHub release

Whether releasing directly from `dev` or through a release branch, create the GitHub release after the release PR has been merged into `master`. The tag must always target `master`.

:warning: The repository's default branch is `dev`, so GitHub preselects `dev` as the target for a new tag in the release form. Change the target to `master` before publishing, otherwise the tag points to the wrong commit. When using the GitHub CLI, pass the target explicitly, e.g.:

```bash
gh release create <version> --target master
```
