# AGENTS.md

Instructions for AI coding agents working in this repository.

## Contribution guidelines

Read and follow [`docs/CONTRIBUTING.md`](docs/CONTRIBUTING.md) before making changes. It is the source of truth for coding conventions, parameters, configuration, testing, style and publishing. This file only adds repository-specific context and the checks to run before a change is done. Where the two disagree, `docs/CONTRIBUTING.md` wins, except for the known differences listed below.

`docs/CONTRIBUTING.md` is generated from [genomic-medicine-sweden/nf-dev-guidelines](https://github.com/genomic-medicine-sweden/nf-dev-guidelines). Do not edit it directly.

## What this pipeline does

**nallo** is a Nextflow DSL2 long-read variant calling pipeline for PacBio HiFi and Oxford Nanopore data, focused on rare disease genomics. It performs alignment, SNV/SV/CNV calling, phasing, methylation analysis, repeat expansion calling, genome assembly, and variant annotation/ranking, configured via presets (`revio`, `pacbio`, `ONT_R10`, `ONT_R10_AS`).

## Architecture

```
main.nf                          # Unnamed workflow (only place params is read, publish: block), GENOMICMEDICINESWEDEN_NALLO, output {} block
workflows/nallo.nf               # NALLO: imports subworkflows, branches on skip flags, emits all results
subworkflows/local/              # Pipeline logic
modules/local/                   # Custom modules (last resort, see CONTRIBUTING)
modules/nf-core/                 # nf-core community modules
conf/modules/                    # Per-subworkflow ext.args / ext.prefix configs
conf/base.config                 # Resource labels
subworkflows/local/utils_nfcore_nallo_pipeline/  # Parameter validation, samplesheet parsing, reference channel helpers
assets/                          # Schemas and test samplesheets
tests/                           # Pipeline-level nf-test tests (config: tests/nextflow.config)
```

### Main stages

Not exhaustive; see the includes in `workflows/nallo.nf` for the full list.

1. `PREPARE_REFERENCES`, `SCATTER_GENOME`: index the reference, VEP cache, scatter regions
2. `ALIGN`, `QC_ALIGNED_READS`, `BAM_INFER_SEX`: alignment, coverage, sex estimation, relatedness
3. `CALL_SNVS`: deepvariant or sentieon, scattered over genome shards and merged; `CALL_MITOCHONDRIAL_VARIANTS`
4. `CALL_SVS`, `MERGE_SVS`: sniffles, sniffles1, hificnv, sawfish, severus or debreak
5. `CALL_REPEAT_EXPANSIONS_TRGT` / `_STRDUST`, `ANNOTATE_REPEAT_EXPANSIONS`
6. `PHASING`: longphase, whatshap or hiphase
7. `CALL_METHYLATION_MODKIT` / `_METHBAT`, `ANNOTATE_METHYLATION`
8. `CALL_PARALOGS`, `ANNOTATE_PARALOGS`; `GENOME_ASSEMBLY`, `ALIGN_ASSEMBLIES`
9. `ANNOTATE_SNVS`, `ANNOTATE_SVS`, `ANNOTATE_CSQ_PLI`: echtvar, CADD, SVDB, VEP
10. `RANK_VARIANTS`, `VCF_FILTER_BCFTOOLS_ENSEMBLVEP`: genmod ranking with pedigree, clinical/research filtering
11. `PREPARE_GENS_INPUTS`, `CHROMOGRAPH`, `MULTIQC`

### Preset system

`--preset` sets defaults for tools and models throughout the pipeline. Presets are expanded into pipeline params in `nextflow.config`; individual parameters can override preset defaults.

### Samplesheet format

Defined in `assets/schema_input.json`. Columns: `project,sample,file,family_id,paternal_id,maternal_id,sex,phenotype`, plus `aligned_bam`, `snv_vcf` and `sv_vcf` for later entry points. Family relationships (paternal/maternal IDs) enable pedigree-aware ranking.

### Nextflow version

The minimum version is set in `manifest.nextflowVersion` in `nextflow.config`. CI runs the tests on that version and on `latest-stable`.

## Known differences from `docs/CONTRIBUTING.md`

- Process configs live in `conf/modules/<subworkflow>.config`, not `conf/subworkflows/`.
- The migration from `publishDir` to workflow outputs is finished. Never add `publishDir`; publish everything through workflow outputs.

## Adding inputs and parameters

- `params` is only read in the unnamed `workflow` in `main.nf`. Values are passed down positionally to `GENOMICMEDICINESWEDEN_NALLO` and then `NALLO` as `ch_*` (channels) and `val_*` (values) `take:` entries, so a new input must be added to both `take:` lists and both calls, at the same position.
- Reference files are turned into channels in `main.nf` with `createReferenceChannelFromPath` / `createReferenceChannelFromSamplesheet` from `subworkflows/local/utils_nfcore_nallo_pipeline`.
- Parameter validation lives in `subworkflows/local/utils_nfcore_nallo_pipeline/main.nf`: add required files to `fileDependencies` and skip dependencies to `workflowDependencies`, and put other checks in `validate*` functions.
- Samplesheet-type parameters need a schema in `assets/` referenced from `nextflow_schema.json`.

## Publishing

Results travel: subworkflow `emit:` → `NALLO` `emit:` (`workflows/nallo.nf`) → `GENOMICMEDICINESWEDEN_NALLO` `emit:` (`main.nf`) → `publish:` block in the unnamed workflow → `output {}` block (`main.nf`). A new output needs every step, plus an entry in `docs/output.md`.

### Emit channel conventions

- Each `emit:` entry carries exactly one file type. Never `.mix()` different file types into one channel at the `emit:` level; the consumer (`main.nf`) mixes channels before publishing.
- When a publish entry combines several channels, create a named intermediate channel (e.g. `ch_visualization_tracks_hificnv`) by mixing the emits before the `publish:` block.
- If a subworkflow emits a multi-file tuple (e.g. `[meta, bed.gz, tbi]`) and is not otherwise being changed, split it into single-file emits in `workflows/nallo.nf` with `.map {}`. When the split channels publish to the same directory, mix them back in `main.nf` and use 2-element destructuring in the `output {}` block.

```nextflow
// workflows/nallo.nf emit:
hificnv_copynum_bedgraph = val_skip_sv_calling ? channel.empty() : CALL_SVS.out.hificnv_copynum // channel: [ val(meta), path(bedgraph) ]
hificnv_depth_bw         = val_skip_sv_calling ? channel.empty() : CALL_SVS.out.hificnv_depth   // channel: [ val(meta), path(bw) ]
gens_baf_bed             = val_skip_prepare_gens_input ? channel.empty() : PREPARE_GENS_INPUTS.out.baf_bed_tbi.map { meta, bed, _tbi -> [meta, bed] } // channel: [ val(meta), path(baf.bed.gz) ]
gens_baf_tbi             = val_skip_prepare_gens_input ? channel.empty() : PREPARE_GENS_INPUTS.out.baf_bed_tbi.map { meta, _bed, tbi -> [meta, tbi] } // channel: [ val(meta), path(baf.bed.gz.tbi) ]

// main.nf (unnamed workflow), before publish:
ch_visualization_tracks_hificnv = GENOMICMEDICINESWEDEN_NALLO.out.hificnv_depth_bw
    .mix(GENOMICMEDICINESWEDEN_NALLO.out.hificnv_copynum_bedgraph)

// main.nf output {}:
gens {
    path { meta, _file -> "gens/${meta.id}/" }
}
```

## Commands

```bash
# Tests: subworkflow tests are tagged with the workflow name (e.g. ANNOTATE_SNVS), pipeline tests with PIPELINE
nf-test test --profile debug,test,docker --tag ANNOTATE_SNVS
nf-test test <path/to/main.nf.test> --profile debug,test,docker
nf-test list --tags

# Test data comes from params.pipelines_testdata_base_path (a pinned genomic-medicine-sweden/test-datasets commit);
# small local test samplesheets live in assets/ and are referenced from tests/nextflow.config.

# Run the pipeline
nextflow run . -profile docker --input samplesheet.csv --preset revio --fasta reference.fa --outdir results
```

## Before a change is done

Run these and fix what they report. Do not report a change as done while any of them fail because of it.

1. Format changed Nextflow files: `nextflow lint -harshil-alignment -format <changed .nf files>`. It can remove inline comments; check `git diff` and restore any.
2. Run the pre-commit hooks: `prek run --all-files` (or `pre-commit run --all-files`). This also regenerates `docs/parameters.md` from `nextflow_schema.json`; never edit that file by hand. Run it twice if the first run modifies files.
3. If parameters or schemas changed: `nf-core pipelines schema lint`.
4. `nf-core pipelines lint --dir .`: no new failures compared with `dev`.
5. Run the nf-test tests for every touched subworkflow (real and `-stub`) and the affected pipeline tests in `tests/`. Update snapshots only when an output change is intended, and say so.
6. Update `CHANGELOG.md` under the current dev version (`Added`/`Changed`/`Fixed`/`Removed`), and add added, renamed or removed parameters to its `### Parameters` table.
7. Update `docs/usage.md` (and `docs/output.md` for new outputs) when behaviour or inputs change.
