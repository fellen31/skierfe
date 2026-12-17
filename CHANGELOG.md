# genomic-medicine-sweden/nallo: Changelog

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/)
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## 0.14.0dev - [XXXX-XX-XX]

### Added

- [#1361](https://github.com/genomic-medicine-sweden/nallo/pull/1361) - Added branching and release management guidelines to the contribution guidelines
- [#1329](https://github.com/genomic-medicine-sweden/nallo/pull/1329) - Added haplotype comparison (HP1 vs HP2) over `--methylation_regions` with nf-core `modkit/dmr` for modkit methylation calling, run as part of methylation annotation
- [#1362](https://github.com/genomic-medicine-sweden/nallo/pull/1362) - Added `--vep_buffer_size_snv` (used for both nuclear and mitochondrial SNVs) and `--vep_buffer_size_sv` to set the VEP `--buffer_size`
- [#1363](https://github.com/genomic-medicine-sweden/nallo/pull/1363) - Added `splitubam_compression_level` parameter.
- [#1374](https://github.com/genomic-medicine-sweden/nallo/pull/1374) - Added `--vep_cache_merged` (default `true`) to add `--merged` to VEP for a merged Ensembl/RefSeq VEP cache; set it to `false` for a non-merged cache
- [#1387](https://github.com/genomic-medicine-sweden/nallo/pull/1387) - Added `.github/scripts/module_versions.py` to report the version of every module in one run, by running each `topic: versions` command in its container, and to compare module versions between two git refs with `--compare`

### Changed

- [#1359](https://github.com/genomic-medicine-sweden/nallo/pull/1359) - Updated version to 0.14.0dev
- [#1333](https://github.com/genomic-medicine-sweden/nallo/pull/1333) - Updated bcftools/view and adapted local subworkflows to `bcftools/view` index output and migrated phasing GTF compression to `htslib/bgziptabix`, preserving TBI indexes and output names.
- [#1310](https://github.com/genomic-medicine-sweden/nallo/pull/1310) - Update bcftools modules, adapt to unified index outputs and remove the obsolete concat version-pin patch
- [#1341](https://github.com/genomic-medicine-sweden/nallo/pull/1341) - Updated commit hash for test dataset paths to include qs and qe tags in test BAM files
- [#1361](https://github.com/genomic-medicine-sweden/nallo/pull/1361) - Updated the branch protection workflow to allow PRs to `main` from `release/*` branches, and added `.github/workflows/branch.yml` to `files_unchanged` in `.nf-core.yml` to ignore it during linting
- [#1329](https://github.com/genomic-medicine-sweden/nallo/pull/1329) - Renamed `--methbat_regions` to `--methylation_regions`, used by both methbat and modkit
- [#1329](https://github.com/genomic-medicine-sweden/nallo/pull/1329) - Changed `--skip_methylation_annotation` to default to `false` whenever a methylation caller runs (previously only methbat); methylation annotation now requires phasing and `--methylation_regions`
- [#1362](https://github.com/genomic-medicine-sweden/nallo/pull/1362) - Removed `--buffer_size` from the defaults of `--extra_vep_options_snv`, `--extra_vep_options_snv_mito` and `--extra_vep_options_sv`; it is now set with `--vep_buffer_size_snv` and `--vep_buffer_size_sv`
- [#1369](https://github.com/genomic-medicine-sweden/nallo/pull/1084) - Updated nf-core modules for `csvtk` to v0.39.0
- [#1374](https://github.com/genomic-medicine-sweden/nallo/pull/1374) - Pipeline by default expects a merged VEP cache, aligning with https://github.com/genomic-medicine-sweden/nallorefs

### Removed

### Fixed

### Parameters

| Old parameter       | New parameter                   |
| ------------------- | ------------------------------- |
| `--methbat_regions` | `--methylation_regions`         |
|                     | `--vep_buffer_size_snv`         |
|                     | `--vep_buffer_size_sv`          |
|                     | `--splitubam_compression_level` |
|                     | `--vep_cache_merged`            |

### Module updates

| Tool          | Old version | New version |
| ------------- | ----------- | ----------- |
| modkit/dmr    |             | 0.6.4       |
| csvtk/concat  | 0.37.0      | 0.39.0      |
| csvtk/join    | 0.37.0      | 0.39.0      |
| csvtk/mutate2 | 0.37.0      | 0.39.0      |
| csvtk/sort    | 0.37.0      | 0.39.0      |

## 0.13.0 - [2026-11-24]

### Added

- [#1042](https://github.com/genomic-medicine-sweden/nallo/pull/1042) - Added `somalier_html` output to `bam_infer_sex`
- [#1047](https://github.com/genomic-medicine-sweden/nallo/pull/1047) - Added `assembly_summary` output to `genome_assembly` so that it can be used as a workflow output
- [#1052](https://github.com/genomic-medicine-sweden/nallo/pull/1052) - Added new credit to README.md and new contributor to nextflow.config
- [#1053](https://github.com/genomic-medicine-sweden/nallo/pull/1053) - Added `haplotagged_cram_crai` output to `phasing` subworkflow if `cram_output` is true
- [#1060](https://github.com/genomic-medicine-sweden/nallo/pull/1060) - Added pileup outputs to `call_methylation_methbat` to use them as workflow outputs
- [#1068](https://github.com/genomic-medicine-sweden/nallo/pull/1068) - Added HiFiCNV and Sawfish visualization track outputs to `call_svs`
- [#1073](https://github.com/genomic-medicine-sweden/nallo/pull/1073) - Added sample vcf outputs to `call_paralogs` workflow
- [#1084](https://github.com/genomic-medicine-sweden/nallo/pull/1084) - Added new auto-generated container config files (new with nf-core/tools update)
- [#1104](https://github.com/genomic-medicine-sweden/nallo/pull/1104) - Added `.github/nf-dev-guidelines.yaml` which the contribution guidelines are now auto-generated from via a GutHub action using the base template in https://github.com/genomic-medicine-sweden/nf-dev-guidelines and pipeline-specific sections stored in in `docs/contribution`
- [#1107](https://github.com/genomic-medicine-sweden/nallo/pull/1107) - Added support for using mapped BAM files as input
- [#1120](https://github.com/genomic-medicine-sweden/nallo/pull/1120) - Added baseName to avoid `.bed` in deepvariant output name
- [#1128](https://github.com/genomic-medicine-sweden/nallo/pull/1128) - Added nf-tests for `phasing` subworkflow
- [#1025](https://github.com/genomic-medicine-sweden/nallo/pull/1025) - Added Mitorsaw module and Mitorsaw to validatePacBioLicense
- [#1025](https://github.com/genomic-medicine-sweden/nallo/pull/1025) - Added `call_mitochondrial_variants` subworkflow
- [#1148](https://github.com/genomic-medicine-sweden/nallo/pull/1148) - Added tests for `annotate_consequence_pli`
- [#1155](https://github.com/genomic-medicine-sweden/nallo/pull/1155) - Added Nallo paper to the README
- [#1156](https://github.com/genomic-medicine-sweden/nallo/pull/1156) - Added new `PORTELLO_ASSEMBLY` subworkflow
- [#1156](https://github.com/genomic-medicine-sweden/nallo/pull/1156) - Added remapped bam from portello output to pipeline outputs
- [#1156](https://github.com/genomic-medicine-sweden/nallo/pull/1156) - Added force only one cpu for `portello` and read aligners to test config in `nextflow.config` to fix unstable snapshots
- [#1156](https://github.com/genomic-medicine-sweden/nallo/pull/1156) - Added sorting of bam files by name for the input of `SAMTOOLS_MERGE` in `nallo.nf` and in `ALIGN_ASSEMBLIES` to fix unstable snapshots
- [#1156](https://github.com/genomic-medicine-sweden/nallo/pull/1156) - Moved `SAMTOOLS_CALMD` out of the subworkflows to have only one step adding MD tag in `nallo.nf`
- [#1164](https://github.com/genomic-medicine-sweden/nallo/pull/1164) - Added `--skip_mitochondrial_calling` parameter to allow skipping mitochondrial variant calling
- [#1173](https://github.com/genomic-medicine-sweden/nallo/pull/1173) - Added formatting to pre-commit
- [#1178](https://github.com/genomic-medicine-sweden/nallo/pull/1178) - Added nextflow lint -format CI check
- [#1195](https://github.com/genomic-medicine-sweden/nallo/pull/1195) - Added unfiltered bam output to `ALIGN_ASSEMBLIES`
- [#1194](https://github.com/genomic-medicine-sweden/nallo/pull/1194) - Added new `concatenated_haplotypes` output to `GENOME_ASSEMBLY`
- [#1163](https://github.com/genomic-medicine-sweden/nallo/pull/1163) - Added `--methylation_callers` parameter to control which methylation callers are active, following the same pattern as `--sv_callers`
- [#1198](https://github.com/genomic-medicine-sweden/nallo/pull/1198) - Added parameter `--phased` for GENMOD models if phasing is not skipped
- [#1204](https://github.com/genomic-medicine-sweden/nallo/pull/1204), [#1211](https://github.com/genomic-medicine-sweden/nallo/pull/1211) - Added nf-tests for `annotate_methylation` subworkflow
- [#1208](https://github.com/genomic-medicine-sweden/nallo/pull/1208) - Added pbmm2 as reads aligner option in `ALIGN` subworkflow
- [#1208](https://github.com/genomic-medicine-sweden/nallo/pull/1208) - Added `SAMTOOLS_CALMD` to add MD tag needed for sniffles after pbmm2
- [#1208](https://github.com/genomic-medicine-sweden/nallo/pull/1208) - Added new read group param to `CONVERT_INPUT_FASTQS` config to add RG, SM and DS tags to bam when converting with `SAMTOOLS_IMPORT` and read aligner is pbmm2
- [#1209](https://github.com/genomic-medicine-sweden/nallo/pull/1209) - Added tests for `clean_sniffles`
- [#1159](https://github.com/genomic-medicine-sweden/nallo/pull/1159) - Added `ONT_R10_AS` preset for Oxford Nanopore adaptive sampling runs, with preset defaults: `sv_callers=sniffles`, `skip_mitochondrial_calling=true`, `skip_sex_check=true`, `skip_genome_assembly=true`
- [#1159](https://github.com/genomic-medicine-sweden/nallo/pull/1159) - Added on-target read pre-filtering in `QC_ALIGNED_READS`: when `--target_regions` is set, reads are filtered with `SAMTOOLS_VIEW` to on-target regions before CRAMINO QC, ensuring QC metrics reflect only on-target data
- [#1217](https://github.com/genomic-medicine-sweden/nallo/pull/1217) - Added `mm2plus` as an option to align reads to the reference and for assembly alignment
- [#1222](https://github.com/genomic-medicine-sweden/nallo/pull/1222) - Added `VEP_PREP_SV` module: caller-agnostic SV VCF normalisation before VEP annotation. Remaps non-canonical SVTYPEs (`TRA→BND`, `DUP/INS→DUP`, `DEL/INV→DEL`, `INVDUP→DUP`) and records the original in `ORIG_SVTYPE`. Includes Sniffles v1-specific fixes: missing `STRANDBIAS` FILTER header injection and removal of synthetic `END=POS` and `SVLEN=1` values
- [#1226](https://github.com/genomic-medicine-sweden/nallo/pull/1226) - Added addition of column for `hgnc_id` and `region_type` to methbat profile with new `csvtk/join` module
- [#1226](https://github.com/genomic-medicine-sweden/nallo/pull/1226) - Added filtering step with `gawk` to `annotate_methylation`, removing variants with `NA` in the `cpg_label`
- [#1240](https://github.com/genomic-medicine-sweden/nallo/pull/1240) - Added DeBreak as a new SV caller option (`--sv_callers debreak`)
- [#1252](https://github.com/genomic-medicine-sweden/nallo/pull/1252) - Added `--extra_vep_options_snv_mito` param for MT-specific VEP annotation (excludes nuclear-only flags `--sift`, `--polyphen`, `--humdiv`) and `--genmod_score_config_snvs_mito` param to route mitochondrial SNVs to a dedicated rank model
- [#1260](https://github.com/genomic-medicine-sweden/nallo/pull/1260) - Added samplesheet-based entry point routing: three new columns (`aligned_bam`, `snv_vcf`, `sv_vcf`) allow providing pre-aligned BAMs or pre-called VCFs directly in the samplesheet. The pipeline derives `meta.entry_point` (`fastq`/`ubam`/`bam`/`vcf`) at parse time and routes samples channel-based accordingly. Pre-phasing family VCFs are now published to `unphased/` on every run.
- [#1268](https://github.com/genomic-medicine-sweden/nallo/pull/1268) - Added optional population VCF and index inputs for Sentieon DNAscope SNV-calling via `--sentieon_population_vcf` and `--sentieon_population_tbi`
- [#1271](https://github.com/genomic-medicine-sweden/nallo/pull/1271) - Added `COLLAPSE_MITOCHONDRIAL_GT` module to `call_mitochondrial_variants`, collapsing mitorsaw's per-haplotype pseudo-ploidy `GT` field (one entry per detected mitochondrial haplotype) into a standard diploid `GT` (`0/0`, `0/1`, `1/1`) for interoperability with the rest of the pipeline
- [#1273](https://github.com/genomic-medicine-sweden/nallo/pull/1273) - Added `--publish_input_aligned_bams` to publish the aligned BAMs given in the samplesheet as aligned reads (default `false`)
- [#1277](https://github.com/genomic-medicine-sweden/nallo/pull/1277) - Added `--filter_vep_snvs_expression` and `--filter_vep_svs_expression` for custom VEP annotation-based filtering of SNVs and SVs. Expressions can be used without an HGNC ID file or combined with `--filter_variants_hgnc_ids` using `and`; when bcftools filtering is also enabled, it runs before VEP filtering.
- [#1287](https://github.com/genomic-medicine-sweden/nallo/pull/1287) - Added Kivvi for FSHD analysis (calls long D4Z4 repeats for FSHD resolution and KIV2 repeats for LPA)
- [#1286](https://github.com/genomic-medicine-sweden/nallo/pull/1286) - Added `--paraphase_config` param to allow custom configuration of paraphase
- [#1307](https://github.com/genomic-medicine-sweden/nallo/pull/1307) - Added `--trgt_spanning_repeats_output_format` parameter to control the output format of TRGT separately from the general alignment format. The default takes the same value as the general alignment output format.
- [#1353](https://github.com/genomic-medicine-sweden/nallo/pull/1353) - Added `genmod_score_config_snvs_mito = null` to vcf stub test.

### Changed

- [#968](https://github.com/genomic-medicine-sweden/nallo/pull/968) - `whatshap` now use pedigree information to phase by default. Disable with `--whatshap_pedigree_phasing false`
- [#1029](https://github.com/genomic-medicine-sweden/nallo/pull/1029) - Updated contribution guidelines
- [#1040](https://github.com/genomic-medicine-sweden/nallo/pull/1040) - Changed `annotate_paralogs` to workflow outputs
- [#1041](https://github.com/genomic-medicine-sweden/nallo/pull/1041) - Changed `annotate_repeat_expansions` to workflow outputs
- [#1042](https://github.com/genomic-medicine-sweden/nallo/pull/1042) - Changed `bam_infer_sex` to workflow outputs
- [#1047](https://github.com/genomic-medicine-sweden/nallo/pull/1047) - Changed `genome_assembly` to workflow outputs
- [#1050](https://github.com/genomic-medicine-sweden/nallo/pull/1050) - Changed version to 0.13.0dev
- [#1051](https://github.com/genomic-medicine-sweden/nallo/pull/1051), [#1078](https://github.com/genomic-medicine-sweden/nallo/pull/1078) - Split `samplesheet_stub` test into six separate test files
- [#1053](https://github.com/genomic-medicine-sweden/nallo/pull/1053) - Changed `phasing`, `hiphase`, `longphase` and `whatshap` to workflow outputs
- [#1054](https://github.com/genomic-medicine-sweden/nallo/pull/1054) - Changed `qc_aligned_reads` to workflow outputs
- [#1058](https://github.com/genomic-medicine-sweden/nallo/pull/1058) - Update nf-test in CI to 0.9.5
- [#1059](https://github.com/genomic-medicine-sweden/nallo/pull/1059) - Changed `qc_phasing` to workflow outputs
- [#1060](https://github.com/genomic-medicine-sweden/nallo/pull/1060) - Changed `call_methylation_methbat` to workflow outputs
- [#1061](https://github.com/genomic-medicine-sweden/nallo/pull/1061) - Changed `annotated_repeats` workflow outputs to not include params.outdir, added by mistake in [#1041](https://github.com/genomic-medicine-sweden/nallo/pull/1041)
- [#1065](https://github.com/genomic-medicine-sweden/nallo/pull/1065) - Changed `qc_snvs` to workflow outputs
- [#1062](https://github.com/genomic-medicine-sweden/nallo/pull/1062) - Updated contribution guidelines regarding `.set` which might soon be restricted
- [#1063](https://github.com/genomic-medicine-sweden/nallo/pull/1063) - Updated contribution guidelines regarding sorting include statements alphabetically
- [#1064](https://github.com/genomic-medicine-sweden/nallo/pull/1064) - Changed `prepare_gens_inputs` to workflow outputs
- [#1067](https://github.com/genomic-medicine-sweden/nallo/pull/1067) - Changed `chromograph` to workflow outputs
- [#1068](https://github.com/genomic-medicine-sweden/nallo/pull/1068) - Changed `call_svs` to workflow outputs
- [#1069](https://github.com/genomic-medicine-sweden/nallo/pull/1069) - Changed `vcf_concat_norm_variants` to workflow outputs
- [#1070](https://github.com/genomic-medicine-sweden/nallo/pull/1070) - Changed `call_methylation_modkit` to workflow outputs
- [#1073](https://github.com/genomic-medicine-sweden/nallo/pull/1073) - Changed `call_paralogs` to workflow outputs
- [#1071](https://github.com/genomic-medicine-sweden/nallo/pull/1071) - Changed `call_repeat_expansions_trgt` to workflow outputs
- [#1077](https://github.com/genomic-medicine-sweden/nallo/pull/1077) - Moved testing of CRAM output from `samplesheet_target_regions_null` to `samplesheet` so it does not only run on PRs to the master branch
- [#1072](https://github.com/genomic-medicine-sweden/nallo/pull/1072) - Update local module sentieon/dnascope-longread
- [#1075](https://github.com/genomic-medicine-sweden/nallo/pull/1075) - Template update for nf-core tools 4.0.2
- [#1075](https://github.com/genomic-medicine-sweden/nallo/pull/1075) - Changed minimum nextflow version to 25.10.4
- [#1077](https://github.com/genomic-medicine-sweden/nallo/pull/1077) - Moved testing of CRAM output from `samplehsheet_target_regions_null` to `samplesheet` so it not only runs on PRs to the master branch
- [#1079](https://github.com/genomic-medicine-sweden/nallo/pull/1079) - Changed sample outputs for `call_repeat_expansions_strdust` to `vcfexpress` output (with `FOUND_IN` tag) instead of `strdust` output
- [#1079](https://github.com/genomic-medicine-sweden/nallo/pull/1079) - Changed `call_repeat_expansions_strdust` to workflow outputs
- [#1080](https://github.com/genomic-medicine-sweden/nallo/pull/1080) - Changed `vcf_concat_sort_variants` to workflow outputs
- [#1082](https://github.com/genomic-medicine-sweden/nallo/pull/1082) - Changed `nallo` to workflow outputs
- [#1084](https://github.com/genomic-medicine-sweden/nallo/pull/1084) - Updated nf-core module for `peddy`
- [#1088](https://github.com/genomic-medicine-sweden/nallo/pull/1088) - Changed to emit all files and indexes separately from `nallo.nf`
- [#1089](https://github.com/genomic-medicine-sweden/nallo/pull/1089) - Version sorted workflow output related items
- [#1090](https://github.com/genomic-medicine-sweden/nallo/pull/1090) - Renamed workflow output related items
- [#1091](https://github.com/genomic-medicine-sweden/nallo/pull/1091) - Renamed `ch_vcf_tbi_per_region` channels in `nallo`
- [#1093](https://github.com/genomic-medicine-sweden/nallo/pull/1093) - Simplified methylation-related conditionals in `nallo`
- [#1094](https://github.com/genomic-medicine-sweden/nallo/pull/1094) - Simplified repeats-related conditionals in `nallo`
- [#1095](https://github.com/genomic-medicine-sweden/nallo/pull/1095) - Simplified peddy-related conditionals in `nallo`
- [#1096](https://github.com/genomic-medicine-sweden/nallo/pull/1096) - Simplified cram-related conditionals in `nallo`
- [#1097](https://github.com/genomic-medicine-sweden/nallo/pull/1097) - Simplified phasing-related if statement in `nallo`
- [#1102](https://github.com/genomic-medicine-sweden/nallo/pull/1102) - Updated testdata commit with new genmod score config
- [#1104](https://github.com/genomic-medicine-sweden/nallo/pull/1104) - Updated .nf-core.yml to allow for template_strings in new github/nf-dev-guidelines.yaml
- [#1107](https://github.com/genomic-medicine-sweden/nallo/pull/1107) - Moved alignment into subworkflow `ALIGN`
- [#1111](https://github.com/genomic-medicine-sweden/nallo/pull/1111) - Refactored gVCF grouping to reduce code duplication in `nallo`
- [#1112](https://github.com/genomic-medicine-sweden/nallo/pull/1112) - Changed testdata commit to include data with a deletion in the mitochondrial chromosome
- [#1118](https://github.com/genomic-medicine-sweden/nallo/pull/1118) - Changed testdata commit
- [#1126](https://github.com/genomic-medicine-sweden/nallo/pull/1126) - Changed `ch_* = <...>` instead of `.set { }` in the pipeline
- [#1127](https://github.com/genomic-medicine-sweden/nallo/pull/1127), [#1130](https://github.com/genomic-medicine-sweden/nallo/pull/1130) - Run `nextflow lint -format -harshil-alignment` on configuration files, local modules and subworkflows, nallo.nf
- [#1119](https://github.com/genomic-medicine-sweden/nallo/pull/1119) - Changed Expression of `filter_snvs_expression`in test `tests/samplesheet_multisample_bam.nf.test` in order to be compatible with mitochondrial vcf fields
- [#1025](https://github.com/genomic-medicine-sweden/nallo/pull/1025) - Changed logic in `subworkflows/local/gvcf_glnexus_norm_variants/main.nf` to handle caller from the meta including the mitochondrial caller
- [#1025](https://github.com/genomic-medicine-sweden/nallo/pull/1025) - Mitochondrial variants do not go through the phasing
- [#1025](https://github.com/genomic-medicine-sweden/nallo/pull/1025) - Changed output of `SCATTER_GENOME` to output `bed_nuclear_intervals` and `mitochondrial_nuclear_intervals`
- [#1145](https://github.com/genomic-medicine-sweden/nallo/pull/1145) - Replaced local hiphase module with nf-core one
- [#1149](https://github.com/genomic-medicine-sweden/nallo/pull/1149) - Replaced local `echtvar/anno` module with nf-core one
- [#1156](https://github.com/genomic-medicine-sweden/nallo/pull/1156) - Changed pbmm2 input in `ALIGN` subworkflow to match BAM files and reference by sample ID for alignment with pbmm2 if reference genome (e.g. hg38) is not used
- [#1169](https://github.com/genomic-medicine-sweden/nallo/pull/1169) - Updated nf-dev guidelines sync config
- [#1178](https://github.com/genomic-medicine-sweden/nallo/pull/1178) - Updated dataset with unmasked reference and only ML and MM tags in the fastq test file
- [#1181](https://github.com/genomic-medicine-sweden/nallo/pull/1181) - Updated minimum nextflow version to 26.04.4
- [#1182](https://github.com/genomic-medicine-sweden/nallo/pull/1182) - Formatted all config files with `nextflow lint -format -harshil-alignment`
- [#1183](https://github.com/genomic-medicine-sweden/nallo/pull/1183) - Formatted all local subworkflows and modules with `nextflow lint -format -harshil-alignment`
- [#1189](https://github.com/genomic-medicine-sweden/nallo/pull/1189) - Changed to use intro section added in https://github.com/genomic-medicine-sweden/nf-dev-guidelines/pull/39
- [#1184](https://github.com/genomic-medicine-sweden/nallo/pull/1184) - Update `.nf-core.yml` to remove lint ignore directive for template strings in `assets/nf-dev-guidelines.yaml`.
- [#1185](https://github.com/genomic-medicine-sweden/nallo/pull/1185) - Rename nf-dev-guidelines config to `contribution-guidelines-config.yaml`.
- [#1197](https://github.com/genomic-medicine-sweden/nallo/pull/1197) - Updated all genmod modules
- [#1196](https://github.com/genomic-medicine-sweden/nallo/pull/1196) - Updated SVDB modules
- [#1206](https://github.com/genomic-medicine-sweden/nallo/pull/1206) - Changed default glnexus config from `DeepVariant_unfiltered` to a custom config in `assets/` due to unfixed [bug](https://github.com/dnanexus-rnd/GLnexus/issues/286)?
- [#1159](https://github.com/genomic-medicine-sweden/nallo/pull/1159) - Changed `call_methylation_modkit` to use GAWK to strip non-BED content from `modkit_call_regions` before processing
- [#1159](https://github.com/genomic-medicine-sweden/nallo/pull/1159) - Changed mosdepth MultiQC input to use the regional coverage distribution when `--target_regions` is set
- [#1218](https://github.com/genomic-medicine-sweden/nallo/pull/1218) - Changed default mitochondrial caller for the `ONT_R10` preset to `deepvariant`
- [#1219](https://github.com/genomic-medicine-sweden/nallo/pull/1219) - Changed nf-test CI action to retry once on transient network/disk failures
- [#1141](https://github.com/genomic-medicine-sweden/nallo/pull/1141) - Moved merging of vcfs out of `CALL_SVS` in new `MERGE_SVS` subworkflow
- [#1229](https://github.com/genomic-medicine-sweden/nallo/pull/1229) - Moved `VCFEXPRESS` (FOUND_IN tagging) from `CALL_SVS` to `MERGE_SVS`, running after `SVDB_MERGE_BY_CALLER`
- [#1234](https://github.com/genomic-medicine-sweden/nallo/pull/1234) - Changed input of `CHROMOGRAPH` and `PEDDY` to unfiltered snvs since it can currently be filtered by `pre_vep_snv_filter_expression`
- [#1232](https://github.com/genomic-medicine-sweden/nallo/pull/1232) - Changed the re-headering of the SV VCFs, now part of a new subworkflow `REHEADER_SV_VCF`
- [#1225](https://github.com/genomic-medicine-sweden/nallo/pull/1225) - Replaced `extra_vep_options` with separate `extra_vep_options_snv` and `extra_vep_options_sv` parameters, appended after the core VEP command for each variant type
- [#1225](https://github.com/genomic-medicine-sweden/nallo/pull/1225) - Moved enrichment VEP flags (`--appris`, `--biotype`, `--hgvs`, etc.) from the hardcoded core command to the default values of `extra_vep_options_snv` and `extra_vep_options_sv`; the core command now contains only pipeline-critical flags
- [#1244](https://github.com/genomic-medicine-sweden/nallo/pull/1244) - Updated `hiphase` module to fix typo in `hiphase` command
- [#1240](https://github.com/genomic-medicine-sweden/nallo/pull/1240) - Upgraded `sniffles` to v2.8.0 and migrated Sniffles v1.0.12 to local module `SNIFFLES1` (`--sv_callers sniffles1`, mutually exclusive with `sniffles` v2); `--sniffles_min_heterozygous_allele_frequency` applies to `SNIFFLES1` only (Sniffles v2 uses coverage-based het filtering via `SUPPORT_MIN` FILTER, making `--minhetsupport` redundant)
- [#1240](https://github.com/genomic-medicine-sweden/nallo/pull/1240) - Updated `VEP_PREP_SV` to apply Sniffles v1-specific caller fixes (STRANDBIAS FILTER header injection, synthetic `END=POS`/`SVLEN=1` removal) only when processing `SNIFFLES1` output; SVTYPE remapping applies to all callers
- [#1240](https://github.com/genomic-medicine-sweden/nallo/pull/1240) - `REHEADER_SV_VCF` now passes the reference FAI to `BCFTOOLS_REHEADER`, ensuring all reference `##contig` lines are present in per-caller VCFs before SVDB merge
- [#1253](https://github.com/genomic-medicine-sweden/nallo/pull/1253) - Refactored `CALL_SVS` into per-caller subworkflows (`SNIFFLES_SV`, `SNIFFLES1_SV`, `SEVERUS_SV`, `DEBREAK_SV`, `HIFICNV_SV`, `SAWFISH_SV`); `CALL_SVS` now emits a single `sv_calls` channel (3-tuple `[meta, vcf, tbi]`, where `tbi` is `[]` for callers that do not pre-index); `nallo.nf` branches on `meta.skip_vep_prep` to route calls through `VEP_PREP_SV` + `BCFTOOLS_SORT` or bypass it, then rejoins before the optional region filter and reheader step; `needs_reheader` and `skip_vep_prep` flags stamped on `meta` by each per-caller subworkflow
- [#1263](https://github.com/genomic-medicine-sweden/nallo/pull/1263) - Changed filtering of mitochondrial variants from mitorsaw in to use SNV/SV call regions in addition to size for filtering
- [#1266](https://github.com/genomic-medicine-sweden/nallo/pull/1266) - Set explicit matching parameters for `SVDB_QUERY`, `SVDB_MERGE_BY_CALLER` and `SVDB_MERGE_BY_FAMILY` (`--overlap`, `--bnd_distance`, `--ins_distance`, `--ins_svlen_ratio` and `--ins_seq_similarity`) and expose them as the `--svdb_query_*`, `--svdb_merge_by_caller_*` and `--svdb_merge_by_family_*` parameters
- [#1272](https://github.com/genomic-medicine-sweden/nallo/pull/1272) - Changed CI to use `latest-stable` version of Nextflow instead of `latest-everything`
- [#1268](https://github.com/genomic-medicine-sweden/nallo/pull/1268) - Updated the sentieon-cli container from `1.6.2-0` to `2.0.0-0`
- [#1280](https://github.com/genomic-medicine-sweden/nallo/pull/1280/) - Updated commit hash for test dataset paths
- [#1273](https://github.com/genomic-medicine-sweden/nallo/pull/1273) - A single aligned BAM per sample (`aligned_bam` entry points) is now indexed with `SAMTOOLS_INDEX` instead of being passed through `SAMTOOLS_MERGE`; published `*_haplotagged` files are always named after the sample
- [#1277](https://github.com/genomic-medicine-sweden/nallo/pull/1277) - Renamed `--filter_snvs_expression` and `--filter_svs_expression` to `--filter_bcftools_snvs_expression` and `--filter_bcftools_svs_expression` to distinguish bcftools filtering from the new VEP filtering options.
- [#1291](https://github.com/genomic-medicine-sweden/nallo/pull/1291) - Clarified that `sniffles` and `sniffles1` can be run together with `--sv_callers_to_run`; only one can be merged
- [#1293](https://github.com/genomic-medicine-sweden/nallo/pull/1293) - `SAMTOOLS_CALMD` runs after pbmm2 only for `sniffles1`, or for `severus` after portello
- [#1294](https://github.com/genomic-medicine-sweden/nallo/pull/1294) - HiFiCNV and Sawfish run with `--skip_snv_calling` when their MAF track is disabled (`--create_maf_track false`); the start-up check now only requires SNV calling for the MAF track
- [#1297](https://github.com/genomic-medicine-sweden/nallo/pull/1297) - Updated minimum Nextflow version to 26.10.3
- [#1303](https://github.com/genomic-medicine-sweden/nallo/pull/1303) - Updated modkit to [0.6.4](https://github.com/nanoporetech/modkit/releases/tag/v0.6.4)
- [#1296](https://github.com/genomic-medicine-sweden/nallo/pull/1296) - Updated `hiphase` module so stub output names match the real run
- [#1313](https://github.com/genomic-medicine-sweden/nallo/pull/1313) - Updated nf-test CI `setup-apptainer` to v3.0.0
- [#1311](https://github.com/genomic-medicine-sweden/nallo/pull/1311) - Updated `sawfish` modules to [v2.3.1](https://github.com/PacificBiosciences/sawfish/releases/tag/v2.3.1)
- [#1320](https://github.com/genomic-medicine-sweden/nallo/pull/1320) - Updated `longphase` modules to v2.1.1
- [#1309](https://github.com/genomic-medicine-sweden/nallo/pull/1309) - Updated local `sentieon/dnascope-longread` module to [v2.0.1](https://github.com/Sentieon/sentieon-cli/releases/tag/v2.0.1)
- [#1318](https://github.com/genomic-medicine-sweden/nallo/pull/1318) - Updated local modules `collapse_mitochondrial_gt` and `vep_prep_sv` to Python 3.14.4, and switched `create_pedigree_file` to a coreutils image, as it does not use Python
- [#1308](https://github.com/genomic-medicine-sweden/nallo/pull/1308) - Updated trgt to 5.1.0
- [#1322](https://github.com/genomic-medicine-sweden/nallo/pull/1322) - Updated all nf-core modules that don't include version bumps
- [#1342](https://github.com/genomic-medicine-sweden/nallo/pull/1342) - Updated `paraphase` to 4.1.0 and `paraphrase` to 0.3.0
- [#1346](https://github.com/genomic-medicine-sweden/nallo/pull/1346) - Updated all remaining nf-core modules. For more details about what was changed, see PR description.
- [#1351](https://github.com/genomic-medicine-sweden/nallo/pull/1351) - `--genmod_score_config_snvs_mito` is now only required when neither `--skip_rank_variants` nor `--skip_mitochondrial_calling` is set
- [#1353](https://github.com/genomic-medicine-sweden/nallo/pull/1353) - Fixed mitochondrial ranking being initialized when `--skip_mitochondrial_calling` was enabled, causing an error when `--genmod_score_config_snvs_mito` was omitted.
- [#1356](https://github.com/genomic-medicine-sweden/nallo/pull/1356) - Updated version to 0.13.0

### Removed

- [#1072](https://github.com/genomic-medicine-sweden/nallo/pull/1072) - Remove sentieon/dnascope-longread Dockerfile
- [#1087](https://github.com/genomic-medicine-sweden/nallo/pull/1087) - Removed all publishDir directives from configs
- [#1087](https://github.com/genomic-medicine-sweden/nallo/pull/1087) - Removed empty qc_snv.config
- [#1092](https://github.com/genomic-medicine-sweden/nallo/pull/1092) - Removed unused SVDB import in `nallo`
- [#1100](https://github.com/genomic-medicine-sweden/nallo/pull/1100) - Removed tabix from SNV and SV annotation subworkflows
- [#1125](https://github.com/genomic-medicine-sweden/nallo/pull/1125) - Removed `samplesheet_ont.csv` because it is unused.
- [#1163](https://github.com/genomic-medicine-sweden/nallo/pull/1163) - Removed `--run_methbat` and `--run_modkit` parameters; use `--methylation_callers` instead
- [#1205](https://github.com/genomic-medicine-sweden/nallo/pull/1205) - Removed use of 2 cpus for `GENMOD_MODELS` in `base.config` since the bug was fixed in v.3.12.0
- [#1222](https://github.com/genomic-medicine-sweden/nallo/pull/1222) - Removed `CLEAN_SNIFFLES` module (replaced by `VEP_PREP_SV`)
- [#1224](https://github.com/genomic-medicine-sweden/nallo/pull/1224) - Removed hardcoded memory use in config for `RANK_VARIANTS:BCFTOOLS_SORT` since it is already covered by `task.memory` in the module
- [#1225](https://github.com/genomic-medicine-sweden/nallo/pull/1225) - Removed `--polyphen p`, `--sift p`, `--humdiv` from the SV VEP core command; these amino-acid substitution predictors produce no meaningful output for SVs
- [#1236](https://github.com/genomic-medicine-sweden/nallo/pull/1236) - Removed `BCFTOOLS_VIEW_SV` passthrough process; output naming moved to `main.nf` `path {}` closures
- [#1245](https://github.com/genomic-medicine-sweden/nallo/pull/1245) - Updated VEP from 110 to 116.1; removed the local downgrade patch; updated default `vep_cache_version` to 116
- [#1245](https://github.com/genomic-medicine-sweden/nallo/pull/1245) - Updated `ensemblvep/filtervep` and `vcf_filter_bcftools_ensemblvep` to current nf-core/modules versions; `vcf_filter_bcftools_ensemblvep` now uses `htslib/bgziptabix` instead of `tabix/bgziptabix`
- [#1260](https://github.com/genomic-medicine-sweden/nallo/pull/1260) - Removed `--premapped` parameter; use the `aligned_bam` samplesheet column instead
- [#1350](https://github.com/genomic-medicine-sweden/nallo/pull/1350) - Removed unused `ext.prefix`, `ext.suffix = 'tsv|txt|vcf'` and unused processes from configs after updating all the nf-core modules

### Fixed

- [#1045](https://github.com/genomic-medicine-sweden/nallo/pull/1045) - Fixed `--skip_sex_check` should depend on `--skip_alignment` in workflow checks on pipeline start.
- [#1056](https://github.com/genomic-medicine-sweden/nallo/pull/1056) - Fixed nf-test CI not passing the matrix Nextflow version to the setup action.
- [#1079](https://github.com/genomic-medicine-sweden/nallo/pull/1079) - Fixed typo in tests for `call_methylation_methbat`
- [#1142](https://github.com/genomic-medicine-sweden/nallo/pull/1142) - Fixed Sentieon-specific SNV filtering to use the configured `--snv_caller` parameter
- [#1172](https://github.com/genomic-medicine-sweden/nallo/pull/1172) - Fixed `--ubam` being set for `QC_PHASING:CRAMINO`, suppressing alignment-dependent metrics including `read_identity`
- [#1162](https://github.com/genomic-medicine-sweden/nallo/pull/1162) - Fixed `ECHTVAR_ANNO` channel shape mismatch after nf-core module swap by wrapping databases channel with meta
- [#1180](https://github.com/genomic-medicine-sweden/nallo/pull/1180) - Fixed pipeline configs affecting subworkflow tests (that should be isolated)
- [#1163](https://github.com/genomic-medicine-sweden/nallo/pull/1163) - Fixed `--skip_methylation_annotation` default: now `true` when methbat is not active, so methylation annotation is only enabled when methbat ran
- [#1196](https://github.com/genomic-medicine-sweden/nallo/pull/1196) - Fixed SVDB merge reordering priorities on retries
- [#1201](https://github.com/genomic-medicine-sweden/nallo/pull/1201) - Fixed nf-test not triggering on configuration file changes
- [#1140](https://github.com/genomic-medicine-sweden/nallo/pull/1140) - Fixed sorting of mitochondrial vcf
- [#1250](https://github.com/genomic-medicine-sweden/nallo/pull/1250) - Fixed missing validation for `--methbat_map` causing a cryptic combine error when the parameter is not provided and methylation annotation is active
- [#1240](https://github.com/genomic-medicine-sweden/nallo/pull/1240) - Fixed missing `##contig=<ID=chrM>` in the merged SV VCF: Sniffles v2 only writes `##contig` lines for chromosomes where SVs were called; when HiFiCNV called CNVs at chrM the merged VCF had chrM records but no chrM contig definition, causing `bcftools view --samples` and `bcftools sort` to fail
- [#1259](https://github.com/genomic-medicine-sweden/nallo/pull/1259) - Fixed `snvs/family` output silently missing on targeted runs whose capture does not cover chrM: `groupKey` at `CONCAT_SORT_RANKED_SNVS` expected `num_intervals + 1` items but the mito VCF never arrived because `call_mitochondrial_variants` skips families with an empty mito BED
- [#1268](https://github.com/genomic-medicine-sweden/nallo/pull/1268) - Fixed inconsistent sample order in Sentieon joint-called VCFs by sorting gVCF and index inputs by filename before GVCFtyper, to match the ordering used for mitochondrial merging
- [#1275](https://github.com/genomic-medicine-sweden/nallo/pull/1275) - Fixed `tests/stub_methbat_map_validation.nf.test` test to catch the error message in the stderr not in the stdout
- [#1283](https://github.com/genomic-medicine-sweden/nallo/pull/1283) - Fixed tests and formatting for Nextflow 26.10.0: aliased test setup processes that the tested workflow also calls, assert on stdout and stderr for expected error messages, and formatted config header comments with the 26.10.0 formatter
- [#1282](https://github.com/genomic-medicine-sweden/nallo/pull/1282) - Fixed `GLNEXUS` failing on long reference names (gVCF dataset names over 100 characters): interval BEDs are now named by genome (`nuclear`, `nuclear_chunk.NNNNN`, `mitochondrial`) instead of by reference, so gVCF names no longer depend on the reference or `--snv_call_regions` file names
- [#1293](https://github.com/genomic-medicine-sweden/nallo/pull/1293) - Fixed `sniffles1` failing after pbmm2 when written with capitals (e.g. `Sniffles1`)
- [#1294](https://github.com/genomic-medicine-sweden/nallo/pull/1294) - Fixed `--skip_snv_calling` with SV calling failing at launch with `No such variable: sample_snv_vcf`
- [#1297](https://github.com/genomic-medicine-sweden/nallo/pull/1297) - Fixed formatting for Nextflow 26.10.3: aligned comments of take/emit entries with the 26.10.3 formatter
- [#1302](https://github.com/genomic-medicine-sweden/nallo/pull/1302) - Fixed PacBio runs without `--sv_call_regions` failing at launch with `No signature of method: java.lang.String.map()` in `call_mitochondrial_variants`
- [#1296](https://github.com/genomic-medicine-sweden/nallo/pull/1296) - Fixed `--phaser hiphase` assigning haplotagged BAMs to the wrong samples when a sample ID is a prefix of another sample's BAM name: BAMs are now matched to samples by family and exact output name
- [#1331](https://github.com/genomic-medicine-sweden/nallo/pull/1331) - Fixed pipeline crash when combining `--skip_kivvi` and `alignment_output_format` set to `cram`
- [#1335](https://github.com/genomic-medicine-sweden/nallo/pull/1335) - Fixed missing snapshots updates after Longphase update
- [#1319](https://github.com/genomic-medicine-sweden/nallo/pull/1319) - Fixed paraphrase output rows changing order between runs: Paraphase JSONs are now sorted by sample name within each family
- [#1332](https://github.com/genomic-medicine-sweden/nallo/pull/1332) - Fixed `SVDB_QUERY` failing with `KeyError: 'END'` when `SVDB_MERGE` clustered a `<TRA>` record with `BND` records from other callers, by updating the SVDB modules to 2.12.2
- [#1355](https://github.com/genomic-medicine-sweden/nallo/pull/1355) - Fixed CADD annotation to use the BGZF output matching its tabix index instead of the original CADD gzip file. Fixed annotate_cadd config to use args2 from `HTSLIB_BGZIPTABIX` instead of args.

### Parameters

| Old parameter                    | New parameter                               |
| -------------------------------- | ------------------------------------------- |
|                                  | `--mitochondrial_sv_min_size`               |
|                                  | `--mitorsaw_minimum_read_count`             |
|                                  | `--mitorsaw_minimum_maf`                    |
| `--run_methbat` / `--run_modkit` | `--methylation_callers`                     |
|                                  | `--skip_portello`                           |
|                                  | `--read_aligner`                            |
|                                  | `--pbmm2_preset`                            |
|                                  | `--glnexus_config`                          |
|                                  | `--preset ONT_R10_AS`                       |
|                                  | `--assembly_aligner`                        |
|                                  | `--methbat_map`                             |
|                                  | `--svdb_merge_by_caller_overlap`            |
|                                  | `--svdb_merge_by_caller_bnd_distance`       |
|                                  | `--svdb_merge_by_caller_ins_distance`       |
|                                  | `--svdb_merge_by_caller_ins_svlen_ratio`    |
|                                  | `--svdb_merge_by_caller_ins_seq_similarity` |
|                                  | `--svdb_merge_by_family_overlap`            |
|                                  | `--svdb_merge_by_family_bnd_distance`       |
|                                  | `--svdb_merge_by_family_ins_distance`       |
|                                  | `--svdb_merge_by_family_ins_svlen_ratio`    |
|                                  | `--svdb_merge_by_family_ins_seq_similarity` |
|                                  | `--svdb_query_overlap`                      |
|                                  | `--svdb_query_bnd_distance`                 |
|                                  | `--svdb_query_ins_distance`                 |
|                                  | `--svdb_query_ins_svlen_ratio`              |
|                                  | `--svdb_query_ins_seq_similarity`           |
| `--filter_snvs_expression`       | `--filter_bcftools_snvs_expression`         |
| `--filter_svs_expression`        | `--filter_bcftools_svs_expression`          |
|                                  | `--filter_vep_snvs_expression`              |
|                                  | `--filter_vep_svs_expression`               |
|                                  | `--publish_input_aligned_bams`              |
|                                  | `--paraphase_config`                        |
|                                  | `--trgt_spanning_repeats_output_format`     |

> [!NOTE]
> Parameter has been updated if both old and new parameter information is present.
> Parameter has been added if just the new parameter information is present.
> Parameter has been removed if new parameter information isn't present.

### Module updates

| Tool                           | Old version | New version |
| ------------------------------ | ----------- | ----------- |
| sentieon-cli/dnascope-longread | 1.5.2       | 2.0.1       |
| hiphase                        | 1.4.0       | 1.6.0       |
| echtvar/anno                   | 0.2.2       | 0.2.4       |
| portello                       |             | 0.7.0       |
| samtools/addreplacerg          |             | 1.23.1      |
| gatk4/cleansam                 |             | 4.6.2.0     |
| find/concatenate               |             | 4.6.0       |
| genmod/annotate                | 3.10.2      | 3.12.0      |
| genmod/compound                | 3.10.2      | 3.12.0      |
| genmod/models                  | 3.10.2      | 3.12.0      |
| genmod/score                   | 3.10.2      | 3.12.0      |
| mitorsaw/haplotype             |             | 0.2.9       |
| pbmm2/align                    |             | 26.2.0      |
| samtools/calmd                 |             | 1.24        |
| samtools/view                  | 1.23.1      | 1.24        |
| mm2plus                        |             | 1.3         |
| samtools/merge                 | 1.23.1      | 1.24        |
| csvtk/join                     |             | 0.37.0      |
| sniffles                       | 1.0.12      | 2.7.3       |
| sniffles1 (local)              |             | 1.0.12      |
| debreak                        |             | 1.3         |
| svdb/merge                     | 2.8.4       | 2.12.2      |
| svdb/query                     | 2.8.4       | 2.12.2      |
| kivvi                          |             | 1.1.0       |
| modkit/pileup                  | 0.6.1       | 0.6.4       |
| modkit/bedmethyltobigwig       | 0.6.1       | 0.6.4       |
| sawfish/discover               | 2.3.0       | 2.3.1       |
| sawfish/jointcall              | 2.3.0       | 2.3.1       |
| longphase/phase                | 2.0.1       | 2.1.1       |
| longphase/haplotag             | 2.0.1       | 2.1.1       |
| trgt/genotype                  | 5.0.0       | 5.1.0       |
| trgt/merge                     | 5.0.0       | 5.1.0       |
| paraphase                      | 3.5.0       | 4.1.0       |
| paraphrase                     | 0.2.0       | 0.3.0       |
| cramino                        | 1.1.0       | 2.0.0       |
| csvtk                          | 0.31.0      | 0.37.0      |
| ensemblvep                     | 116.1       | 116.3       |
| find                           |             | 4.6.0       |
| pigz                           |             | 2.8         |
| gatk4                          | 4.6.2       | 4.7.0       |
| htslib                         | 1.24        | 1.25        |
| minimap2                       | 2.29-r1283  | 2.30-r1287  |
| mosdepth                       | 0.3.11      | 0.3.14      |
| gzip                           |             | 1.14        |
| sniffles                       | 2.8.0       | 2.8.1       |
| samtools                       | 1.23.1      | 1.25        |
| tiddit                         | 3.9.4       | 3.9.7       |
| tabix/tabix                    | 1.21        |             |

> [!NOTE]
> Version has been updated if both old and new version information is present.
> Version has been added if just the new version information is present.
> Version has been removed if new version information isn't present.

## 0.12.2 - [2026-08-12]

### `Changed`

- [#1223](https://github.com/genomic-medicine-sweden/nallo/pull/1223) - Updated config for `bcftools stats` to use alts instead of all variants after request from customer

## 0.12.1 - [2026-07-22]

### `Fixed`

- [#1214](https://github.com/genomic-medicine-sweden/nallo/pull/1214) - Updated `peddy` nf-core module to fix this [issue](https://github.com/genomic-medicine-sweden/nallo/issues/1084#event-28314854442)
- [#1214](https://github.com/genomic-medicine-sweden/nallo/pull/1214) - Fixed nf-test CI not passing the matrix Nextflow version to the setup action.

## 0.12.0 - [2026-04-28]

### Added

- [#922](https://github.com/genomic-medicine-sweden/nallo/pull/922) - Added parameters `--sniffles_min_support_reads`, `--sniffles_min_segment_length` and `--sniffles_min_heterozygous_allele_frequency` instead of hardcoding values in the config
- [#934](https://github.com/genomic-medicine-sweden/nallo/pull/934) - Added parameters `--sniffles_min_sv_size` and `--sawfish_min_sv_size` instead of hardcoding values in the config
- [#957](https://github.com/genomic-medicine-sweden/nallo/pull/957) - Added new `--skip_sex_check` parameter and validation for its usage in the pipeline
- [#959](https://github.com/genomic-medicine-sweden/nallo/pull/959) - Added GitHub workflow to add the PR checklist as a comment
- [#960](https://github.com/genomic-medicine-sweden/nallo/pull/960) - Added stub test for Chromograph with skipped annotation
- [#963](https://github.com/genomic-medicine-sweden/nallo/pull/963) - Added tests for `BAM_INFER_SEX` subworkflow
- [#971](https://github.com/genomic-medicine-sweden/nallo/pull/971) - Added `igenomes` and `fastqc` to template skip features, making future template updates smoother
- [#977](https://github.com/genomic-medicine-sweden/nallo/pull/977) - Added region name of the bed to `DEEPVARIANT_RUNDEEPVARIANT` tag
- [#1016](https://github.com/genomic-medicine-sweden/nallo/pull/1016) - Added cram and crai outputs to `align_assemblies`
- [#1024](https://github.com/genomic-medicine-sweden/nallo/pull/1024) - Added fai input to allow for pre-built index
- [#1035](https://github.com/genomic-medicine-sweden/nallo/pull/1035) - Added new subworkflow `ANNOTATE_METHYLATION`
- [#1035](https://github.com/genomic-medicine-sweden/nallo/pull/1035) - Added new `${family_id}_methbat_profile_annotated.tsv` output with concatenated and sorted samples methbat profiles by family with added `sample_id` column.

### Changed

- [#855](https://github.com/genomic-medicine-sweden/nallo/pull/855) - Updated nf-core modules
- [#907](https://github.com/genomic-medicine-sweden/nallo/pull/907) - Make the annotation of mitochondrial variants use distance 0 for ENSEMBLVEP_SNV
- [#907](https://github.com/genomic-medicine-sweden/nallo/pull/907) - The logic of SCATTER_GENOME subworkflow was changed, now we split the bed into regions only if `snv_calling_processes` is greater than one.
- [#907](https://github.com/genomic-medicine-sweden/nallo/pull/907) - Format nallo workflow and scatter_genome subworkflow with harshil alignment
- [#907](https://github.com/genomic-medicine-sweden/nallo/pull/907) - Change pipelines_testdata_base_path to point to resource with chrM in the input and in the vep_cache
- [#907](https://github.com/genomic-medicine-sweden/nallo/pull/907) - Update module gawk
- [#920](https://github.com/genomic-medicine-sweden/nallo/pull/920) - Updated version to 0.12.0dev
- [#927](https://github.com/genomic-medicine-sweden/nallo/pull/927) - Updated remaining nf-core modules to topics
- [#927](https://github.com/genomic-medicine-sweden/nallo/pull/927) - MethBat profile outputs now include unstable headers, added to `.nftignore`
- [#933](https://github.com/genomic-medicine-sweden/nallo/pull/933) - Changed tags of variant ranking processes to include analysis set
- [#938](https://github.com/genomic-medicine-sweden/nallo/pull/938) - Replaced local module `CREATE_SAMPLES_HAPLOTYPES_FILE` with updated nf-core gawk module to lessen maintenance burden of local modules
- [#940](https://github.com/genomic-medicine-sweden/nallo/pull/940) - Changed ext.args with parameters introduced in [#934](https://github.com/genomic-medicine-sweden/nallo/pull/934) to closures so parameters are evaluated at runtime
- [#942](https://github.com/genomic-medicine-sweden/nallo/pull/942) - Replaced local module `BUILD_INTERVALS` with nf-core gawk module to lessen maintenance burden of local modules
- [#943](https://github.com/genomic-medicine-sweden/nallo/pull/943) - Updated DeepVariant to 1.10.0
- [#944](https://github.com/genomic-medicine-sweden/nallo/pull/944) - Changed to topic versions for `CLEAN_SNIFFLES` and moved script from `/bin` to module directory
- [#935](https://github.com/genomic-medicine-sweden/nallo/pull/935) - Replaced local module `ADD_FOUND_IN_TAG` with vcfexpress nf-core module
- [#945](https://github.com/genomic-medicine-sweden/nallo/pull/945) - Replaced local module `CREATE_SAMPLES_FILE` with nf-core gawk module to lessen maintenance burden of local modules
- [#948](https://github.com/genomic-medicine-sweden/nallo/pull/948) - Replaced local modules `add_most_severe_consequence` and `add_most_severe_pli` with nf-core versions to lessen maintenance burden of local modules
- [#949](https://github.com/genomic-medicine-sweden/nallo/pull/949) - Replaced local HiFiCNV module with nf-core version to lessen maintenance burden of local modules
- [#951](https://github.com/genomic-medicine-sweden/nallo/pull/951) - Changed to topic versions in `CREATE_PEDIGREE_FILE`
- [#953](https://github.com/genomic-medicine-sweden/nallo/pull/953) - Changed to topic versions for local module `ECHTVAR_ANNO`
- [#954](https://github.com/genomic-medicine-sweden/nallo/pull/954) - Changed to topic versions in `HIPHASE`
- [#957](https://github.com/genomic-medicine-sweden/nallo/pull/957) - Moved requirement of `--somalier_sites` to `--skip_sex_check` instead of `--skip_alignment` since it is not needed for the alignment
- [#959](https://github.com/genomic-medicine-sweden/nallo/pull/959) - Updated PR template
- [#962](https://github.com/genomic-medicine-sweden/nallo/pull/962) - Changed peddy inputs from ranked to annotated or unannotated variants, depending on availability
- [#964](https://github.com/genomic-medicine-sweden/nallo/pull/964) - Limit `--snv_calling_processes` to `1` for sentieon due to issues with duplicated variants (see #926)
- [#966](https://github.com/genomic-medicine-sweden/nallo/pull/966) - Refactored the code related to variant ranking to reduce code duplication
- [#969](https://github.com/genomic-medicine-sweden/nallo/pull/969) - Split hifiasm process into two so they can have different resources: first only create bins then assembly with the bins already created
- [#974](https://github.com/genomic-medicine-sweden/nallo/pull/974) - Updated FastQC nf-core module
- [#975](https://github.com/genomic-medicine-sweden/nallo/pull/975) - Moved params from `nallo.nf` to main workflow
- [#975](https://github.com/genomic-medicine-sweden/nallo/pull/975) - Renamed `ch_databases` to `ch_echtvar_databases` for clarity
- [#975](https://github.com/genomic-medicine-sweden/nallo/pull/975) - Renamed `ch_input` to `ch_samplesheet` for clarity
- [#978](https://github.com/genomic-medicine-sweden/nallo/pull/978) - Move the sawfish maf track file generation from `samplesheet_multisample_bam.nf.test` to `samplesheet.nf.test` to speed up tests. Added sawfish caller to `samplesheet.nf.test`
- [#979](https://github.com/genomic-medicine-sweden/nallo/pull/979) - Changed tag of MultiQC process to multiqc
- [#981](https://github.com/genomic-medicine-sweden/nallo/pull/981) - Moved params from `PIPELINE_INITIALISATION` to main workflow and sorted inputs
- [#1016](https://github.com/genomic-medicine-sweden/nallo/pull/1016) - Renamed `ch_input` to `ch_samplesheet` for clarity
- [#1017](https://github.com/genomic-medicine-sweden/nallo/pull/1017) - Updated nf-test to 0.6.1
- [#1017](https://github.com/genomic-medicine-sweden/nallo/pull/1017) - Output CRAM version 3.1 instead of 3.0
- [#1019](https://github.com/genomic-medicine-sweden/nallo/pull/1019) - Update nf-schema to 2.7.0
- [#1020](https://github.com/genomic-medicine-sweden/nallo/pull/1020) - Updated `utils_nfschema_plugin`
- [#1021](https://github.com/genomic-medicine-sweden/nallo/pull/1021) - Updated parameters documentation
- [#1034](https://github.com/genomic-medicine-sweden/nallo/pull/1034) - Update stranger to 0.10.2
- [#1035](https://github.com/genomic-medicine-sweden/nallo/pull/1035) - Moved output of `CALL_METHYLATION_METHBAT` to `methylation/profile/sample/${sample_id}/`
- [#1038](https://github.com/genomic-medicine-sweden/nallo/pull/1038) - Updated version to 0.12.0
- [#1046](https://github.com/genomic-medicine-sweden/nallo/pull/1046) - Updated target_regions null snapshot

### Removed

- [#918](https://github.com/genomic-medicine-sweden/nallo/pull/918) - Removed Peddy sex check files from MultiQC because outputs are incorrect when female samples are input to the pipeline as male
- [#927](https://github.com/genomic-medicine-sweden/nallo/pull/927) - Removed the usage and support of `ch_versions` completely, in favour of topic versions
- [#927](https://github.com/genomic-medicine-sweden/nallo/pull/927) - Removed version snapshots from subworkflow tests
- [#950](https://github.com/genomic-medicine-sweden/nallo/pull/950) - Removed stray TODO statement
- [#951](https://github.com/genomic-medicine-sweden/nallo/pull/951) - Removed unused `SOMALIER_PED` import
- [#961](https://github.com/genomic-medicine-sweden/nallo/pull/961) - Removed `docs/CITATIONS.md` since the information is available in the MultiQC report
- [#970](https://github.com/genomic-medicine-sweden/nallo/pull/970) - Removed unused `BCFTOOLS_SORT` import and config
- [#980](https://github.com/genomic-medicine-sweden/nallo/pull/980) - Removed unused `CUSTOM_DUMPSOFTWAREVERSIONS` code in config
- [#1017](https://github.com/genomic-medicine-sweden/nallo/pull/1017) - Removed samtools convert patch to output CRAM 3.0

### Fixed

- [#939](https://github.com/genomic-medicine-sweden/nallo/pull/939) - Fixed nf-test not triggering on changes to `conf/`, which can affect pipeline outputs
- [#960](https://github.com/genomic-medicine-sweden/nallo/pull/960) - Fixed crash when preparing for chromograph while skipping annotating variants
- [#964](https://github.com/genomic-medicine-sweden/nallo/pull/957) - Fix sentieon spanning deletion calls crashing most_severe_consequence script due to missing CSQ
- [#1020](https://github.com/genomic-medicine-sweden/nallo/pull/1020) - Fixed the `--help` parameter not working

### Parameters

| Old parameter | New parameter                                  |
| ------------- | ---------------------------------------------- |
|               | `--sniffles_min_support_reads`                 |
|               | `--sniffles_min_segment_length`                |
|               | `--sniffles_min_heterozygous_allele_frequency` |
|               | `--sniffles_min_sv_size`                       |
|               | `--sawfish_min_sv_size`                        |
|               | `--skip_sex_check`                             |
|               | `--vep_mitochondrial_genome_distance`          |
|               | `--vep_nuclear_genome_distance`                |
|               | `--mitochondrial_caller`                       |
|               | `--skip_methylation_annotation`                |

> [!NOTE]
> Parameter has been updated if both old and new parameter information is present.
> Parameter has been added if just the new parameter information is present.
> Parameter has been removed if new parameter information isn't present.

### Module updates

| Tool                            | Old version | New version |
| ------------------------------- | ----------- | ----------- |
| modkit/bedmethyltobigwig        | 0.5.1-rc1   | 0.6.1       |
| modkit/pileup                   | 0.3.0       | 0.6.1       |
| mosdepth                        | 0.3.10      | 0.3.11      |
| multiqc                         | 1.31        | 1.33        |
| cadd                            | 1.6.1       | 1.7.3       |
| svdb/merge                      | 2.8.2       | 2.8.4       |
| svdb/query                      | 2.8.2       | 2.8.4       |
| gawk                            | 5.3.0       | 5.3.1       |
| vcfexpress                      |             | 0.3.4       |
| deepvariant/rundeepvariant      | 1.9.0       | 1.10.0      |
| deepvariant/vcfstatsreport      | 1.9.0       | 1.10.0      |
| custom/addmostsevereconsequence | 1.1         | 1.2.0       |
| custom/addmostseverepli         | 1.1         | 1.2.0       |
| gfastats                        | 1.3.10      |  1.3.11     |
| longphase                       | 2.0         |  2.0.1      |
| methbat/profile                 | 0.16.1      |  0.17.0     |
| samtools/faidx                  | 1.22.1      |  1.23.1     |
| samtools/fastq                  | 1.22.1      |  1.23.1     |
| samtools/import                 | 1.22.1      |  1.23.1     |
| samtools/index                  | 1.22.1      |  1.23.1     |
| samtools/merge                  | 1.22.1      |  1.23.1     |
| samtools/sort                   | 1.22.1      |  1.23.1     |
| samtools/view                   | 1.22.1      |  1.23.1     |
| severus                         | 1.6         |  1.7        |
| strdrust                        | 0.11.4      |  0.16.0     |
| csvtk/concat                    |             |  0.31.0     |
| csvtk/mutate2                   |             |  0.31.0     |
| csvtk/sort                      |             |  0.31.0     |
| stranger                        | 0.10.0      |  0.10.2     |

> [!NOTE]
> Version has been updated if both old and new version information is present.
> Version has been added if just the new version information is present.
> Version has been removed if new version information isn't present.

## 0.11.0 - [2026-03-04]

### `Added`

- [#801](https://github.com/genomic-medicine-sweden/nallo/pull/801) - Added Sentieon DNAscope long-read SNV calling with joint calling via Sentieon GVCFTyper
- [#801](https://github.com/genomic-medicine-sweden/nallo/pull/801) - Added Dockerfile and build instructions for local module `DNASCOPE_LONGREAD`
- [#801](https://github.com/genomic-medicine-sweden/nallo/pull/801) - Added configuration options for Sentieon model bundle paths, sequencing technology, and sex-specific BED intervals
- [#888](https://github.com/genomic-medicine-sweden/nallo/pull/888) - Added parameters `--create_maf_track`, `--create_hificnv_maf_track` and `--create_sawfish_maf_track`
- [#888](https://github.com/genomic-medicine-sweden/nallo/pull/888) - Added output of Sawfish visualization tracks
- [#890](https://github.com/genomic-medicine-sweden/nallo/pull/890) - Added pre-commit hook to automatically generate parameters documentation
- [#899](https://github.com/genomic-medicine-sweden/nallo/pull/899) - Added nf-core module bcftools/fixploidy for forcing diploid GTs in sentieon SNV calling
- [#902](https://github.com/genomic-medicine-sweden/nallo/pull/902) - Added parameters for `--edit`, `--fraction` and `--alpha` options in `STRDROP_CALL`
- [#905](https://github.com/genomic-medicine-sweden/nallo/pull/905) - Added subworkflow `ANNOTATE_PARALOGS` with Paraphrase JSON annotation by Paraphrase

### `Changed`

- [#875](https://github.com/genomic-medicine-sweden/nallo/pull/875) - Run Sawfish with `--fast-cnv-mode` in CI tests
- [#887](https://github.com/genomic-medicine-sweden/nallo/pull/887) - Updated all pipeline testdata paths to same commit hash
- [#887](https://github.com/genomic-medicine-sweden/nallo/pull/887) - Updated nf-test to trigger all tests on changes to samplesheet files that include pipeline testdata paths
- [#892](https://github.com/genomic-medicine-sweden/nallo/pull/892) - Replaced local whatshap/haplotag module with nf-core module
- [#893](https://github.com/genomic-medicine-sweden/nallo/pull/893) - Updated join to remove duplicate emissions for strict syntax
- [#894](https://github.com/genomic-medicine-sweden/nallo/pull/894) - Updated nf-schema to 2.6.1 and minimum Nextflow version to 25.10.0 in order to run with strict syntax
- [#904](https://github.com/genomic-medicine-sweden/nallo/pull/904) - Updated gens/preparecovandbaf to 1.1.5
- [#899](https://github.com/genomic-medicine-sweden/nallo/pull/899) - Force diploid GTs for sentieon SNV calls
- [#909](https://github.com/genomic-medicine-sweden/nallo/pull/909) - Changed Sawfish `publishDir` directive to strict syntax
- [#913](https://github.com/genomic-medicine-sweden/nallo/pull/913) - Prep release 0.11.0
- [#917](https://github.com/genomic-medicine-sweden/nallo/pull/917) - Updated paraphase to 3.5.0

### `Removed`

- [#905](https://github.com/genomic-medicine-sweden/nallo/pull/905) - Removed local module `merge_json`
- [#905](https://github.com/genomic-medicine-sweden/nallo/pull/905) - Removed unused script `bin/split_bed_chunks.py`

### `Fixed`

- [#908](https://github.com/genomic-medicine-sweden/nallo/pull/908) - Unpublished VEP index that should not have been published

### Parameters

| Old parameter | New parameter                   |
| ------------- | ------------------------------- |
|               | `--extra_sawfish_options`       |
|               | `--sentieon_model_bundle`       |
|               | `--sentieon_tech`               |
|               | `--sentieon_male_haploid_bed`   |
|               | `--sentieon_male_diploid_bed`   |
|               | `--sentieon_female_diploid_bed` |
|               | `--create_maf_track`            |
|               | `--create_hificnv_maf_track`    |
|               | `--create_sawfish_maf_track`    |
|               | `--strdrop_fraction`            |
|               | `--strdrop_alpha`               |
|               | `--strdrop_edit`                |
|               | `--paraphrase_rules`            |
|               | `--paraphrase_output_format`    |
|               | `--paraphrase_skip_keys`        |
|               | `--paraphrase_genes`            |
|               | `--skip_annotate_paralogs`      |

> [!NOTE]
> Parameter has been updated if both old and new parameter information is present.
> Parameter has been added if just the new parameter information is present.
> Parameter has been removed if new parameter information isn't present.

### Module updates

| Tool                                | Old version | New version |
| ----------------------------------- | ----------- | ----------- |
| gens/preparecovandbaf               | 1.1.4       | 1.1.5       |
| sentieon/gvcftyper                  |             | 202503.02   |
| sentieon/dnascope-longread          |             | 1.5.2       |
| merge_json_sample_files_into_family | 1.0         |             |
| paraphrase                          |             | 0.2.0       |
| paraphase                           | 3.3.4       | 3.5.0       |
| samtools (paraphase)                | 1.22.1      | 1.23        |

> [!NOTE]
> Version has been updated if both old and new version information is present.
> Version has been added if just the new version information is present.
> Version has been removed if new version information isn't present.

## 0.10.2 - [2026-02-09]

### `Changed`

- [#885](https://github.com/genomic-medicine-sweden/nallo/pull/885) - Increased default memory requirements for `PREPARE_GENS_INPUTS:GATK4_DENOISEREADCOUNTS`

### `Fixed`

- [#885](https://github.com/genomic-medicine-sweden/nallo/pull/885) - Fixed non-contiguous chromosome blocks error in `CONCAT_SORT_GENS:BCFTOOLS_CONCAT`

## 0.10.1 - [2026-02-05]

### `Changed`

- [#881](https://github.com/genomic-medicine-sweden/nallo/pull/881) - Changed to separate inputs for female and male gens panel of normals

### Parameters

| Old parameter             | New parameter                    |
| ------------------------- | -------------------------------- |
| `--gens_panel_of_normals` | `--gens_panel_of_normals_female` |
| `--gens_panel_of_normals` | `--gens_panel_of_normals_male`   |

> [!NOTE]
> Parameter has been updated if both old and new parameter information is present.
> Parameter has been added if just the new parameter information is present.
> Parameter has been removed if new parameter information isn't present.

## 0.10.0 - [2026-02-04]

### `Added`

- [#807](https://github.com/genomic-medicine-sweden/nallo/pull/807) - Added new workflow for generating input data (coverage and B-allele frequencies, BAF) to Gens.

### `Changed`

- [#840](https://github.com/genomic-medicine-sweden/nallo/pull/840) - Updated version to 0.10.0dev
- [#847](https://github.com/genomic-medicine-sweden/nallo/pull/847) - Changed local whatshap/stats module to the nf-core module
- [#853](https://github.com/genomic-medicine-sweden/nallo/pull/853) - Changed local whatshap/phase module to the nf-core module
- [#857](https://github.com/genomic-medicine-sweden/nallo/pull/857) - Set `SOMALIER_PED_FAMILY` `publishDir` mode to match the rest of the pipeline processes
- [#866](https://github.com/genomic-medicine-sweden/nallo/pull/866) - Updated test data and test snapshots
- [#870](https://github.com/genomic-medicine-sweden/nallo/pull/870) - Fixed order of BAM files for whatshap phasing
- [#876](https://github.com/genomic-medicine-sweden/nallo/pull/876) - Prep for release 0.10.0

### `Removed`

- [#858](https://github.com/genomic-medicine-sweden/nallo/pull/858) - Removed validation for empty samplesheet, because it obfuscates other errors

### `Fixed`

- [#871](https://github.com/genomic-medicine-sweden/nallo/pull/871) Fixed MethBat region validation running even when methylation calling is skipped

### Parameters

| Old parameter | New parameter               |
| ------------- | --------------------------- |
|               | `--skip_prepare_gens_input` |
|               | `--gens_baf_positions`      |
|               | `--gens_panel_of_normals`   |
|               | `--gens_coverage_bins`      |

> [!NOTE]
> Parameter has been updated if both old and new parameter information is present.
> Parameter has been added if just the new parameter information is present.
> Parameter has been removed if new parameter information isn't present.

### Module updates

| Tool                    | Old version | New version |
| ----------------------- | ----------- | ----------- |
| gatk4/denoisereadcounts |             | 4.6.2.0     |
| gens/preparecovandbaf   |             | 1.4.0       |
| cat/cat                 |             | 2.8         |

> [!NOTE]
> Version has been updated if both old and new version information is present.
> Version has been added if just the new version information is present.
> Version has been removed if new version information isn't present.

## 0.9.2 - [2026-01-27]

### `Fixed`

- [#865](https://github.com/genomic-medicine-sweden/nallo/pull/865) - Added check that `methbat_regions` parameter is set when running methbat

## 0.9.1 - [2026-01-05]

### `Changed`

- [#848](https://github.com/genomic-medicine-sweden/nallo/pull/848) - Updated genmod to 3.10.2 to avoid KeyErrors in genmod compound

### Module updates

| Tool   | Old version | New version |
| ------ | ----------- | ----------- |
| genmod | 3.10.1      | 3.10.2      |

> [!NOTE]
> Version has been updated if both old and new version information is present.
> Version has been added if just the new version information is present.
> Version has been removed if new version information isn't present.

## 0.9.0 - [2025-12-19]

### `Added`

- [#800](https://github.com/genomic-medicine-sweden/nallo/pull/800) - Added co-phasing of SNVs and SVs for HiPhase and Longphase
- [#803](https://github.com/genomic-medicine-sweden/nallo/pull/803) - Added new subworkflow `CHROMOGRAPH` to generate chromograph plots of autozygosity
- [#803](https://github.com/genomic-medicine-sweden/nallo/pull/803) - Added new subworkflow `VCF_CONCAT_SORT` to concatenate and sort variants
- [#804](https://github.com/genomic-medicine-sweden/nallo/pull/804) - Added sambamba depth to `QC_ALIGNED_READS`
- [#804](https://github.com/genomic-medicine-sweden/nallo/pull/804) - Added separate region inputs for mosdepth and sambamba depth that both use `--qc_regions` as default
- [#819](https://github.com/genomic-medicine-sweden/nallo/pull/819) - Added new `CALL_METHYLATION_METHBAT` subworkflow for methylation analysis of pacbio data
- [#824](https://github.com/genomic-medicine-sweden/nallo/pull/824) - Added parameters for genmod compound penalty and threshold values
- [#831](https://github.com/genomic-medicine-sweden/nallo/pull/831) - Added strdrop in a new `ANNOTATE_REPEAT_EXPANSIONS` subworkflow

### `Changed`

- [#795](https://github.com/genomic-medicine-sweden/nallo/pull/795) - Updated version to 0.9.0dev
- [#800](https://github.com/genomic-medicine-sweden/nallo/pull/800) - Moved phasing subworkflow to run before annotation
- [#803](https://github.com/genomic-medicine-sweden/nallo/pull/803) - Updated testdata and tests with gnomad allele frequencies in SNV annotation
- [#804](https://github.com/genomic-medicine-sweden/nallo/pull/804) - Changed to only output d4-file from mosdepth when `--mosdepth_d4_output` is set, due to bugs in the d4-format
- [#813](https://github.com/genomic-medicine-sweden/nallo/pull/813) - Updated nf-core template to 3.5.1
- [#819](https://github.com/genomic-medicine-sweden/nallo/pull/819) - Renamed `METHYLATION` subworkflow to `CALL_METHYLATION_MODKIT` and changed output structure
- [#821](https://github.com/genomic-medicine-sweden/nallo/pull/821) - Updated README to fix mistakes after template merge
- [#822](https://github.com/genomic-medicine-sweden/nallo/pull/822) - Updated metromap and added .ai file
- [#826](https://github.com/genomic-medicine-sweden/nallo/pull/826) - Updated `HIPHASE` tests because of unstable snapshots
- [#827](https://github.com/genomic-medicine-sweden/nallo/pull/827) - Updated the chromograph implementation added in [#803](https://github.com/genomic-medicine-sweden/nallo/pull/803) to fix resume issues
- [#829](https://github.com/genomic-medicine-sweden/nallo/pull/829) - Updated all `Channel` to `channel`
- [#830](https://github.com/genomic-medicine-sweden/nallo/pull/830) - Updated implicit to explicit closure parameters
- [#831](https://github.com/genomic-medicine-sweden/nallo/pull/831) - Updated stranger and moved it to `ANNOTATE_REPEAT_EXPANSIONS`
- [#832](https://github.com/genomic-medicine-sweden/nallo/pull/832) - Updated citations and bibliography texts generation to work with topics channels
- [#838](https://github.com/genomic-medicine-sweden/nallo/pull/838) - Updated github nf-test action to add cleanup for singularity tests that pull docker containers

### `Removed`

- [#800](https://github.com/genomic-medicine-sweden/nallo/pull/800) - Removed output of phased variants without annotation
- [#812](https://github.com/genomic-medicine-sweden/nallo/pull/812) - Removed unnecessary flag vcf_stats_report in `DEEPVARIANT_RUNDEEPVARIANT`
- [#822](https://github.com/genomic-medicine-sweden/nallo/pull/822) - Removed .svgz version of metromap

### `Fixed`

- [#828](https://github.com/genomic-medicine-sweden/nallo/pull/828) - Fixed no samples found in samplesheet error overriding actual errors

### Parameters

| Old parameter                | New parameter                               |
| ---------------------------- | ------------------------------------------- |
|                              | `--skip_chromograph`                        |
|                              | `--bcftools_roh_af_tag`                     |
|                              | `--chromograph_af_tag`                      |
|                              | `--plot_chromograph_coverage`               |
|                              | `--plot_chromograph_autozygosity`           |
|                              | `--rhocallviz_af_tag`                       |
|                              | `--rhocallviz_min_af`                       |
|                              | `--rhocallviz_min_qual`                     |
|                              | `--tiddit_bin_size`                         |
|                              | `--genmod_compound_snv_penalty`             |
|                              | `--genmod_compound_snv_threshold`           |
|                              | `--genmod_compound_sv_penalty`              |
|                              | `--genmod_compound_sv_threshold`            |
|                              | `--genmod_compound_singleton_snv_penalty`   |
|                              | `--genmod_compound_singleton_snv_threshold` |
|                              | `--genmod_compound_singleton_sv_penalty`    |
|                              | `--genmod_compound_singleton_sv_threshold`  |
|                              | `--genmod_compound_trio_snv_penalty`        |
|                              | `--genmod_compound_trio_snv_threshold`      |
|                              | `--genmod_compound_trio_sv_penalty`         |
|                              | `--genmod_compound_trio_sv_threshold`       |
|                              | `--mosdepth_d4_output`                      |
|                              | `--mosdepth_regions`                        |
|                              | `--sambamba_regions`                        |
|                              | `--skip_sambamba_depth`                     |
| `--methylation_call_regions` | `--modkit_call_regions`                     |
| `--skip_methylation_pileups` | `--skip_methylation_calling`                |
|                              | `--methbat_male_label`                      |
|                              | `--methbat_female_label`                    |
|                              | `--run_methbat`                             |
|                              | `--run_modkit`                              |
|                              | `--extra_methbat_profile_options`           |
|                              | `--methbat_regions`                         |
|                              | `--strdrop_training_set_json`               |

> [!NOTE]
> Parameter has been updated if both old and new parameter information is present.
> Parameter has been added if just the new parameter information is present.
> Parameter has been removed if new parameter information isn't present.

### Module updates

| Tool                             | Old version | New version |
| -------------------------------- | ----------- | ----------- |
| chromograph                      |             | 1.3.1       |
| bcftools/concat                  | 1.22        | 1.21        |
| bcftools/roh                     |             | 1.22        |
| rhocall/viz                      |             | 0.5.1       |
| tiddit                           |             | 3.9.3       |
| methbat/profile                  |             | 0.16.1      |
| pbcpgtools/alignedbamtocpgscores |             | 3.0.0       |
| strdrop                          |             | 0.3.1       |
| stranger                         | 0.9.5       | 0.10.0      |
| trgt                             | 4.0.0       | 5.0.0       |

> [!NOTE]
> Version has been updated if both old and new version information is present.
> Version has been added if just the new version information is present.
> Version has been removed if new version information isn't present.

## 0.8.1 - [2025-10-31]

#### `Changed`

- [#796](https://github.com/genomic-medicine-sweden/nallo/pull/796) - Updated SV-calling parameters description examples to include sawfish

### `Fixed`

- [#796](https://github.com/genomic-medicine-sweden/nallo/pull/796) - Fixed sorting of phase blocks GTF file (backported from 0.7.1)

## 0.8.0 - [2025-10-28]

### `Added`

- [#654](https://github.com/genomic-medicine-sweden/nallo/pull/654) - Added `SPLIT_BED_CHUNKS` to `BEDTOOLS_SPLIT` in the `SCATTER_GENOME` workflow
- [#671](https://github.com/genomic-medicine-sweden/nallo/pull/671) - Added a test without `--filter_variants_hgnc_ids`
- [#691](https://github.com/genomic-medicine-sweden/nallo/pull/691) - Added samplesheet validation requiring at least one sample, and require each row to be unique
- [#692](https://github.com/genomic-medicine-sweden/nallo/pull/692) - Added the capability to run the pipeline in `-stub` mode
- [#705](https://github.com/genomic-medicine-sweden/nallo/pull/705) - Add stub pipeline test for `cadd_prescored_indels` and `cadd_resources` with mock resources
- [#706](https://github.com/genomic-medicine-sweden/nallo/pull/706) - Added a logo to `README.md`
- [#707](https://github.com/genomic-medicine-sweden/nallo/pull/707) - Added a clean up step to the nf-test CI
- [#709](https://github.com/genomic-medicine-sweden/nallo/pull/709) - Added nf-test for `ANNOTATE_CADD`
- [#713](https://github.com/genomic-medicine-sweden/nallo/pull/713) - Added nfcore module yak/counts
- [#718](https://github.com/genomic-medicine-sweden/nallo/pull/718) - Added a find-tests action to find all nf-tests to be run during CI
- [#726](https://github.com/genomic-medicine-sweden/nallo/pull/726) - Added new parameters for finer-grained control over analysis regions
- [#727](https://github.com/genomic-medicine-sweden/nallo/pull/727) - Added a stub test with mock uncompressed VEP cache
- [#736](https://github.com/genomic-medicine-sweden/nallo/pull/736) - Added a new `pre_vep_snv_filter_expression` parameter in order to filter variants during the annotation
- [#737](https://github.com/genomic-medicine-sweden/nallo/pull/737) - Added nf-test for `PREPARE_REFERENCES`
- [#738](https://github.com/genomic-medicine-sweden/nallo/pull/738) - Added nf-test for `QC_ALIGNED_READS`
- [#739](https://github.com/genomic-medicine-sweden/nallo/pull/739) - Added nf-test for `CONVERT_INPUT_FILES`
- [#740](https://github.com/genomic-medicine-sweden/nallo/pull/740) - Added a check/early fail if trying to split the SNV calling into too many parallel processes
- [#743](https://github.com/genomic-medicine-sweden/nallo/pull/743) - Added warnings about restrictive PacBio licenses, even when running a PacBio preset
- [#745](https://github.com/genomic-medicine-sweden/nallo/pull/745) - Added relationships to sample meta
- [#745](https://github.com/genomic-medicine-sweden/nallo/pull/745) - Added samplesheet validations for parents requiring known and correct sex
- [#746](https://github.com/genomic-medicine-sweden/nallo/pull/746) - Added nf-test for `GENOME_ASSEMBLY`
- [#746](https://github.com/genomic-medicine-sweden/nallo/pull/746) - Added samplesheet validation requiring unique sample names across all families
- [#746](https://github.com/genomic-medicine-sweden/nallo/pull/746) - Added samplesheet validation requiring parents to exist in family
- [#748](https://github.com/genomic-medicine-sweden/nallo/pull/748) - Added stub tests for skipping alignment and genome assembly
- [#758](https://github.com/genomic-medicine-sweden/nallo/pull/758) - Added new `QC_SNVS`, `GVCF_GLNEXUS_NORM_VARIANTS` and `VCF_CONCAT_NORM_VARIANTS` subworkflows by splitting up `CALL_SNVS`
- [#766](https://github.com/genomic-medicine-sweden/nallo/pull/766) - Added bigWig output to methylation subworkflow.
- [#768](https://github.com/genomic-medicine-sweden/nallo/pull/768) - Added new SV caller Sawfish
- [#781](https://github.com/genomic-medicine-sweden/nallo/pull/781) - Added a stub test where sample and family ID is the same

### `Changed`

- [#654](https://github.com/genomic-medicine-sweden/nallo/pull/654) - Changed `SPLIT_BED_CHUNKS` to `BEDTOOLS_SPLIT` in the `SCATTER_GENOME` workflow
- [#656](https://github.com/genomic-medicine-sweden/nallo/pull/656) - Updated version to 0.7.0dev
- [#671](https://github.com/genomic-medicine-sweden/nallo/pull/671) - Updated genmod to 3.10.1
- [#671](https://github.com/genomic-medicine-sweden/nallo/pull/671) - Changed filtering from after ranking variants to between annotation and ranking. This ensures the correct `most_severe_consequence` and `most_severe_pli` are added to the filtered (clinical) and unfiltered (research) variants
- [#671](https://github.com/genomic-medicine-sweden/nallo/pull/671) - Changed the unfiltered and filtered output files to `_research` and `_clinical`
- [#671](https://github.com/genomic-medicine-sweden/nallo/pull/671) - Changed to publish all family level SVs from a single final process
- [#672](https://github.com/genomic-medicine-sweden/nallo/pull/672) - Changed bcftools stats to run on unannotated variants instead of annotated (and ranked) variants
- [#672](https://github.com/genomic-medicine-sweden/nallo/pull/672) - Changed the output directory of bcftools stats to `qc/bcftools_stats`
- [#672](https://github.com/genomic-medicine-sweden/nallo/pull/672) - Changed the SNV outputs per sample to unannotated calls, matching the behavior of SVs
- [#677](https://github.com/genomic-medicine-sweden/nallo/pull/677) - Changed `echtvar_snv_databases` from required to an optional parameter
- [#678](https://github.com/genomic-medicine-sweden/nallo/pull/678) - Updated modules
- [#680](https://github.com/genomic-medicine-sweden/nallo/pull/680) - Updated more modules
- [#685](https://github.com/genomic-medicine-sweden/nallo/pull/685) - Updated patch for VEP missed in [#680](https://github.com/genomic-medicine-sweden/nallo/pull/680)
- [#703](https://github.com/genomic-medicine-sweden/nallo/pull/703) - Updated `SNV_ANNOTATION` test `meta.id` field to mitigate presumable bug in nf-test
- [#704](https://github.com/genomic-medicine-sweden/nallo/pull/704) - Simplified HiPhase saveAs logic
- [#708](https://github.com/genomic-medicine-sweden/nallo/pull/708) - Refactored repeat annotation
- [#707](https://github.com/genomic-medicine-sweden/nallo/pull/707) - Updated DeepVariant to 1.9.0
- [#712](https://github.com/genomic-medicine-sweden/nallo/pull/712) - Bump version to 0.8.0dev
- [#717](https://github.com/genomic-medicine-sweden/nallo/pull/717) - Use family ID in `RankScore` repeat annotation
- [#718](https://github.com/genomic-medicine-sweden/nallo/pull/718) - Updated nf-core template to v3.3.1
- [#721](https://github.com/genomic-medicine-sweden/nallo/pull/721) - Updated `samplesheet_multisample_bam` with HG004 to complete a trio, and added a second family to `samplesheet_multisample_ont_bam` in order to perform more comprehensive testing
- [#723](https://github.com/genomic-medicine-sweden/nallo/pull/723) - Refactored SV-calling for more flexiblity when choosing callers
- [#723](https://github.com/genomic-medicine-sweden/nallo/pull/723) - Changed default SV-caller from Severus to Sniffles and HiFiCNV
- [#724](https://github.com/genomic-medicine-sweden/nallo/pull/724) - Changed the inputs for the FASTQ conversion for the assembly subworkflow to use split BAM files instead of input BAM files when suitable
- [#726](https://github.com/genomic-medicine-sweden/nallo/pull/726) - Changed cram output test from `samplesheet_multisample_bam` to `samplesheet_target_regions_null` (run on PR towards master), because of slow nf-test
- [#728](https://github.com/genomic-medicine-sweden/nallo/pull/728) - Changed to only run CRAM conversion for unphased reads when not phasing reads, since they are not published when phasing
- [#732](https://github.com/genomic-medicine-sweden/nallo/pull/732) - Updated logic associated with `validateSVCallingParameters()` to fix an issue added in [#723](https://github.com/genomic-medicine-sweden/nallo/pull/723)
- [#733](https://github.com/genomic-medicine-sweden/nallo/pull/733) - Reduced the disk space cleanup added to the CI in [#707](https://github.com/genomic-medicine-sweden/nallo/pull/707) to reduce the step time
- [#734](https://github.com/genomic-medicine-sweden/nallo/pull/734) - Renamed subworkflows for more consistent naming
- [#746](https://github.com/genomic-medicine-sweden/nallo/pull/746) - Renamed the `ASSEMBLY` subworkflow to `GENOME_ASSEMBLY`
- [#746](https://github.com/genomic-medicine-sweden/nallo/pull/746) - Changed the default hifiasm strategy to trio-binning whenever parental reads are available
- [#748](https://github.com/genomic-medicine-sweden/nallo/pull/748) - Improved pipeline test assertations and removed irrelevant pipeline tests from stub tests
- [#755](https://github.com/genomic-medicine-sweden/nallo/pull/755) - Updated nf-core template to v3.3.2
- [#758](https://github.com/genomic-medicine-sweden/nallo/pull/758) - Updated `ADD_FOUND_IN_TAG` to work with empty (.) INFO field
- [#758](https://github.com/genomic-medicine-sweden/nallo/pull/758) - Updated (internal) per sample DeepVariant calls to include FOUND_IN tag
- [#760](https://github.com/genomic-medicine-sweden/nallo/pull/760) - Updated the assembly documentation
- [#765](https://github.com/genomic-medicine-sweden/nallo/pull/765) - Updated paraphase to 3.3.4
- [#768](https://github.com/genomic-medicine-sweden/nallo/pull/768) - Changed `hificnv_*` parameters to `cnv_*` to reflect that they can be used for both HiFiCNV and Sawfish
- [#768](https://github.com/genomic-medicine-sweden/nallo/pull/768) - Clarified PacBio software licence warning. Changed to only warn instead of error for `--preset ONT_R10`.
- [#774](https://github.com/genomic-medicine-sweden/nallo/pull/774) - Changed local cramino module to nf-core cramino module
- [#779](https://github.com/genomic-medicine-sweden/nallo/pull/779) - Changed to always run samtools merge, even if there is only one input file
- [#780](https://github.com/genomic-medicine-sweden/nallo/pull/780) - Updated modkit/bedmethyltobigwig to release candidate version, otherwise crashing due to unsorted bed
- [#781](https://github.com/genomic-medicine-sweden/nallo/pull/781) - Changed bcftools reheader prefix in SV-calling workflow to remedy a mistake introduced in [#723](https://github.com/genomic-medicine-sweden/nallo/pull/723)
- [#784](https://github.com/genomic-medicine-sweden/nallo/pull/784) - Updated metro map
- [#785](https://github.com/genomic-medicine-sweden/nallo/pull/785) - Updated nf-core modules
- [#786](https://github.com/genomic-medicine-sweden/nallo/pull/786) - Changed local subworflow filter_variants to nf-core vcf_filter_bcftools_ensemblvep
- [#786](https://github.com/genomic-medicine-sweden/nallo/pull/786) - Changed `samplesheet_multisample_bam` test to include `filter_snvs_expression` and `filter_svs_expression`, and moved `filter_variants_hgnc_ids = null` to `samplesheet_multisample_ont_bam`
- [#787](https://github.com/genomic-medicine-sweden/nallo/pull/787) - Updated more modules
- [#787](https://github.com/genomic-medicine-sweden/nallo/pull/787) - Prep release 0.8.0
- [#789](https://github.com/genomic-medicine-sweden/nallo/pull/789) - Updated parameters.md, removed autoformatting which brakes the document
- [#791](https://github.com/genomic-medicine-sweden/nallo/pull/791) - Changed `YAK_COUNT` label back to `process_high`
- [#792](https://github.com/genomic-medicine-sweden/nallo/pull/792) - Changed `YAK_COUNT` label back to `process_high`, correctly

### `Removed`

- [#654](https://github.com/genomic-medicine-sweden/nallo/pull/654) - Removed local module `SPLIT_BED_CHUNKS`
- [#672](https://github.com/genomic-medicine-sweden/nallo/pull/672) - Removed `BCFTOOLS_PLUGINSPLIT`
- [#704](https://github.com/genomic-medicine-sweden/nallo/pull/704) - Removed HiPhase stats, blocks and summary files and sorting of variants
- [#713](https://github.com/genomic-medicine-sweden/nallo/pull/713) - Removed local yak module
- [#723](https://github.com/genomic-medicine-sweden/nallo/pull/723) - Removed the CNV calling subworkflow
- [#723](https://github.com/genomic-medicine-sweden/nallo/pull/723) - Removed sample-level SV outputs
- [#736](https://github.com/genomic-medicine-sweden/nallo/pull/736) - Removed bcftools filltags from the SNV annotation subworkflow that added an AC entry
- [#741](https://github.com/genomic-medicine-sweden/nallo/pull/741) - Removed bcftools filltags from the SNV calling subworkflow, that previosuly added an AC entry
- [#742](https://github.com/genomic-medicine-sweden/nallo/pull/742) - Removed local module bcftools fillfromfasta that is no longer used in the pipeline
- [#756](https://github.com/genomic-medicine-sweden/nallo/pull/756) - Removed unused components in subworkflows
- [#789](https://github.com/genomic-medicine-sweden/nallo/pull/789) - Removed autoformatting from parameters docs which broke the document

### `Fixed`

- [#671](https://github.com/genomic-medicine-sweden/nallo/pull/671) - Fixed chrM/MT mismatches in the variant ranking ([#499](https://github.com/genomic-medicine-sweden/nallo/issues/499))
- [#718](https://github.com/genomic-medicine-sweden/nallo/pull/718) - Fixed tests for `add_found_in_tag`, `call_cnvs`, `create_pedigree_file`, `create_samples_haplotypes_file`, `filter_variants` and `scatter_genome` that were not previously automatically tested in the CI.
- [#731](https://github.com/genomic-medicine-sweden/nallo/pull/731) - Fixed invalid example samplesheet in README
- [#748](https://github.com/genomic-medicine-sweden/nallo/pull/748) - Fixed improper `}` character appearing in aligned reads filename when phasing was disabled
- [#751](https://github.com/genomic-medicine-sweden/nallo/pull/751) - Fixed linting issue in `validatePacBioLicense`
- [#756](https://github.com/genomic-medicine-sweden/nallo/pull/756) - Fixed missing versions for `ADD_FOUND_IN_TAG`
- [#760](https://github.com/genomic-medicine-sweden/nallo/pull/760) - Fixed the preset documentation not taking into account ONT assembly that was added in 0.5.0
- [#765](https://github.com/genomic-medicine-sweden/nallo/pull/765) - Fixed missing samples/haplotypes in paraphase VCFs ([#764](https://github.com/genomic-medicine-sweden/nallo/issues/764))
- [#770](https://github.com/genomic-medicine-sweden/nallo/pull/770) - Fixed broken link for GRCh38 PAR file in docs
- [#775](https://github.com/genomic-medicine-sweden/nallo/pull/775) - Fixed docs for `hifiasm_preset` parameter
- [#779](https://github.com/genomic-medicine-sweden/nallo/pull/779) - Fixed input files with fewer reads than `--alignment_processes` causing silent fails ([#757](https://github.com/genomic-medicine-sweden/nallo/issues/757))
- [#782](https://github.com/genomic-medicine-sweden/nallo/pull/782) - Fixed `null` in SNV filename when running with `--skip_snv_annotation --skip_rank_variants`
- [#788](https://github.com/genomic-medicine-sweden/nallo/pull/788) - Fix nf-core pipelines download not working in newer versions (3.4.1+)

### Parameters

| Old parameter                | New parameter                               |
| ---------------------------- | ------------------------------------------- |
| `--sv_caller`                | `--sv_callers`                              |
|                              | `--sv_callers_to_run`                       |
|                              | `--sv_callers_to_merge`                     |
|                              | `--sv_callers_merge_priority`               |
|                              | `--methylation_call_regions`                |
|                              | `--snv_call_regions`                        |
|                              | `--sv_call_regions`                         |
|                              | `--qc_regions`                              |
|                              | `--pre_vep_snv_filter_expression`           |
|                              | `--extra_yak_options`                       |
| `--hificnv_excluded_regions` | `--cnv_excluded_regions`                    |
| `--hificnv_expected_xx_cn`   | `--cnv_expected_xx_cn`                      |
| `--hificnv_expected_xy_cn`   | `--cnv_expected_xy_cn`                      |
|                              | `--force_sawfish_joint_call_single_samples` |

> [!NOTE]
> Parameter has been updated if both old and new parameter information is present.
> Parameter has been added if just the new parameter information is present.
> Parameter has been removed if new parameter information isn't present.

### Module updates

| Tool                     | Old version | New version |
| ------------------------ | ----------- | ----------- |
| bedtools/split           |             | 2.31.1      |
| severus                  | 1.3         | 1.6         |
| strdust                  | 0.11.1      | 0.11.4      |
| hifiasm                  | 0.24.0      | 0.25.0      |
| echtvar/anno             | 0.2.0       | 0.2.2       |
| genmod                   | 3.9         | 3.10.1      |
| gunzip                   | 1.1         | 1.13        |
| tabix                    | 1.2         | 1.21        |
| multiqc                  | 1.25.1      | 1.28        |
| bcftools/annotate        | 1.2         | 1.22        |
| bcftools/concat          | 1.2         | 1.22        |
| bcftools/index           | 1.2         | 1.22        |
| bcftools/merge           | 1.2         | 1.22        |
| bcftools/norm            | 1.2         | 1.22        |
| bcftools/query           | 1.2         | 1.22        |
| bcftools/reheader        | 1.2         | 1.22        |
| bcftools/sort            | 1.2         | 1.22        |
| bcftools/stats           | 1.2         | 1.22        |
| bcftools/view            | 1.2         | 1.22        |
| samtools/convert         | 1.2         | 1.22.1      |
| samtools/faidx           | 1.2         | 1.22.1      |
| samtools/fastq           | 1.2         | 1.22.1      |
| samtools/import          | 1.2         | 1.22.1      |
| samtools/index           | 1.2         | 1.22.1      |
| samtools/merge           | 1.2         | 1.22.1      |
| samtools/sort            | 1.2         | 1.22.1      |
| samtools/view            | 1.2         | 1.22.1      |
| ensemblvep/filtervep     | 113         | 115.2       |
| minimap2                 | 2.28        | 2.29        |
| deepvariant              | 1.8.0       | 1.9.0       |
| paraphase                | 3.2.1       | 3.3.4       |
| longphase/haplotag       | 1.7.3       | 2.0         |
| longphase/phase          | 1.7.3       | 2.0         |
| minimap2 (paraphase)     | 2.29        | 2.30        |
| multiqc                  | 1.28        | 1.31        |
| samtools (paraphase)     | 1.21        | 1.22.1      |
| cramino                  | 0.14.5      | 1.1.0       |
| modkit/bedmethyltobigwig |             | 0.5.1-rc1   |
| sawfish/discover         |             | 2.2         |
| sawfish/jointcall        |             | 2.2         |
| trgt/merge               | 3.0.0       | 4.0.0       |
| trgt/genotype            | 3.0.0       | 4.0.0       |
| whatshap/haplotag        | 2.3         | 2.8         |
| whatshap/phase           | 2.3         | 2.8         |
| whatshap/stats           | 2.3         | 2.8         |

> [!NOTE]
> Version has been updated if both old and new version information is present.
> Version has been added if just the new version information is present.
> Version has been removed if new version information isn't present.

## 0.7.2 - [2025-10-31]

### `Fixed`

- [#796](https://github.com/genomic-medicine-sweden/nallo/pull/796) - Fixed sorting of phase blocks GTF file

## 0.7.1 - [2025-07-01]

### `Changed`

- [#714](https://github.com/genomic-medicine-sweden/nallo/pull/714) - Changed file ending restrictions on `echtvar_snv_databases` and `svdb_sv_databases` to allow for TSV, JSON and YAML formats in addition to CSV.

## 0.7.0 - [2025-06-23]

### `Changed`

- [#711](https://github.com/genomic-medicine-sweden/nallo/pull/711) - Updated Stranger and TRGT versions

### `Fixed`

- [#711](https://github.com/genomic-medicine-sweden/nallo/pull/711) - Fixed annotated repeats counting all motifs (not just pathogenic) towards the count that sets `STR_STATUS`, resulting in false positives

### Module updates

| Tool     | Old version | New version |
| -------- | ----------- | ----------- |
| trgt     | 1.2.0       | 3.0.0       |
| stranger | 0.9.4       | 0.9.5       |

## 0.6.5 - [2025-05-16]

### `Fixed`

- [#701](https://github.com/genomic-medicine-sweden/nallo/pull/701) - Fixed family VCF merging for single samples when using STRdust as repeat caller

## 0.6.4 - [2025-05-16]

### `Fixed`

- [#698](https://github.com/genomic-medicine-sweden/nallo/pull/698) - Fixed unstable `CALL_PARALOGS` test snapshots
- [#698](https://github.com/genomic-medicine-sweden/nallo/pull/698) - Fixed unstable `samplesheet_multisample_bam` test snapshots by sorting hiphase variants

## 0.6.3 - [2025-05-14]

### `Added`

- [#694](https://github.com/genomic-medicine-sweden/nallo/pull/694) - Added `CALL_PARALOGS` test to CI, missed in [#688](https://github.com/genomic-medicine-sweden/nallo/pull/688)

### `Fixed`

- [#694](https://github.com/genomic-medicine-sweden/nallo/pull/694) - Fixed bcftools norm not removing duplicate sites

## 0.6.2 - [2025-05-12]

### `Added`

- [#688](https://github.com/genomic-medicine-sweden/nallo/pull/688) - Added nf-test for `CALL_PARALOGS`

### `Changed`

- [#688](https://github.com/genomic-medicine-sweden/nallo/pull/688) - Changed the location of test samplesheets to `assets/` from `genomic-medicine-sweden/test-datasets` to make them more flexible to update,
- [#688](https://github.com/genomic-medicine-sweden/nallo/pull/688) - Updated test data and tests with an extra paraphase region, OR1D5 on chr17
- [#688](https://github.com/genomic-medicine-sweden/nallo/pull/688) - Changed samples in `assets/samplesheet_multisample_bam.csv` from HG002 to HG003 due to updates in test data

### `Fixed`

- [#688](https://github.com/genomic-medicine-sweden/nallo/pull/688) - Fixed paraphase VCF merging only containing variants from one region ([#683](https://github.com/genomic-medicine-sweden/nallo/issues/683))
- [#688](https://github.com/genomic-medicine-sweden/nallo/pull/688) - Fixed paraphase JSON merging only containing information from one sample ([#689](https://github.com/genomic-medicine-sweden/nallo/issues/689))

### `Removed`

- [#688](https://github.com/genomic-medicine-sweden/nallo/pull/688) - Removed per-sample merging in `CALL_PARALOGS`

## 0.6.1 - [2025-04-11]

### `Changed`

- [#657](https://github.com/genomic-medicine-sweden/nallo/pull/657) - Changed phase block output format from tsv to gtf
- [#676](https://github.com/genomic-medicine-sweden/nallorefs/pull/676) - Changed to `max_sv_size 999999999` in VEP config

### `Fixed`

- [#657](https://github.com/genomic-medicine-sweden/nallo/pull/657) - Fixed bug in whatshap stats in full-sized data ([#655](https://github.com/genomic-medicine-sweden/nallo/issues/655))
- [#676](https://github.com/genomic-medicine-sweden/nallorefs/pull/676) - Fixed pipeline failing due to variants ending up with no CSQ, since `max_sv_size` in VEP was too low ([#605](https://github.com/genomic-medicine-sweden/nallorefs/pull/605))

## 0.6.0 - [2025-04-09]

### `Added`

- [#601](https://github.com/genomic-medicine-sweden/nallo/pull/601) - Added stub to `BUILD_INTERVALS`
- [#601](https://github.com/genomic-medicine-sweden/nallo/pull/601) - Added stub to `SPLIT_BED_CHUNKS`
- [#606](https://github.com/genomic-medicine-sweden/nallo/pull/606) - Added bgzip and tabix blocks.tsv from whatshap/stats
- [#609](https://github.com/genomic-medicine-sweden/nallo/pull/609) - Added runtime estimates to documentation
- [#611](https://github.com/genomic-medicine-sweden/nallo/pull/611) - Added stub to `YAK`
- [#618](https://github.com/genomic-medicine-sweden/nallo/pull/618) - Added peddy (https://github.com/brentp/peddy)
- [#620](https://github.com/genomic-medicine-sweden/nallo/pull/620) - Added words to vscode spellchecker
- [#621](https://github.com/genomic-medicine-sweden/nallo/pull/621) - Added STRdust caller for short tandem repeat expansions
- [#621](https://github.com/genomic-medicine-sweden/nallo/pull/621) - Added `--str_caller` parameter
- [#638](https://github.com/genomic-medicine-sweden/nallo/pull/638) - Added feature to output alignments as CRAM using `--alignment_output_format` parameter
- [#646](https://github.com/genomic-medicine-sweden/nallo/pull/646) - Added link to [genomic-medicine-sweden/nallorefs](https://github.com/genomic-medicine-sweden/nallorefs) in documentation

### `Changed`

- [#591](https://github.com/genomic-medicine-sweden/nallo/pull/591) - Updated version to 0.6.0dev
- [#592](https://github.com/genomic-medicine-sweden/nallo/pull/592) - Updated local and nf-core modules to fix Nextflow language server issues
- [#593](https://github.com/genomic-medicine-sweden/nallo/pull/593) - Updated local subworkflow to fix Nextflow language server issues
- [#603](https://github.com/genomic-medicine-sweden/nallo/pull/603) - Updated the samtools/fastq module to add stub
- [#604](https://github.com/genomic-medicine-sweden/nallo/pull/604) - Changed all `.join()` to include `failOnMismatch:true, failOnDuplicate:true` where possible
- [#611](https://github.com/genomic-medicine-sweden/nallo/pull/611) - Updated splitubam module to fix stubs
- [#619](https://github.com/genomic-medicine-sweden/nallo/pull/619) - Updated gfastats to fix Nextflow language server issues
- [#621](https://github.com/genomic-medicine-sweden/nallo/pull/621) - Renamed parameter `--trgt_repeats` to `--str_bed`.
- [#621](https://github.com/genomic-medicine-sweden/nallo/pull/621) - Updated preset `ONT_R10` to enable repeat expansion calling by default.
- [#621](https://github.com/genomic-medicine-sweden/nallo/pull/621) - Changed repeat annotation workflow to run by default if and only if repeat expansions were called with TRGT.
- [#640](https://github.com/genomic-medicine-sweden/nallo/pull/640) - Updated nf-test paths that were broken by [#626](https://github.com/genomic-medicine-sweden/nallo/pull/626)
- [#645](https://github.com/genomic-medicine-sweden/nallo/pull/645) - Updated metro map with peddy and STRdust
- [#647](https://github.com/genomic-medicine-sweden/nallo/pull/647) - Updated version to 0.6.0

### `Removed`

- [#620](https://github.com/genomic-medicine-sweden/nallo/pull/620) - Removed args from local modules that doesn't use it
- [#625](https://github.com/genomic-medicine-sweden/nallo/pull/625) - Removed last `.first()` from versions, that resulted in a warning displayed when running the pipeline
- [#632](https://github.com/genomic-medicine-sweden/nallo/pull/632) - Removed most of `docs/index.md` to avoid duplication with `README.md`

### `Fixed`

- [#595](https://github.com/genomic-medicine-sweden/nallo/pull/595) - Fixed unstable assembly outputs when there's multiple input files per sample
- [#620](https://github.com/genomic-medicine-sweden/nallo/pull/620) - Fixed spelling mistakes
- [#626](https://github.com/genomic-medicine-sweden/nallo/pull/626) - Fixed pipeline lint `local_component_structure` warnings
- [#637](https://github.com/genomic-medicine-sweden/nallo/pull/637) - Fixed test without target regions not triggering on PRs to the master branch
- [#639](https://github.com/genomic-medicine-sweden/nallo/pull/639) - Fixed `groupTuple` bottleneck in `ALIGN_ASSEMBLIES`
- [#644](https://github.com/genomic-medicine-sweden/nallo/pull/644) - Fixed FastQC ignoring memory parameter
- [#653](https://github.com/genomic-medicine-sweden/nallo/pull/653) - Fixed merge mistakes when squashing release 0.5.0
- [#754](https://github.com/genomic-medicine-sweden/nallo/pull/754) - Fixed missing file in .prettierignore

### Parameters

| Old parameter    | New parameter               |
| ---------------- | --------------------------- |
|                  | `--str_caller`              |
| `--trgt_repeats` | `--str_bed`                 |
|                  | `--skip_peddy`              |
|                  | `--peddy_sites`             |
|                  | `--alignment_output_format` |

> [!NOTE]
> Parameter has been updated if both old and new parameter information is present.
> Parameter has been added if just the new parameter information is present.
> Parameter has been removed if new parameter information isn't present.

### Module updates

| Tool                        | Old version | New version |
| --------------------------- | ----------- | ----------- |
| gfastats                    | 1.3.6       | 1.3.10      |
| add_most_severe_consequence | 1.0         | 1.1         |
| add_most_severe_pli         | 1.0         | 1.1         |
| peddy                       |             | 0.4.8       |
| strdust                     |             | 0.11.1      |

> [!NOTE]
> Version has been updated if both old and new version information is present.
> Version has been added if just the new version information is present.
> Version has been removed if new version information isn't present.

## 0.5.2 - [2025-03-27]

### `Fixed`

[#634](https://github.com/genomic-medicine-sweden/nallo/pull/634) - Fixed SVDB process error when sample and family_id was named the same ([#633](https://github.com/genomic-medicine-sweden/nallo/issues/633))

## 0.5.1 - [2025-03-10]

### `Fixed`

[#607](https://github.com/genomic-medicine-sweden/nallo/pull/607) - Fixed repeat annotation not working with multiple individuals per family ([#562](https://github.com/genomic-medicine-sweden/nallo/issues/562))

### Module updates

| Tool     | Old version | New version |
| -------- | ----------- | ----------- |
| stranger | 0.9.2       | 0.9.4       |

> [!NOTE]
> Version has been updated if both old and new version information is present.
> Version has been added if just the new version information is present.
> Version has been removed if new version information isn't present.

## 0.5.0 - [2025-03-03]

### `Added`

- [#549](https://github.com/genomic-medicine-sweden/nallo/pull/549) - Added merging of paraphase JSON and VCF files into family files
- [#516](https://github.com/genomic-medicine-sweden/nallo/pull/516) - Added beta support for ONT R10 assembly
- [#531](https://github.com/genomic-medicine-sweden/nallo/pull/531) - Added missing credits to the README
- [#537](https://github.com/genomic-medicine-sweden/nallo/pull/537) - Added per-base depth output in d4 format from mosdepth
- [#542](https://github.com/genomic-medicine-sweden/nallo/pull/542) - Added a hidden parameter `--publish_unannotated_family_svs`
- [#544](https://github.com/genomic-medicine-sweden/nallo/pull/544) - Added `--skip_sv_calling` parameter to skip sv_calling subworkflow
- [#574](https://github.com/genomic-medicine-sweden/nallo/pull/574) - Added contributors to `nextflow.config`
- [#578](https://github.com/genomic-medicine-sweden/nallo/pull/578) - Added back help texts, fixing lint warning

### `Changed`

- [#532](https://github.com/genomic-medicine-sweden/nallo/pull/532) - Updated template to nf-core/tools version 3.1.1
- [#533](https://github.com/genomic-medicine-sweden/nallo/pull/533) - Updated the fastqc module
- [#535](https://github.com/genomic-medicine-sweden/nallo/pull/535) - Updated DeepVariant to 1.8.0 for SPRQ compatibility
- [#536](https://github.com/genomic-medicine-sweden/nallo/pull/536) - Downgraded Sniffles from 2.0.7 to 1.0.12 due to missing calls
- [#541](https://github.com/genomic-medicine-sweden/nallo/pull/541) - Updated template to nf-core/tools version 3.1.2
- [#542](https://github.com/genomic-medicine-sweden/nallo/pull/542) - Changed to always use all SV callers, but only take variants from one of them forward, set by `--sv_caller`
- [#545](https://github.com/genomic-medicine-sweden/nallo/pull/545) - Changed CI to use `latest-stable` version of Nextflow instead of `latest-everything`
- [#556](https://github.com/genomic-medicine-sweden/nallo/pull/556) - Changed family-level SNVs naming to `snvs` from `snv`, matching sample-level and other variants
- [#557](https://github.com/genomic-medicine-sweden/nallo/pull/557) - Updated Severus to version 1.3
- [#558](https://github.com/genomic-medicine-sweden/nallo/pull/558) - Changed VEP to single-threaded by default, because of https://github.com/Ensembl/ensembl-vep/issues/1759
- [#560](https://github.com/genomic-medicine-sweden/nallo/pull/560) - Updated template to nf-core/tools version 3.2.0
- [#566](https://github.com/genomic-medicine-sweden/nallo/pull/566) - Replaced dipcall with `ALIGN_ASSEMBLIES`, mostly mimicking the alignment part of dipcall, while omitting the variant calling. Updated docs and output files.
- [#572](https://github.com/genomic-medicine-sweden/nallo/pull/572) - Changed `CALL_SVS` to sort sniffles1 variants, which could be unsorted by default
- [#573](https://github.com/genomic-medicine-sweden/nallo/pull/573) - Updated metro-map to reflect changes to sniffles and dipcall
- [#576](https://github.com/genomic-medicine-sweden/nallo/pull/576) - Merged master back to dev
- [#577](https://github.com/genomic-medicine-sweden/nallo/pull/577) - Updated `docs/index.md` to match `README.md`
- [#580](https://github.com/genomic-medicine-sweden/nallo/pull/580) - Changed `CLEAN_SNIFFLES` to fix sniffles1 header and DUP/INV end position
- [#583](https://github.com/genomic-medicine-sweden/nallo/pull/583) - Merged master back to dev
- [#585](https://github.com/genomic-medicine-sweden/nallo/pull/585) - Updated version to 0.5.0

### `Removed`

- [#533](https://github.com/genomic-medicine-sweden/nallo/pull/533) - Removed local module echtvar encode, not used anymore
- [#577](https://github.com/genomic-medicine-sweden/nallo/pull/577) - Removed dipcall references missed in [#566](https://github.com/genomic-medicine-sweden/nallo/pull/566).
- [#578](https://github.com/genomic-medicine-sweden/nallo/pull/578) - Removed igenomes code

### `Fixed`

- [#533](https://github.com/genomic-medicine-sweden/nallo/pull/533) - Fixed some Nextflow language server issues
- [#546](https://github.com/genomic-medicine-sweden/nallo/pull/546) - Fixed output filenames mismatches in documentation compared to pipeline
- [#556](https://github.com/genomic-medicine-sweden/nallo/pull/556) - Fixed an issue where the pipeline could not run with `--skip_snv_annotation`
- [#566](https://github.com/genomic-medicine-sweden/nallo/pull/566) - Fixed wrong minimap2 mapping preset for genome assemblies
- [#570](https://github.com/genomic-medicine-sweden/nallo/pull/570) - Fixed bug where filtering of SNVs was trying to run even if `--skip_snv_calling` was active
- [#578](https://github.com/genomic-medicine-sweden/nallo/pull/578) - Fixed warning about non-existing `params.genome` when running the pipeline
- [#580](https://github.com/genomic-medicine-sweden/nallo/pull/580) - Fixed missing nf-test triggers for changes that may affect the entire pipeline
- [#584](https://github.com/genomic-medicine-sweden/nallo/pull/584) - Fixed pipeline not validating that the samplesheet only contains one project correctly
- [#586](https://github.com/genomic-medicine-sweden/nallo/pull/586) - Fixed mistake in the usage docs where `--target_regions` was written as `--target_bed`

### Parameters

| Old parameter | New parameter                      |
| ------------- | ---------------------------------- |
|               | `--hifiasm_preset`                 |
|               | `--skip_sv_calling`                |
|               | `--publish_unannotated_family_svs` |

> [!NOTE]
> Parameter has been updated if both old and new parameter information is present.
> Parameter has been added if just the new parameter information is present.
> Parameter has been removed if new parameter information isn't present.

### Module updates

| Tool           | Old version | New version |
| -------------- | ----------- | ----------- |
| hifiasm        | 0.19.8      | 0.24.0      |
| deepvariant    | 1.6.1       | 1.8.0       |
| sniffles       | 2.0.7       | 1.0.12      |
| mosdepth       | 0.3.8       | 0.3.10      |
| paraphase      | 3.1.1       | 3.2.1       |
| bcftools merge |             | 1.20        |
| merge_json     |             | 1.0         |
| severus        | 1.1         | 1.3         |
| dipcall        | 0.3         |             |
| tagbam         |             | 0.1.0       |

> [!NOTE]
> Version has been updated if both old and new version information is present.
> Version has been added if just the new version information is present.
> Version has been removed if new version information isn't present.

## 0.4.1 - [2025-02-17]

### `Fixed`

- [#553](https://github.com/genomic-medicine-sweden/nallo/pull/553) - Fixed pipeline always requiring `--vep_cache` to run, and clarified documentation
- [#553](https://github.com/genomic-medicine-sweden/nallo/pull/553) - Fixed `process.shell` in `nextflow.config` causing CI runners to fail

## 0.4.0 - [2025-01-15]

### `Added`

- [#345](https://github.com/genomic-medicine-sweden/nallo/pull/345) - Added first version of a metro map
- [#346](https://github.com/genomic-medicine-sweden/nallo/pull/346) - Added nf-test to call_svs
- [#351](https://github.com/genomic-medicine-sweden/nallo/pull/351) - Added sample name to sniffles2 VCF
- [#352](https://github.com/genomic-medicine-sweden/nallo/pull/352) - Added (hidden) `params.extra_<tool>_options` for the test profile to modkit, vep, paraphase and hifiasm
- [#356](https://github.com/genomic-medicine-sweden/nallo/pull/356) - Added missing SNV and PED file to output documentation
- [#363](https://github.com/genomic-medicine-sweden/nallo/pull/363) - Added Zenodo link
- [#366](https://github.com/genomic-medicine-sweden/nallo/pull/366) - Added sorting of samples when creating PED files, so the output is always the same
- [#367](https://github.com/genomic-medicine-sweden/nallo/pull/367) - Added Severus as the default SV caller, together with a `--sv_caller` parameter to choose caller
- [#371](https://github.com/genomic-medicine-sweden/nallo/pull/371) - Added `FOUND_IN=caller` tags to SV output
- [#388](https://github.com/genomic-medicine-sweden/nallo/pull/388) - Added longphase as the default phaser
- [#388](https://github.com/genomic-medicine-sweden/nallo/pull/388) - Added single-sample tbi output to the short variant calling subworkflow
- [#393](https://github.com/genomic-medicine-sweden/nallo/pull/393) - Added a new `--minimap2_read_mapping_preset` parameter
- [#403](https://github.com/genomic-medicine-sweden/nallo/pull/403) - Added `FOUND_IN=hificnv` tags to CNV calling output
- [#408](https://github.com/genomic-medicine-sweden/nallo/pull/408) - Added a new subworkflow to annotate SVs
- [#417](https://github.com/genomic-medicine-sweden/nallo/pull/417) - Added `FOUND_IN=deepvariant` tags to SNV calling output
- [#418](https://github.com/genomic-medicine-sweden/nallo/pull/418) - Added a check for unique input filenames for each sample
- [#419](https://github.com/genomic-medicine-sweden/nallo/pull/419) - Added support for SV filtering using input BED file ([#348](https://github.com/genomic-medicine-sweden/nallo/issues/348))
- [#429](https://github.com/genomic-medicine-sweden/nallo/pull/429) - Added nf-test to CNV calling
- [#429](https://github.com/genomic-medicine-sweden/nallo/pull/429) - Added SVDB to merge CNV calling results
- [#430](https://github.com/genomic-medicine-sweden/nallo/pull/430) - Added a GitHub action to build and publish docs to GitHub Pages
- [#431](https://github.com/genomic-medicine-sweden/nallo/pull/431) - Added files needed to automatically build and publish docs to GitHub Pages
- [#435](https://github.com/genomic-medicine-sweden/nallo/pull/435) - Added nf-test to rank variants
- [#445](https://github.com/genomic-medicine-sweden/nallo/pull/445) - Added FOUND_IN tag and nf-test to rank variants
- [#446](https://github.com/genomic-medicine-sweden/nallo/pull/446) - Added the vcfstatsreport from DeepVariant to snv calling
- [#450](https://github.com/genomic-medicine-sweden/nallo/pull/450) - Added ranking of SVs (and CNVs)
- [#451](https://github.com/genomic-medicine-sweden/nallo/pull/451) - Added support for running methylation subworkflow without phasing
- [#451](https://github.com/genomic-medicine-sweden/nallo/pull/451) - Added nf-test to methylation
- [#491](https://github.com/genomic-medicine-sweden/nallo/pull/491) - Added a changelog reminder action
- [#496](https://github.com/genomic-medicine-sweden/nallo/pull/496) - Added a subworkflow to filter variants

### `Changed`

- [#344](https://github.com/genomic-medicine-sweden/nallo/pull/344) - Changed version to 0.4.0dev
- [#346](https://github.com/genomic-medicine-sweden/nallo/pull/346) - Renamed structural_variant_calling to call_svs
- [#351](https://github.com/genomic-medicine-sweden/nallo/pull/351) - Changed from using sniffles to bcftools to merge SV calls from multiple samples
- [#351](https://github.com/genomic-medicine-sweden/nallo/pull/351) - Renamed the structural variant output files and directories
- [#352](https://github.com/genomic-medicine-sweden/nallo/pull/352) - Changed fastq conversion to run only when the assembly workflow is active
- [#352](https://github.com/genomic-medicine-sweden/nallo/pull/352) - Changed FastQC to run on BAM files to remove concatenation of fastq files
- [#352](https://github.com/genomic-medicine-sweden/nallo/pull/352) - Changed FastQC from the main workflow to QC_ALIGNED_READS, updated output directories and documentation
- [#352](https://github.com/genomic-medicine-sweden/nallo/pull/352) - Combined `--skip_raw_read_qc` and `--skip_aligned_read_qc` parameters into `--skip_qc`
- [#355](https://github.com/genomic-medicine-sweden/nallo/pull/355) - Updated paraphase to compress and index VCFs within the module
- [#365](https://github.com/genomic-medicine-sweden/nallo/pull/365) - Changed CI to only use nf-test for pipeline tests
- [#381](https://github.com/genomic-medicine-sweden/nallo/pull/381) - Updated CI nf-test version to 0.9.0
- [#382](https://github.com/genomic-medicine-sweden/nallo/pull/382) - Changed vep_plugin_files description in schema and docs
- [#388](https://github.com/genomic-medicine-sweden/nallo/pull/388) - Changed phasing output structure and naming, and updated docs
- [#393](https://github.com/genomic-medicine-sweden/nallo/pull/393) - Changed the default minimap2 preset for PacBio data from `map-hifi` to `lr:hqae`
- [#397](https://github.com/genomic-medicine-sweden/nallo/pull/397) - Changed `pipelines_testdata_base_path` to pin a specific commit
- [#402](https://github.com/genomic-medicine-sweden/nallo/pull/402) - Updated broken test profile link added in [#397](https://github.com/genomic-medicine-sweden/nallo/pull/397)
- [#403](https://github.com/genomic-medicine-sweden/nallo/pull/403) - Changed `ADD_FOUND_IN_TAG` process to allow input files to be named the same as output, fixed header line description and removed bcftools view versions in header
- [#403](https://github.com/genomic-medicine-sweden/nallo/pull/403) - Revert [#404](https://github.com/genomic-medicine-sweden/nallo/pull/404)
- [#404](https://github.com/genomic-medicine-sweden/nallo/pull/404) - Changed to only run nf-tests where files have changes compared to the base branch
- [#407](https://github.com/genomic-medicine-sweden/nallo/pull/407) - Changed echtvar example file in docs
- [#410](https://github.com/genomic-medicine-sweden/nallo/pull/410) - Updated genmod to version 3.8.3
- [#411](https://github.com/genomic-medicine-sweden/nallo/pull/411) - Updated longphase module to most recent version. ([#409](https://github.com/genomic-medicine-sweden/nallo/issues/409)).
- [#416](https://github.com/genomic-medicine-sweden/nallo/pull/416) - Updated WhatsHap to 2.3 and added the `--use-supplementary` flag to use supplementary reads for phasing by default. Changed modules to use biocontainers instead of custom containers. ([#296](https://github.com/genomic-medicine-sweden/nallo/issues/296))
- [#417](https://github.com/genomic-medicine-sweden/nallo/pull/417) - Updated SNV annotation tests to use correct configuration, and snapshot the md5sum, and summary of the variants
- [#418](https://github.com/genomic-medicine-sweden/nallo/pull/418) - Changed the default value of `--alignment_processes` from 1 to 8, meaning the pipeline will perform parallel alignment by default
- [#418](https://github.com/genomic-medicine-sweden/nallo/pull/418) - Changed the order of input files to samtools merge to be sorted on filename, avoiding unstable nf-test snapshots
- [#422](https://github.com/genomic-medicine-sweden/nallo/pull/422) - Updated nf-core/tools template to v3.0.1
- [#423](https://github.com/genomic-medicine-sweden/nallo/pull/423) - Updated metro map
- [#428](https://github.com/genomic-medicine-sweden/nallo/pull/428) - Changed from using bcftools to SVDB for SV merging
- [#429](https://github.com/genomic-medicine-sweden/nallo/pull/429) - Updated HiFiCNV to 1.0.0
- [#429](https://github.com/genomic-medicine-sweden/nallo/pull/429) - Refactored the CNV calling subworkflow
- [#429](https://github.com/genomic-medicine-sweden/nallo/pull/429) - Changed SV and CNV calling outputs, merging is now done per family
- [#431](https://github.com/genomic-medicine-sweden/nallo/pull/431) - Changed `CITATIONS.md` to `docs/CITATIONS.md`,
- [#433](https://github.com/genomic-medicine-sweden/nallo/pull/433) - Updated docs and README.
- [#434](https://github.com/genomic-medicine-sweden/nallo/pull/434) - Updated the SVDB merge module to fix unstable CALL_SVS tests
- [#435](https://github.com/genomic-medicine-sweden/nallo/pull/435) - Updated and refactored processes and workflows related to variant ranking
- [#438](https://github.com/genomic-medicine-sweden/nallo/pull/438) - Updated pipeline tests to use functions in nft-utils instead of checking hardcoded paths
- [#440](https://github.com/genomic-medicine-sweden/nallo/pull/440) - Updated hifiasm to 0.20 with new default parameters for telomeres and scaffolding ([#295](https://github.com/genomic-medicine-sweden/nallo/issues/295))
- [#441](https://github.com/genomic-medicine-sweden/nallo/pull/441) - Changed the minimap2 preset for hifi reads back to `map-hifi`
- [#443](https://github.com/genomic-medicine-sweden/nallo/pull/443) - Refactored reference channel assignments
- [#443](https://github.com/genomic-medicine-sweden/nallo/pull/443) - Updated schemas for `vep_plugin_files` and `snp_db`
- [#451](https://github.com/genomic-medicine-sweden/nallo/pull/451) - Simplified methylation subworkflow
- [#474](https://github.com/genomic-medicine-sweden/nallo/pull/474) - Updated VEP and CADD channels to fix bugs introduced in [#443](https://github.com/genomic-medicine-sweden/nallo/pull/443)
- [#479](https://github.com/genomic-medicine-sweden/nallo/pull/479) - Replaced bgzip tabix with bcftools sort in rank variants to fix [#457](https://github.com/genomic-medicine-sweden/nallo/issues/457)
- [#480](https://github.com/genomic-medicine-sweden/nallo/pull/480) - Updated ranking of SVs to work with multiple families per project
- [#484](https://github.com/genomic-medicine-sweden/nallo/pull/484) - Updated metro map and added SVG version
- [#485](https://github.com/genomic-medicine-sweden/nallo/pull/485) - Updated repeat expansion annotation to annotate per family instead of per sample
- [#486](https://github.com/genomic-medicine-sweden/nallo/pull/486) - Updated nf-core modules
- [#487](https://github.com/genomic-medicine-sweden/nallo/pull/487) - Changed CI tests to only run tests where changes have been made
- [#488](https://github.com/genomic-medicine-sweden/nallo/pull/488) - Changed naming of input parameters
- [#489](https://github.com/genomic-medicine-sweden/nallo/pull/489) - Updated nf-core template to 3.0.2
- [#493](https://github.com/genomic-medicine-sweden/nallo/pull/493) - Refactored `nallo.nf` to remove many nested ifs and easier to follow logic
- [#493](https://github.com/genomic-medicine-sweden/nallo/pull/493) - Updated rank_variants dependencies with sv_annotation
- [#498](https://github.com/genomic-medicine-sweden/nallo/pull/498) - Updated CI to fix CI failures after merge
- [#502](https://github.com/genomic-medicine-sweden/nallo/pull/502) - Changed to annotating and ranking SNVs per family instead of per project
- [#502](https://github.com/genomic-medicine-sweden/nallo/pull/502) - Changed output documentation and structure to match `sample` and `family` for all variants
- [#502](https://github.com/genomic-medicine-sweden/nallo/pull/502) - Changed the way of validating the samplesheet to remove outputting false errors with `ifEmpty`
- [#505](https://github.com/genomic-medicine-sweden/nallo/pull/505) - Updated TRGT to 1.2.0
- [#506](https://github.com/genomic-medicine-sweden/nallo/pull/506) - Updated documentation
- [#507](https://github.com/genomic-medicine-sweden/nallo/pull/507) - Changed the default value of `ch_hgnc_ids` to allow running without `--filter_variants_hgnc_ids` introduced in [#496](https://github.com/genomic-medicine-sweden/nallo/pull/443)
- [#509](https://github.com/genomic-medicine-sweden/nallo/pull/509) - Updated documentation to fix mistakes
- [#510](https://github.com/genomic-medicine-sweden/nallo/pull/510) - Changed the MultiQC methods description to update dynamically based on `ch_versions`
- [#512](https://github.com/genomic-medicine-sweden/nallo/pull/512) - Changed one `single_sample` to `sample` and one `multi_sample` to `family` output directories missed in [#502](https://github.com/genomic-medicine-sweden/nallo/pull/502)
- [#512](https://github.com/genomic-medicine-sweden/nallo/pull/512) - Changed all `*_snv_*` to `*_snvs_*` for published output files to match `snvs`, `cnvs`, `svs` and `repeats`.
- [#513](https://github.com/genomic-medicine-sweden/nallo/pull/513) - Updated CITATIONS.md link in README
- [#523](https://github.com/genomic-medicine-sweden/nallo/pull/523) - Updated to filter more than one family per run, missed in [#496](https://github.com/genomic-medicine-sweden/nallo/pull/496)

### `Removed`

- [#352](https://github.com/genomic-medicine-sweden/nallo/pull/352) - Removed the fqcrs module
- [#356](https://github.com/genomic-medicine-sweden/nallo/pull/356) - Removed filter_vep section from output documentation since it is not in the pipeline
- [#379](https://github.com/genomic-medicine-sweden/nallo/pull/379) - Removed VEP Plugins from testdata ([genomic-medicine-sweden/test-datasets#16](https://github.com/genomic-medicine-sweden/test-datasets/pull/16))
- [#388](https://github.com/genomic-medicine-sweden/nallo/pull/388) - Removed support for co-phasing SVs with HiPhase, as the officially supported caller (pbsv) is not in the pipeline
- [#412](https://github.com/genomic-medicine-sweden/nallo/pull/412) - Removed `bcftools/index`, as indexing is handled by other modules and no references remained. ([#377](https://github.com/genomic-medicine-sweden/nallo/issues/377))
- [#502](https://github.com/genomic-medicine-sweden/nallo/pull/502) - Removed support for automatically creating an echvar database with SNVs and INDELs
- [#502](https://github.com/genomic-medicine-sweden/nallo/pull/502) - Removed `contains_affected` logic from the snv-calling workflow, since this was previously changed to be checked before pipeline start

### `Fixed`

- [#370](https://github.com/genomic-medicine-sweden/nallo/pull/370) - Fixed unsorted variants in SNV outputs ([#362](https://github.com/genomic-medicine-sweden/nallo/issues/362))
- [#381](https://github.com/genomic-medicine-sweden/nallo/pull/381) - Fixed `--vep_cache` not working as expected with tar.gz cache downloaded from VEP, updated testdata in [genomic-medicine-sweden/test-datasets#17](https://github.com/genomic-medicine-sweden/test-datasets/pull/17)
- [#382](https://github.com/genomic-medicine-sweden/nallo/pull/382) - Fixed broken links and formatting in documentation
- [#393](https://github.com/genomic-medicine-sweden/nallo/pull/393) - Fixed minimap2 preset for ONT data being overwritten to `map-ont` when it should have been `lr:hq`, due to different settings in index and alignment processes [#392](https://github.com/genomic-medicine-sweden/nallo/issues/392)
- [#402](https://github.com/genomic-medicine-sweden/nallo/pull/402) - Fixed double sample names in HiFiCNV output
- [#438](https://github.com/genomic-medicine-sweden/nallo/pull/438) - Fixed missing/malformed software versions in `ADD_FOUND_IN_TAG`, `ADD_MOST_SEVERE_CSQ`, `ADD_MOST_SEVERE_PLI`, `SAMPLESHEET_PED`, `SOMALIER_PED` and `TRGT`
- [#444](https://github.com/genomic-medicine-sweden/nallo/pull/444) - Fixed genmod assigning wrong models on chromosome X when named `chrX` ([#343](https://github.com/genomic-medicine-sweden/nallo/issues/343))
- [#502](https://github.com/genomic-medicine-sweden/nallo/pull/502) - Fixed genmod only scoring compounds in one family [#501](https://github.com/genomic-medicine-sweden/nallo/issues/501)

### Parameters

| Old parameter                    | New parameter                     |
| -------------------------------- | --------------------------------- |
| `--skip_aligned_read_qc`         | `--skip_qc`                       |
| `--skip_raw_read_qc`             | `--skip_qc`                       |
|                                  | `--sv_caller`                     |
|                                  |  `--minimap2_read_mapping_preset` |
| `--genome`                       |                                   |
| `--igenomes_ignore`              |                                   |
| `--max_cpus`                     |                                   |
| `--max_memory`                   |                                   |
| `--max_time`                     |                                   |
| `--validationShowHiddenParams`   |                                   |
| `--validationSkipDuplicateCheck` |                                   |
| `--validationS3PathCheck`        |                                   |
| `--monochromeLogs`               | `--monochrome_logs`               |
|                                  | `--filter_variants_hgnc_ids`      |
|                                  | `--filter_snvs_expression`        |
|                                  | `--filter_svs_expression`         |
| `--skip_short_variant_calling`   | `--skip_snv_calling`              |
| `--skip_assembly_wf`             | `--skip_genome_assembly`          |
| `--skip_mapping_wf`              | `--skip_alignment`                |
| `--skip_methylation_wf`          | `--skip_methylation_pileups`      |
| `--skip_phasing_wf`              | `--skip_phasing`                  |
| `--variant_caller`               | `--snv_caller`                    |
| `--parallel_snv`                 | `--snv_calling_processes`         |
| `--cadd_prescored`               | `--cadd_prescored_indels`         |
| `--snp_db`                       | `--echtvar_snv_databases`         |
| `--variant_catalog`              | `--stranger_repeat_catalog`       |
| `--bed`                          | `--target_regions`                |
| `--hificnv_xy`                   | `--hificnv_expected_xy_cn`        |
| `--hificnv_xx`                   | `--hificnv_expected_xx_cn`        |
| `--hificnv_exclude`              | `--hificnv_excluded_regions`      |
| `--reduced_penetrance`           | `--genmod_reduced_penetrance`     |
| `--score_config_snv`             | `--genmod_score_config_snvs`      |
| `--score_config_sv`              | `--genmod_score_config_svs`       |
| `--parallel_alignments`          | `--alignment_processes`           |
| `--svdb_dbs`                     | `--svdb_sv_databases`             |

> [!NOTE]
> Parameter has been updated if both old and new parameter information is present.
> Parameter has been added if just the new parameter information is present.
> Parameter has been removed if new parameter information isn't present.

### Module updates

| Tool                  | Old version | New version |
| --------------------- | ----------- | ----------- |
| fqcrs                 | 0.1.0       |
| severus               |             | 1.1         |
| longphase             |             | 1.7.3       |
| genmod                | 3.8.2       | 3.9         |
| WhatsHap              | 2.2         | 2.3         |
| SVDB                  |             | 2.8.2       |
| hifiasm               | 0.19.8      | 0.20.0      |
| HiFiCNV               | 0.1.7       | 1.0.0       |
| samtools/faidx        | 1.2         | 1.21        |
| samtools/index        | 1.2         | 1.21        |
| samtools/merge        | 1.2         | 1.21        |
| stranger              | 0.9.1       | 0.9.2       |
| multiqc               | 1.21        | 1.25.1      |
| ensemblvep/filter_vep |             | 113         |
| TRGT                  | 0.4.0       | 1.2.0       |
| bcftools/merge        | 1.2         |             |

> [!NOTE]
> Version has been updated if both old and new version information is present.
> Version has been added if just the new version information is present.
> Version has been removed if new version information isn't present.

## 0.3.2 - [2024-09-20]

### `Fixed`

- [#396](https://github.com/genomic-medicine-sweden/nallo/pull/396) - Fixed the release test profile not working, by pinning the testdata used [#395](https://github.com/genomic-medicine-sweden/nallo/issues/395)

## 0.3.1 - [2024-09-11]

### `Fixed`

- [#359](https://github.com/genomic-medicine-sweden/nallo/pull/359) - Fixed single sample SNV VCFs containing variants from all samples, resulting in a large number of empty GT calls

## 0.3.0 - [2024-08-29]

### `Added`

- [#230](https://github.com/genomic-medicine-sweden/nallo/pull/230) - Added nf-test to the short variant calling workflow
- [#231](https://github.com/genomic-medicine-sweden/nallo/pull/231) - Added initial tests for ONT data
- [#234](https://github.com/genomic-medicine-sweden/nallo/pull/234) - Added a `--deepvariant_model_type` parameter to override the model type set by `--preset`
- [#239](https://github.com/genomic-medicine-sweden/nallo/pull/239) - Added initial nf-test to the pipeline
- [#243](https://github.com/genomic-medicine-sweden/nallo/pull/243) - Added nf-test to the short variant annotation workflow
- [#245](https://github.com/genomic-medicine-sweden/nallo/pull/245) - Added repeat annotation with Stranger
- [#252](https://github.com/genomic-medicine-sweden/nallo/pull/252) - Added a new `SCATTER_GENOME` subworkflow
- [#255](https://github.com/genomic-medicine-sweden/nallo/pull/255) - Added a new `RANK_VARIANTS` subworkflow to rank SNVs using genmod
- [#261](https://github.com/genomic-medicine-sweden/nallo/pull/261) - Added a `--skip_rank_variants` parameter to skip the rank_variants subworkflow
- [#264](https://github.com/genomic-medicine-sweden/nallo/pull/264) - Added a `project` column to the sampleheet
- [#266](https://github.com/genomic-medicine-sweden/nallo/pull/266) - Added CADD to dynamically calculate indel CADD-scores
- [#270](https://github.com/genomic-medicine-sweden/nallo/pull/270) - Added SNV phasing stats to MultiQC
- [#271](https://github.com/genomic-medicine-sweden/nallo/pull/271) - Added a `--skip_aligned_read_qc` parameter to skip the qc aligned reads subworkflow
- [#314](https://github.com/genomic-medicine-sweden/nallo/pull/314) - Added a `--vep_plugin_files` parameter to separate VEP plugins from cache
- [#320](https://github.com/genomic-medicine-sweden/nallo/pull/320) - Added complete citations to CITATIONS.md and MultiQC report

### `Changed`

- [#232](https://github.com/genomic-medicine-sweden/nallo/pull/232) - Changed to softer `--preset` requirements, non-supported subworkflows can now be explicitly enabled if necessary
- [#232](https://github.com/genomic-medicine-sweden/nallo/pull/232) - Changed `--skip_repeat_wf` to default to true for preset ONT_R10
- [#233](https://github.com/genomic-medicine-sweden/nallo/pull/233) - Changed the CNV calling workflow to allow calling using ONT data
- [#235](https://github.com/genomic-medicine-sweden/nallo/pull/235) - Changed the ONT_R10 preset to not allow phasing with HiPhase
- [#240](https://github.com/genomic-medicine-sweden/nallo/pull/240) - Reorganize processes in the snv annotation and short variant calling workflows
- [#240](https://github.com/genomic-medicine-sweden/nallo/pull/240) - GLNexus multisample output is now decomposed and normalized
- [#244](https://github.com/genomic-medicine-sweden/nallo/pull/244) - Updated VEP with more annotations
- [#245](https://github.com/genomic-medicine-sweden/nallo/pull/245) - Merged (multisample) repeats from TRGT is now output even if there's only one sample
- [#245](https://github.com/genomic-medicine-sweden/nallo/pull/245) - Split the repeat analysis workflow into one calling and one annotation workflow, `--skip_repeat_wf` becomes `--skip_repeat_calling` and `--skip_repeat_annotation`
- [#246](https://github.com/genomic-medicine-sweden/nallo/pull/246) - Renamed processes and light refactoring of the short variant calling workflow
- [#246](https://github.com/genomic-medicine-sweden/nallo/pull/246) - Use groupKey to remove bottleneck in the short variant calling workflow
- [#247](https://github.com/genomic-medicine-sweden/nallo/pull/247) - Updated nft-bam to 0.3.0 and added BAM reads to snapshot
- [#247](https://github.com/genomic-medicine-sweden/nallo/pull/247) - Changed minimap2 preset from `map-ont` to `lr:hq` for `--preset ONT_R10`
- [#250](https://github.com/genomic-medicine-sweden/nallo/pull/250) - Run mosdepth with `--fast-mode` and add to MultiQC report
- [#251](https://github.com/genomic-medicine-sweden/nallo/pull/251) - Switched from annotating single sample VCFs to annotating a multisample VCF, splitting the VCF per sample afterwards to keep outputs almost consistent
- [#256](https://github.com/genomic-medicine-sweden/nallo/pull/256) - Changed Stranger to annotate single-sample VCFs instead of a multi-sample VCF
- [#258](https://github.com/genomic-medicine-sweden/nallo/pull/258) - Updated test profile parameters to speed up tests
- [#260](https://github.com/genomic-medicine-sweden/nallo/pull/260) - Updated DeepVariant to 1.6.1 and htslib (tabix) to 1.20
- [#261](https://github.com/genomic-medicine-sweden/nallo/pull/261) - Changed SNV annotation to run in parallel
- [#261](https://github.com/genomic-medicine-sweden/nallo/pull/261) - Changed SNV output file names and directory structure
- [#262](https://github.com/genomic-medicine-sweden/nallo/pull/262) - Updated README
- [#264](https://github.com/genomic-medicine-sweden/nallo/pull/264) - Changed PED file creation from groovy script to process
- [#264](https://github.com/genomic-medicine-sweden/nallo/pull/264) - Changed all `multisample` filenames to `{project}` from samplesheet
- [#268](https://github.com/genomic-medicine-sweden/nallo/pull/268) - Only output unphased alignments when phasing is off
- [#268](https://github.com/genomic-medicine-sweden/nallo/pull/268) - Changed alignment output file names and directory structure
- [#270](https://github.com/genomic-medicine-sweden/nallo/pull/270) - Changed whatshap stats to always run, regardless of phasing software, and changed the output from `*.stats.tsv.gz` to `*.stats.tsv` to allow being picked up by MultiQC
- [#277](https://github.com/genomic-medicine-sweden/nallo/pull/277) - Allowed CNV calling as soon as SNV calling for a sample is finished
- [#278](https://github.com/genomic-medicine-sweden/nallo/pull/278) - Changed the SNV ranking to run in parallel per region
- [#300](https://github.com/genomic-medicine-sweden/nallo/pull/300) - Clarified and formatted nallo.nf
- [#304](https://github.com/genomic-medicine-sweden/nallo/pull/304) - Changed to treat (u)BAM as the primary input by skipping fastq conversion before aligning
- [#306](https://github.com/genomic-medicine-sweden/nallo/pull/306) - Updated echtvar version
- [#307](https://github.com/genomic-medicine-sweden/nallo/pull/307) - Changed somalier relate to also run per sample on sampes with unknown sex, removing the need to wait on all samples to finish aligment before starting variant calling
- [#307](https://github.com/genomic-medicine-sweden/nallo/pull/307) - Changed the removal of n_files from meta from bam_infer_sex to nallo.nf
- [#308](https://github.com/genomic-medicine-sweden/nallo/pull/308) - Updated nf-core modules, fixed warnings in local modules, added Dockerfile to fqcrs
- [#312](https://github.com/genomic-medicine-sweden/nallo/pull/312) - Changed echtvar encode database creation to use dynamic `${project}` from samplesheet
- [#313](https://github.com/genomic-medicine-sweden/nallo/pull/313) - Updated calling of variants in non-autosomal contigs for DeepVariant
- [#314](https://github.com/genomic-medicine-sweden/nallo/pull/314) - Changed VEP annotation added in #244 to not include SpliceAI
- [#317](https://github.com/genomic-medicine-sweden/nallo/pull/317) - Changed so that `--reduced_penetrance` and `--score_config_snv` is required by rank variants and not SNV annotation
- [#318](https://github.com/genomic-medicine-sweden/nallo/pull/318) - Updated docs and schema to clarify pipeline usage
- [#321](https://github.com/genomic-medicine-sweden/nallo/pull/321) - Changed the input to BUILD_INTERVALS to have `meta.id` when building intervals from reference
- [#323](https://github.com/genomic-medicine-sweden/nallo/pull/323) - Changed `parallel_alignment` to `parallel_alignments` in CI tests as well
- [#330](https://github.com/genomic-medicine-sweden/nallo/pull/330) - Updated README and version bump
- [#332](https://github.com/genomic-medicine-sweden/nallo/pull/332) - Changed the PED file input to genmod to include inferred sex from somalier
- [#333](https://github.com/genomic-medicine-sweden/nallo/pull/333) - Updated TRGT to 0.7.0 and added `meta.id` as output sample name

### `Removed`

- [#237](https://github.com/genomic-medicine-sweden/nallo/pull/237) - Removed the CONVERT_ONT_READNAMES module that was run before calling repeats with TRGT
- [#238](https://github.com/genomic-medicine-sweden/nallo/pull/238) - Removed the `--extra_gvcfs` parameter
- [#243](https://github.com/genomic-medicine-sweden/nallo/pull/243) - Removed VEP report from output files
- [#257](https://github.com/genomic-medicine-sweden/nallo/pull/257) - Removed obsolete TODO statements
- [#258](https://github.com/genomic-medicine-sweden/nallo/pull/258) - Removed VCF report from DeepVariant output
- [#264](https://github.com/genomic-medicine-sweden/nallo/pull/264) - Removed the option to provide extra SNF files to Sniffles with `--extra_snfs`
- [#305](https://github.com/genomic-medicine-sweden/nallo/pull/305) - Removed unused local module bcftools view regions
- [#319](https://github.com/genomic-medicine-sweden/nallo/pull/319) - Removed samtools reset before samtools fastq when converting BAM to FASTQ

### `Fixed`

- [#231](https://github.com/genomic-medicine-sweden/nallo/pull/231) - Fixed certain tags in input BAM files being transferred over to (re)aligned BAM
- [#252](https://github.com/genomic-medicine-sweden/nallo/pull/252) - Fixed duplicate SNVs in outputs when providing a BED-regions with overlapping regions
- [#267](https://github.com/genomic-medicine-sweden/nallo/pull/267) - Fixed warning where `MODKIT_PILEUP_HAPLOTYPES` would be defined more than once
- [#300](https://github.com/genomic-medicine-sweden/nallo/pull/300) - Fixed missing paraphase version
- [#427](https://github.com/genomic-medicine-sweden/nallo/pull/427) - Fixed duplicate RG tags in BAM files after mapping from uBAMs ([#426](https://github.com/genomic-medicine-sweden/nallo/issues/426)).

### Parameters

| Old parameter      | New parameter              |
| ------------------ | -------------------------- |
| `--skip_repeat_wf` | `--skip_repeat_calling`    |
| `--skip_repeat_wf` | `--skip_repeat_annotation` |
|                    | `--deepvariant_model_type` |
|                    | `--skip_rank_variants`     |
|                    | `--skip_aligned_read_qc`   |
|                    | `--cadd_resources`         |
|                    | `--cadd_prescored`         |
| `--split_fastq`    | `--parallel_alignments`    |
| `--extra_gvcfs`    |                            |
| `--extra_snfs`     |                            |
| `--dipcall_par`    | `--par_regions`            |
|                    | `--vep_plugin_files`       |

> [!NOTE]
> Parameter has been updated if both old and new parameter information is present.
> Parameter has been added if just the new parameter information is present.
> Parameter has been removed if new parameter information isn't present.

### Module updates

| Tool                        | Old version | New version |
| --------------------------- | ----------- | ----------- |
| deepvariant                 | 1.5.0       | 1.6.1       |
| tabix                       | 1.19.1      | 1.20        |
| echtvar                     | 0.1.7       | 0.2.0       |
| somalier                    | 0.2.15      | 0.2.18      |
| TRGT                        | 0.4.0       | 0.7.0       |
| cadd                        |             | 1.6.post1   |
| gawk                        |             | 5.3.0       |
| add_most_severe_consequence |             | v1.0        |
| add_most_severe_pli         |             | v1.0        |
| create_pedigree_file        |             | v1.0        |
| genmod                      |             | 3.8.2       |
| stranger                    |             | 0.9.1       |
| splitubam                   |             | 0.1.1       |
| fastp                       | 0.23.4      |             |

> [!NOTE]
> Version has been updated if both old and new version information is present.
> Version has been added if just the new version information is present.
> Version has been removed if new version information isn't present.

## 0.2.0 - [2024-06-26]

### `Added`

- [#148](https://github.com/genomic-medicine-sweden/nallo/pull/148) - Added somalier to automatically infer and update the sex of samples, replacing unknown entries with the inferred data. Requires a VCF with known polymorphic sites supplied with `--somalier_sites`.
- [#148](https://github.com/genomic-medicine-sweden/nallo/pull/148) - Added a `RG` tag to BAM-files during alignment with `ID:${meta.id}` and `SM:${meta.id}`
- [#159](https://github.com/genomic-medicine-sweden/nallo/pull/159) - Added the ability to use multiple input files per sample, by splitting and aligning each input file individually, then merging them post-alignment for streamlined processing
- [#162](https://github.com/genomic-medicine-sweden/nallo/pull/162) - Added paraphase, a "HiFi-based caller for highly similar paralogous genes"
- [#179](https://github.com/genomic-medicine-sweden/nallo/pull/179) - Added support for running without `--fasta`, when running subworkflows that do not require a reference genome
- [#226](https://github.com/genomic-medicine-sweden/nallo/pull/226) - Added file-level output documentation

### `Changed`

- [#146](https://github.com/genomic-medicine-sweden/nallo/pull/146) - Template merge for nf-core/tools v2.14.1
- [#145](https://github.com/genomic-medicine-sweden/nallo/pull/145) - Bump to new dev version
- [#151](https://github.com/genomic-medicine-sweden/nallo/pull/151) - Cleaned up TRGT output directory
- [#152](https://github.com/genomic-medicine-sweden/nallo/pull/152) - Use prefix in modkit module. Bgzip, index and split outputs into phased/unphased directories
- [#153](https://github.com/genomic-medicine-sweden/nallo/pull/153) - Changed cramino module to use prefix, renamed and moved all cramino outputs into `qc_aligned_reads/cramino/`
- [#159](https://github.com/genomic-medicine-sweden/nallo/pull/159) - Clarify the trio-binning genome assembly workflow
- [#159](https://github.com/genomic-medicine-sweden/nallo/pull/159) - `split_fastq` now splits on files instead of lines
- [#159](https://github.com/genomic-medicine-sweden/nallo/pull/159) - Use groupKey to remove bottleneck, where previously all samples had to wait before progressing after alignment
- [#162](https://github.com/genomic-medicine-sweden/nallo/pull/162) - Use `pipelines_testdata_base_path` in config
- [#163](https://github.com/genomic-medicine-sweden/nallo/pull/163) - Updated multiple module versions
- [#163](https://github.com/genomic-medicine-sweden/nallo/pull/163) - Changed modkit from local to nf-core module
- [#173](https://github.com/genomic-medicine-sweden/nallo/pull/173) - Rename methylation outputs to prevent it being overwritten
- [#176](https://github.com/genomic-medicine-sweden/nallo/pull/176) - Renamed whatshap output files and remove output .err file
- [#176](https://github.com/genomic-medicine-sweden/nallo/pull/176) - Made skip_call_paralogs usable
- [#176](https://github.com/genomic-medicine-sweden/nallo/pull/176) - Rename and fix raw read qc parameter
- [#176](https://github.com/genomic-medicine-sweden/nallo/pull/176) - Mosdepth can be run without bed
- [#176](https://github.com/genomic-medicine-sweden/nallo/pull/176) - Require somalier sites when running the mapping workflow
- [#177](https://github.com/genomic-medicine-sweden/nallo/pull/177) - Increased samtools merge resources
- [#183](https://github.com/genomic-medicine-sweden/nallo/pull/183) - Allows paraphase outputs to be bgzipped when calling multiple genes
- [#185](https://github.com/genomic-medicine-sweden/nallo/pull/185) - Harmonized, indexed and fixed naming of more variant files to vcf.gz + tbi
- [#212](https://github.com/genomic-medicine-sweden/nallo/pull/212) - Files that are from the same sample are now merged before FastQC

### `Removed`

- [#162](https://github.com/genomic-medicine-sweden/nallo/pull/162) - Removed `--skip...` default parameters from schema
- [#163](https://github.com/genomic-medicine-sweden/nallo/pull/163) - Removed RAM limitations from small test profile
- [#185](https://github.com/genomic-medicine-sweden/nallo/pull/185) - Removed samtools index from repeat calling workflow, as bai is now used in pipeline
- [#185](https://github.com/genomic-medicine-sweden/nallo/pull/185) - Removed versions.yml output from minimap2 align
- [#185](https://github.com/genomic-medicine-sweden/nallo/pull/185) - Removed echtvar anno output
- [#213](https://github.com/genomic-medicine-sweden/nallo/pull/213) - Removed dipcall parameters from test profile

### `Fixed`

- [#156](https://github.com/genomic-medicine-sweden/nallo/pull/156) - Fixed program versions missing in output and MultiQC report
- [#178](https://github.com/genomic-medicine-sweden/nallo/pull/178) - Fixed the MultiQC report saying the pipeline was part of nf-core
- [#180](https://github.com/genomic-medicine-sweden/nallo/pull/180) - Fixed nondescriptive error when no vep_cache was supplied

### Parameters

| Old parameter   | New parameter          |
| --------------- | ---------------------- |
|                 | `--somalier_sites`     |
| `--split_fastq` | `--split_fastq`        |
|                 | `--skip_call_paralogs` |
| `--skip_qc`     | `--skip_raw_read_qc`   |

`split_fastq` now splits the input files into _n_ files (range 2-999)

> [!NOTE]
> Parameter has been updated if both old and new parameter information is present.
> Parameter has been added if just the new parameter information is present.
> Parameter has been removed if new parameter information isn't present.

### Module updates

| Tool      | Old version | New version |
| --------- | ----------- | ----------- |
| samtools  | multiple    | 1.20        |
| bcftools  | multiple    | 1.20        |
| gfastats  | 1.3.5       | 1.3.6       |
| mosdepth  | 0.3.3       | 0.3.8       |
| bgzip     | 1.11        | 1.19.1      |
| tabix     | 1.11        | 1.19.1      |
| somalier  |             | 0.2.15      |
| minimap2  | 2.26        | 2.28        |
| hifiasm   | 0.19.5      | 0.19.8      |
| modkit    | 0.2.5       | 0.3.0       |
| paraphase |             | 3.1.1       |

> [!NOTE]
> Version has been updated if both old and new version information is present.
> Version has been added if just the new version information is present.
> Version has been removed if new version information isn't present.

## 0.1.0 - [2024-05-08]

Initial release of genomic-medicine-sweden/nallo, created with the [nf-core](https://nf-co.re/) template.

### `Added`

- Raw read QC with FastQC and FQCRS
- Align reads to reference with minimap2
- Aligned read QC with cramino and mosdepth
- Call SNVs with DeepVariant and merge with GLNexus
- Annotate SNVs with echtvar and VEP
- Call SVs with Sniffles, tandem repeats with TRGT and CNVs with HiFiCNV
- Phase variants and haplotag reads with whatshap or HiPhase
- Create methylation pileups with modkit
- Assemble genomes with hifiasm
- Align assembly to reference and call variants with dipcall
