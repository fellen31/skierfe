<!-- THIS FILE IS AUTO-GENERATED. DO NOT EDIT DIRECTLY. -->
<!-- To update pipeline-specific content: edit repo-config.yaml or your custom section files. -->
<!-- To update shared guidelines: trigger or wait for the daily sync workflow. -->

# `genomic-medicine-sweden/nallo`: Contributing Guidelines

## Table of contents

<!-- START doctoc generated TOC please keep comment here to allow auto update -->
<!-- DON'T EDIT THIS SECTION, INSTEAD RE-RUN doctoc TO UPDATE -->

- [Introduction](#introduction)
- [General](#general)
  - [Contribution workflow](#contribution-workflow)
    - [Pull Requests](#pull-requests)
      - [Review](#review)
  - [Software versioning, changelog and updates](#software-versioning-changelog-and-updates)
    - [Semantic versioning and changelog](#semantic-versioning-and-changelog)
      - [Patch](#patch)
    - [Nextflow version bumping](#nextflow-version-bumping)
    - [Update nf-core template](#update-nf-core-template)
  - [Developer setup](#developer-setup)
    - [Installation and dependencies for development](#installation-and-dependencies-for-development)
    - [GitHub Codespaces](#github-codespaces)
  - [Running tests](#running-tests)
    - [Lint tests](#lint-tests)
    - [Pipeline tests](#pipeline-tests)
  - [Branching and release management](#branching-and-release-management)
    - [Branches](#branches)
    - [Releases](#releases)
      - [Release branches](#release-branches)
      - [Creating the GitHub release](#creating-the-github-release)
  - [Adding new tools](#adding-new-tools)
    - [1. Update citations](#1-update-citations)
    - [2. Update `README.md`](#2-update-readmemd)
- [Coding conventions](#coding-conventions)
  - [Architecture & structure](#architecture--structure)
  - [Adding a new step](#adding-a-new-step)
  - [Channels](#channels)
  - [Parameters](#parameters)
  - [Configuration](#configuration)
  - [Writing tests](#writing-tests)
  - [Style](#style)
  - [Publishing](#publishing)
- [Updating contribution guidelines](#updating-contribution-guidelines)

<!-- END doctoc -->

## Introduction

Hi there!
Many thanks for taking an interest in improving genomic-medicine-sweden/nallo.

We try to manage the required tasks for genomic-medicine-sweden/nallo using GitHub issues, you probably came to this page when creating one.
Please use the pre-filled template to save time.

However, don't be put off by this template - other more general issues and suggestions are welcome!
Contributions to the code are even more welcome ;)

## General

### Contribution workflow

If you'd like to write some code for genomic-medicine-sweden/nallo, the standard workflow is as follows:

1. Check that there isn't already an issue about your idea in the [genomic-medicine-sweden/nallo issues](https://github.com/genomic-medicine-sweden/nallo/issues) to avoid duplicating work. If there isn't one already, please create one so that others know you're working on this
2. [Fork](https://help.github.com/en/github/getting-started-with-github/fork-a-repo) the [genomic-medicine-sweden/nallo repository](https://github.com/genomic-medicine-sweden/nallo) to your GitHub account
3. Make the necessary changes / additions within your forked repository following [Pipeline conventions](#pipeline-contribution-conventions)
4. Use `nf-core pipelines schema build` and add any new parameters to the pipeline JSON schema (requires [nf-core tools](https://github.com/nf-core/tools) >= 1.10).
5. Submit a Pull Request against the `dev` branch and wait for the code to be reviewed and merged

If you're not used to this workflow with git, you can start with some [docs from GitHub](https://help.github.com/en/github/collaborating-with-issues-and-pull-requests) or even their [excellent `git` resources](https://try.github.io/).

#### Pull Requests

When opening a pull request to suggest changes to the code, please make sure to follow the [Pipeline contribution conventions](#pipeline-contribution-conventions) for the code and to fill in the necessary information in the pull request template as well as address all points in the `PR checklist`.

##### Review

When reviewing a PR, make sure to check that:

- The code follows the [Pipeline contribution conventions](#pipeline-contribution-conventions).
- The information in the PR (and related issue) is clear and sufficient to understand the change and the motivation for it - title, description and entry in `CHANGELOG.md`, if applicable.
- All the items in the `PR checklist` have been addressed, the changes are well documented and the tests are passing.

Be positive and constructive in your review, and whenever possible offer suggestions for improvement rather than just pointing out issues.

### Software versioning, changelog and updates

#### Semantic versioning and changelog

Release versioning is maintained according to [Semantic Versioning](https://semver.org/spec/v2.0.0.html) and a changelog is maintained according to the [Keep a Changelog](https://keepachangelog.com/en/1.0.0/) format. Although, for a Nextflow pipeline it can be hard to decide what is a breaking/non-breaking API change.

Bugs fixed between releases belong in the `Fixed` section of the changelog, whereas bug fixes that appeared and were solved in dev should go in the `Changed` section.

##### Patch

:warning: Only in the unlikely and regretful event of a release happening with a bug.

- Make a new branch `patch` based on `upstream/main` or `upstream/master`.
- Fix the bug, and bump version (X.Y.Z+1).
- Open a pull-request from `patch` to `main`/`master` with the changes.

#### Nextflow version bumping

If you are using a new feature from core Nextflow, you may bump the minimum required version of nextflow in the pipeline with: `nf-core pipelines bump-version --nextflow . [min-nf-version]`

#### Update nf-core template

Since this is not an nf-core pipeline, the nf-core template is not automatically updated in the `TEMPLATE` branch. Follow these steps to update the template:

1. Update the `TEMPLATE` branch by running `nf-core pipelines sync`. Fix any merge conflicts.
2. Open a PR to merge the `TEMPLATE` branch into `dev` to update the template files in the main codebase.

### Developer setup

#### Installation and dependencies for development

In order to run the pipeline, develop and test your changes locally, we recommend that you set up:

- A conda environment with `nextflow`, `nf-core` tools and `nf-test`. For this, follow the instructions from the [nf-core documentation](https://nf-co.re/docs/nf-core-tools/cli/installation#install-with-conda) and install `nf-test` from bioconda or by following the [nf-test installation instructions](https://www.nf-test.com/installation/). Additional information about [installation of nf-core dependencies](https://nf-co.re/docs/usage/getting_started/installation/) is also available, if needed.
- Install Docker (https://www.docker.com/products/docker-desktop/) and make sure the daemon is running when you want to run the tests locally.

Make sure to [test your setup](https://nf-co.re/docs/usage/introduction#how-to-run-a-pipeline) with `-profile test` before running the workflow on actual data.

Additionally, pre-commit hooks are set up to automatically check the code and generate parameters documentation when committing. To install the pre-commit hooks, run `pre-commit install` in the root of the repository. Besides the default nf-core hooks, this repository includes the [nf-core pipelines schema docs](https://github.com/genomic-medicine-sweden/nf-core-schema-docs) hook. It automatically updates parameter documentation whenever your commit includes changes to `nextflow_schema.json`.

#### GitHub Codespaces

This repo includes a devcontainer configuration which will create a GitHub Codespaces for Nextflow development! This is an online developer environment that runs in your browser, complete with VSCode and a terminal.

To get started:

- Open the repo in [Codespaces](https://github.com/genomic-medicine-sweden/nallo/codespaces)
- Tools installed
  - nf-core
  - Nextflow

Devcontainer specs:

- [DevContainer config](.devcontainer/devcontainer.json)

### Running tests

You have the option to test your changes locally by running the pipeline. For receiving warnings about process selectors and other `debug` information, it is recommended to use the debug profile. Execute all the tests with the following command:

```bash
nf-test test --profile debug,test,docker --verbose
```

You can also run `nf-test test <path>` for a single given test,
`nf-test test --tag PIPELINE` to run all pipeline tests, or
`nf-test test --tag call_snvs,annotate_snvs` to run multiple subworkflow tests.

When you create a pull request with changes, [GitHub Actions](https://github.com/features/actions) will run automatic tests.
Typically, pull-requests are only fully reviewed when these tests are passing, though of course we can help out before then.

There are typically two types of tests that run:

#### Lint tests

`nf-core` has a [set of guidelines](https://nf-co.re/developers/guidelines) which all pipelines must adhere to.
To enforce these and ensure that all pipelines stay in sync, nf-core has developed a helper tool which runs checks on the pipeline code. This is in the [nf-core/tools repository](https://github.com/nf-core/tools) and once installed can be run locally with the `nf-core pipelines lint <pipeline-directory>` command.

If any failures or warnings are encountered, please follow the listed URL for more documentation.

#### Pipeline tests

This pipeline is set up with a minimal set of test-data.
`GitHub Actions` then runs the pipeline on this data to ensure that it exits successfully.
If there are any test failures then the automated check has status set to fail.
These tests are run both with the latest available version of `Nextflow` and also the minimum required version that is stated in the pipeline code.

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

### Adding new tools

#### 1. Update citations

When adding a new tool to the pipeline, update `assets/software_references.yml` with the citation and bibliography.

#### 2. Update `README.md`

Add the tool to the relevant numbered section in the **Pipeline summary**. If the tool belongs to a new category not yet represented, add a new numbered section in the appropriate position.

## Coding conventions

To make the `genomic-medicine-sweden/nallo` code and processing logic more understandable for new contributors and to ensure quality, we semi-standardise the way the code and other contributions are written.

### Architecture & structure

- **Use subworkflows** — Don't add logic to `workflows/nallo.nf` that is specific to a subworkflow. Create new subworkflows as needed under `subworkflows/` and import them into `workflows/nallo.nf`.
- **Reuse over duplication** — Follow the DRY (Don't Repeat Yourself) principle.
- **nf-core modules take precedence** — Prioritise long-term stability and maintainability when choosing modules. In order of preference:

1. A module from [nf-core/modules](https://github.com/nf-core/modules).
2. A module from [genomic-medicine-sweden/nf-core-modules](https://github.com/genomic-medicine-sweden/nf-core-modules).
3. A local module in `modules/local/`, only as a last resort.

For simple data manipulation, an existing nf-core module (e.g. `gawk`) is usually preferable to a custom script in a local module. However, a long or hard-to-read command is also a maintenance burden, so weigh the complexity of the command against the cost of maintaining a local module. If more complex logic is needed, putting the script in its own versioned repository, publishing it as a package (e.g. on PyPI/Bioconda), and adding an nf-core module for it is preferable, rather than shipping it in `bin/` or `modules/local/`. This also simplifies IVDR compliance, where every tool in the pipeline is treated as a separate SOUP (Software of Unknown Provenance) with its own version, release history, and documentation.

- **Use and share subworkflows with the GMS community** — subworkflows from [genomic-medicine-sweden/nf-core-modules](https://github.com/genomic-medicine-sweden/nf-core-modules) are intended for use across pipelines within the Genomic Medicine Sweden group. Prefer using and contributing to these rather than writing pipeline-specific code in `subworkflows/local/`. If you think a subworkflow could be useful for other pipelines, consider adding it there instead of `subworkflows/local/`.

### Adding a new step

If you wish to contribute a new step, please use the following coding standards:

1. Define the corresponding input channel into your new process from the expected previous process channel.
2. Write the process block (see below).
3. Define the output channel if needed (see below).
4. Add any new parameters to `nextflow.config` with a default (see below).
5. Add any new parameters to `nextflow_schema.json` with help text (via the `nf-core pipelines schema build` tool).
6. Add sanity checks and validation for all relevant parameters.
7. Perform local tests to validate that the new code works as expected.
8. If applicable, add a new test in the `tests` directory.
9. Update MultiQC config `assets/multiqc_config.yml` so relevant suffixes, file name clean up and module plots are in the appropriate order. If applicable, add a [MultiQC](https://multiqc.info/) module.
10. Add a description of the output files and if relevant any appropriate images from the MultiQC report to `docs/output.md`.

### Channels

- **Conditional channels**: always initialize to `channel.empty()` before any `if` block that may or may not assign them. Never leave a channel potentially undefined.

### Parameters

- `params` must only be accessed in the main unnamed workflow (`workflow` in `main.nf`). Subworkflows and named workflows receive all values as explicit `val_*` arguments. Never reference `params` directly inside a subworkflow.
- Parameters should be initialised/defined with default values within the `params` scope in `nextflow.config`. Don't hardcode values that a user might reasonably want to change. Once added, run `nf-core pipelines schema build` to register them in `nextflow_schema.json`.

### Configuration

- Process-level options go in `conf/subworkflows/<subworkflow_name>.config`, not inline in the subworkflow `.nf` file.
- Use module configs strictly for defining `ext.args`, `ext.args2`, and `ext.prefix`. Do not place complex decision-making, conditions or workflow behaviour logic there.
- Conditional behavior (e.g. save as CRAM vs BAM) should be handled in the subworkflow — not via config-level flags.
- Process resource requirements (CPUs / memory / time) go in `conf/base.config` using `withLabel:` selectors so they can be shared across processes. Use `${task.cpus}` and `${task.memory}` in `script:` blocks to apply them dynamically.

### Writing tests

- Every subworkflow should have tests at `subworkflows/local/<name>/tests/main.nf.test`.
- Snapshot files (`*.nf.test.snap`) are committed alongside tests — update them when outputs change.
- Pipeline-level tests live in `tests/`.
- Every subworkflow should also have `-stub` tests.
- When modules in tests require different parameters, use `params { <module>_args = ... }` (see [nf-core docs](https://nf-co.re/docs/specifications/components/modules/testing#configuration-of-extargs-in-tests)) instead of having multiple configs.

### Style

- Both `take:` and `emit:` block entries require an inline type comment. Use `name // type: [mandatory|optional] description` for `take:` and `name = value // channel: [type description]` for `emit:`. Always include the comment — never leave an entry uncommented.

  ```groovy
  take:
  ch_vcf                // channel: [mandatory] [ val(meta), path(vcf) ]
  ch_reduced_penetrance // channel: [optional]  [ path(penetrance) ]
  val_aligner           // string:  [mandatory] aligner name (bwa/bwamem2/bwameme)
  process_with_sort     // Boolean

  emit:
  vcf     = ch_vcf      // channel: [ val(meta), path(vcf) ]
  publish = ch_publish  // channel: [ val(destination), val(value) ]
  ```

- Use `ch_* = <...>` to declare a new channel. Avoid using `.set { ch_* }`.
- Sort `include` statements alphabetically by the name inside the braces. Right-pad each name with spaces so all closing `}` align to the same column (the longest name in the block sets the width):

  ```groovy
  include { BCFTOOLS_VIEW as FILTER_VCF } from '../../../modules/nf-core/bcftools/view/main'
  include { TIDDIT_COV                  } from '../../../modules/nf-core/tiddit/cov/main'
  include { VCF2CYTOSURE                } from '../../../modules/nf-core/vcf2cytosure/main'
  ```

- Use nextflow code formatting (`nextflow lint -harshil-alignment -format file.nf`) after making changes, but beware that it currently removes some inline comments.
- Use comment-blocks for multi-line comments:

  ```groovy
  /*
   * This is
   * a multi-line comment.
   */
  ```

- Use `[...]` instead of `tuple(...)`.
- Avoid nested if-else statements, prefer single-level statements when possible.

### Publishing

We are currently migrating from using `publishDir` to workflow outputs.

- Workflows and subworkflows need to emit all result files that need to be published.
- Main workflow has logic to mix together files that will be published in the same output directory.
- Publish block should publish one channel per directory whenever possible in the main workflow (`main.nf`).
- Output block determines directories for each channel that comes from the publish block (`main.nf`).
- Keep file naming/prefixes in the configs as much as possible.
- Remove the corresponding `publishDir` entry from `conf/modules/` when adding a process to `ch_publish`.

## Updating contribution guidelines

This document is generated using [genomic-medicine-sweden/nf-dev-guidelines](https://github.com/genomic-medicine-sweden/nf-dev-guidelines).
Follow the instructions in the [README](https://github.com/genomic-medicine-sweden/nf-dev-guidelines#readme-ov-file) to update the contribution guidelines.
