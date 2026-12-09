# genomic-medicine-sweden/nallo: Usage

## Prerequisites

1. Install Nextflow (>=24.10.5) using the instructions [here.](https://nextflow.io/docs/latest/getstarted.html#installation)
2. Install one of the following technologies for full pipeline reproducibility: Docker, Singularity, Podman, Shifter or Charliecloud.

!!!warning

    Almost all nf-core pipelines give you the option to use conda as well. However, some tools used in genomic-medicine-sweden/nallo do not have a conda package so we do not support conda at the moment.

## Getting started

Before running the pipeline with your data, we recommend running it with the test profile. You do not need to download any of the data as it will be fetched automatically for you when you use the test profile.

Run the following command, where YOURPROFILE is the package manager you installed on your machine. For example, `-profile test,docker` or `-profile test,singularity`

```
nextflow run genomic-medicine-sweden/nallo \
    -profile test,<YOURPROFILE> \
    --outdir <OUTDIR>
```

!!!note

    Check [nf-core/configs](https://github.com/nf-core/configs/tree/master/conf) to see if a custom config file to run nf-core pipelines already exists for your institute. If so, you can simply use `-profile test,<institute>` in your command. This enables the appropriate package manager and sets the appropriate execution settings for your machine.
    NB: The order of profiles is important! They are loaded in sequence, so later profiles can overwrite earlier profiles.

Running the command creates the following files in your working directory

```
work                # Directory containing the Nextflow working files
<OUTDIR>            # Finished results in specified location (defined with --outdir)
.nextflow_log       # Log file from Nextflow
# Other Nextflow hidden files, like history of pipeline logs.
```

!!!note

    The default cpu and memory configurations used in nallo are written keeping the test profile (and dataset, which is tiny) in mind. You should override these values in configs to get it to work on larger datasets. Check the section `custom-configuration` below to know more about how to configure resources for your platform.

### Updating the pipeline

The above command downloads the pipeline from GitHub, caches it, and tests it on the test dataset. When you run the command again, it will fetch the pipeline from cache even if a more recent version of the pipeline is available. To make sure that you're running the latest version of the pipeline, update the cached version of the pipeline by including `-latest` in the command.

## Running genomic-medicine-sweden/nallo with your data

Running the pipeline on real data involves five steps:

1. Prepare a samplesheet with your data
2. Choose a matching preset
3. (Select which parts of the pipeline to run)
4. Gather the required files and references
5. Supply the samplesheet, reference files and run the pipeline

### Samplesheet

First, you will need to create a samplesheet with information about the samples you would like to analyze before running the pipeline. Use this parameter to specify its location.

```bash
--input '[path to samplesheet file]'
```

It has to be a comma-separated file with eight required columns and a header row, as shown in the example below:

```console
project,sample,file,family_id,paternal_id,maternal_id,sex,phenotype
testrun,HG002,/path/to/HG002_1.bam,NIST,HG003,0,1,2
testrun,HG002,/path/to/HG002_2.bam,NIST,HG003,0,1,2
testrun,HG003,/path/to/HG003.fastq.gz,NIST,0,0,2,1
```

Three additional columns - `aligned_bam`, `snv_vcf`, `sv_vcf` - are required when skipping alignment or variant calling (see [Entry points](#entry-points) below). They can be omitted entirely for FASTQ and uBAM runs.

**Required columns**

| Fields        | Description                                                                                                                                                                                        |
| ------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `project`     | Project name must be provided and cannot contain spaces, needs to be the same for all samples.                                                                                                     |
| `sample`      | Custom sample name, cannot contain spaces.                                                                                                                                                         |
| `file`        | Absolute path to an unaligned BAM or gzipped FASTQ file. File has to have the extension ".fastq.gz", ".fq.gz" or ".bam". Set to `0` when providing a pre-aligned BAM via the `aligned_bam` column. |
| `family_id`   | Family ID must be provided and cannot contain spaces. If no family ID is available use the same ID as sample.                                                                                      |
| `paternal_id` | Paternal ID must be provided and cannot contain spaces. If no paternal ID is available, use 0.                                                                                                     |
| `maternal_id` | Maternal ID must be provided and cannot contain spaces. If no maternal ID is available, use 0.                                                                                                     |
| `sex`         | Sex must be provided as 0, 1 or 2 (0=unknown; 1=male; 2=female). If sex is unknown it will be assigned automatically if possible.                                                                  |
| `phenotype`   | Affected status of patient (0 = missing; 1=unaffected; 2=affected).                                                                                                                                |

**Optional columns** (required for `bam` and `vcf` entry points; omit or set to `0` otherwise)

| Fields        | Description                                                                                                                                                                                                              |
| ------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `aligned_bam` | Absolute path to a pre-aligned BAM file. Required for `bam` and `vcf` entry points. Set `file` to `0` when this is provided. A sample with a single BAM is indexed and used as is, samples with several BAMs are merged. |
| `snv_vcf`     | Absolute path to a pre-called SNV VCF (`.vcf.gz`). Must be paired with `sv_vcf` and `aligned_bam`.                                                                                                                       |
| `sv_vcf`      | Absolute path to a pre-called SV VCF (`.vcf.gz`). Must be paired with `snv_vcf` and `aligned_bam`.                                                                                                                       |

!!!tip "Multiple files per sample"

    If you have multiple files per sample, they can be added on separate rows. Keep all columns except `file` identical for each sample. The files will be merged after alignment or before assembly.

### Entry points

The pipeline automatically detects the entry point for each sample from the samplesheet columns. All samples in the same family must share the same entry point.

| `file` | `aligned_bam` | `snv_vcf` | `sv_vcf` | Entry point | Description                                         |
| ------ | ------------- | --------- | -------- | ----------- | --------------------------------------------------- |
| FASTQ  | `0`           | `0`       | `0`      | `fastq`     | Align, call SNVs/SVs, phase and annotate            |
| uBAM   | `0`           | `0`       | `0`      | `ubam`      | Same as `fastq`                                     |
| `0`    | BAM           | `0`       | `0`      | `bam`       | Skip alignment; call SNVs/SVs, phase and annotate   |
| `0`    | BAM           | VCF       | VCF      | `vcf`       | Skip alignment and calling; phase and annotate only |

!!!note

    If your FASTQ files do not contain modification tags (MM/ML), set `--skip_methylation_calling` to skip the methylation subworkflow.

!!!tip "vcf entry point"

    `aligned_bam` is required alongside `snv_vcf` and `sv_vcf` - the BAM is still used for QC, phasing, and methylation calling. Providing VCF columns without `aligned_bam`, or providing only one of the two VCF columns, is an error. The pipeline publishes pre-phasing joint family VCFs to `snvs/family/{family}/{family}_snvs_unphased.vcf.gz` and `svs/family/{family}/{family}_svs_unphased.vcf.gz` on every run, which can be used as input for a subsequent `vcf` entry point run.

### Presets

This pipeline comes with four different presets that should be set with the `--preset` parameter: `revio` (default), `pacbio`, `ONT_R10` or `ONT_R10_AS`. The preset parameter controls certain technology specific tools and parameters.

!!!info "Preset effects on subworkflows"

    - `--skip_repeat_annotation` will be set to `true` for `ONT_R10` and `ONT_R10_AS`
    - `--skip_call_paralogs` will be set to `true` for `ONT_R10` and `ONT_R10_AS`
    - `--skip_methylation_calling` will be set to `true` for `pacbio`
    - `--skip_mitochondrial_calling` will be set to `true` for `ONT_R10_AS`

!!!info "ONT_R10_AS — adaptive sampling preset"

    `ONT_R10_AS` is intended for Oxford Nanopore adaptive sampling runs. In adaptive sampling, the sequencer selectively enriches reads from target regions in real time; rejected off-target reads are still output and will map across the genome. The preset inherits all `ONT_R10` settings and adds targeted-run behaviour on top.

    Provide the BED file of enriched regions with `--target_regions`. This single parameter automatically sets all region-related parameters (`--mosdepth_regions`, `--modkit_include_bed`, `--snv_call_regions`, `--sv_call_regions`). The pipeline will then:

    - Filter aligned reads to on-target regions before cramino QC, so yield and N50 reflect enriched reads only
    - Run mosdepth with per-region depth and coverage thresholds (≥20X, ≥30X) for each target region

### Reference files

All parameters are listed in the [parameters section](parameters.md), but the most useful parameters needed to run the pipeline described with example files in more detail below. Since Nallo can require many different resources for a complete run, [genomic-medicine-sweden/nallorefs](https://github.com/genomic-medicine-sweden/nallorefs) can automatically download and prepare the majority of a set of references that works with Nallo. See the [nallorefs documentation](https://github.com/genomic-medicine-sweden/nallorefs/tree/master/docs) for more information.

### Subworkflows

As indicated above, this pipeline is divided into multiple subworkflows, each with their own input requirements and outputs. By default all subworkflows are active, and thus all mandatory input files are required.

The only mandatory parameters are `--input` and `--outdir`, all other parameters are determined by the active subworkflows.

For example, if you would run `nextflow run genomic-medicine-sweden/nallo -profile docker --outdir results --input samplesheet.csv`, the pipeline will would to guide you through which files are required:

```
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
  --skip_genome_assembly is NOT active, the following files are required: --par_regions
  --skip_snv_annotation is NOT active, the following files are required: --echtvar_snv_databases
  --skip_alignment is NOT active, the following files are required: --somalier_sites
  --skip_snv_annotation is NOT active, the following files are required: --vep_cache
  ...
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
```

Descriptions of the required files are provided below.

#### Skipping subworkflows

If you want to skip a subworkflow, you will need to explicitly state to skip all subworkflows that rely on it.

For example, `nextflow run genomic-medicine-sweden/nallo -profile docker --outdir results --input samplesheet.csv --skip_alignment` will tell you:

```
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
  --skip_alignment is active, the pipeline has to be run with: --skip_qc --skip_genome_assembly --skip_call_paralogs --skip_snv_calling --skip_snv_annotation --skip_sv_calling --skip_phasing --skip_rank_variants --skip_repeat_calling --skip_repeat_annotation --skip_methylation_calling
  ...
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
```

Because almost all other subworkflows relies on the mapping subworkflow.

#### Alignment

The majority of subworkflows depend on the alignment subworkflow which requires `--fasta`.

| Parameter | Description                                                                                                                                                                        |
| --------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `fasta`   | Reference genome, either gzipped or uncompressed (e.g. [GCA_000001405.15_GRCh38_no_alt_analysis_set.fna.gz](https://lh3.github.io/2017/11/13/which-human-reference-genome-to-use)) |

Turned off with `--skip_alignment`.

!!!info "Using pbmm2 with fastq files"

    pbmm2 can be used to align the reads to the reference. If you are running the pipeline with fastq files as input, they will be converted to bam files for the analysis, and a `DS:READTYPE=CCS` tag will be added to the header. Without this tag, pbmm2 will not be able to run successfully. This tag is only added under these conditions (pbmm2 as aligner and fastq as input).

#### Sex check

Some subworkflows are sex-dependent and need a sex-inference step if samples are input with unknown sex. This step requires `--somalier_sites`.

| Parameter        | Description                                                                                                                                                                    |
| ---------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `somalier_sites` | A VCF with known polymorphic sites from which sex will be inferred, if possible (e.g. [sites.hg38.vcg.gz](https://github.com/brentp/somalier/files/3412456/sites.hg38.vcf.gz)) |

Turned off with `--skip_sex_check`.

#### QC

This subworkflow depends on the alignment subworkflow, but requires no additional files by default. Analysis regions for mosdepth and sambamba depth can be set by providing a BED file to `--qc_regions`, or `--mosdepth_regions` and `--sambamba_regions` separately.

Turned off with `--skip_qc`.

#### Assembly

This step assembles genomes and aligns them to a reference genome.

[Hifiasm](https://github.com/chhylp123/hifiasm) is used to assemble the genome into a pair of haplotypes. Stand-alone, it has support for both PacBio and ONT data, or a combination of PacBio and ultra-long ONT reads (or Hi-C reads), but Nallo currently assumes only one data type per run (set by `--preset`). By default, a pair of haplotype-resolved assemblies are generated using hifiasm with [trio-binning](https://hifiasm.readthedocs.io/en/latest/trio-assembly.html) for samples where parental reads are available, otherwise they are assembled using a [hifi-only](https://hifiasm.readthedocs.io/en/latest/pa-assembly.html) approach. If you don't wish to use trio-binning, this can be turned off by setting `--hifiasm_mode` to `hifi-only`.

The assemblies are then aligned to the reference genome using [minimap2](https://github.com/lh3/minimap2), merged and haplotagged (with `HP` tags).

No additional files other than the reference genome required.

Turned off with `--skip_genome_assembly`.

#### Call paralogs

This subworkflow depends on the mapping subworkflow, but requires no additional files.

!!!warning

    Only GRCh38 is supported.

Turned off with `--skip_call_paralogs`.

#### SNV calling

This subworkflow depends on the alignment subworkflow, and requires PARs.

By default the pipeline uses [DeepVariant](https://github.com/google/deepvariant) for long-read SNV calling. To enable [Sentieon DNAscope Long Read](https://github.com/Sentieon/sentieon-cli/blob/main/docs/dnascope-longread.md), set `--snv_caller sentieon`. Make the Sentieon license available by adding a base64-encoded license string to the Nextflow secrets store (`nextflow secrets set SENTIEON_LICENSE_BASE64 ...`) or by exporting the same variable before running the pipeline.

When using Sentieon, `--snv_calling_processes` must be set to `1`.

| Parameter     | Description                                                                                                                                              |
| ------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `par_regions` | A BED file with PAR regions (e.g. [GRCh38_PAR.bed](https://storage.googleapis.com/deepvariant/case-study-testdata/GRCh38_PAR.bed)). Used by DeepVariant. |

Additional inputs are required for Sentieon DNAscope:

| Parameter                     | Description                                                                                                                                                        |
| ----------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `sentieon_model_bundle`       | Path to the DNAscope model bundle to load. Sentieon provides pre-trained bundles in the [sentieon-models](https://github.com/Sentieon/sentieon-models) repository. |
| `sentieon_population_vcf`     | Population VCF containing annotations for DNAModelApply. Required for some model bundles; it must match `sentieon_model_bundle`.                                   |
| `sentieon_population_tbi`     | Matching tabix index for `sentieon_population_vcf`.                                                                                                                |
| `sentieon_tech`               | Sequencing technology used by Sentieon DNAscope (`HiFi` or `ONT`). Defaults to `HiFi`, but is automatically set to `ONT` when running with the ONT presets.        |
| `sentieon_male_haploid_bed`   | BED file that restricts haploid variant calling for male samples (typically the Y chromosome non-PAR region).                                                      |
| `sentieon_male_diploid_bed`   | BED file that restricts diploid variant calling for male samples (typically autosomes + chrX PAR).                                                                 |
| `sentieon_female_diploid_bed` | BED file that restricts diploid variant calling for female samples (typically autosomes + chrX).                                                                   |

All three Sentieon BED files and the model bundle must be provided when using Sentieon.

If the selected model bundle requires population annotations, also supply `--sentieon_population_vcf` and `--sentieon_population_tbi`. Use the population VCF specified for that model bundle. The index filename must match the VCF filename with `.tbi` appended (for example, `population.vcf.gz.tbi`). These inputs can be omitted for model bundles that do not require a population VCF.

Turned off with `--skip_snv_calling`.

#### Call SVs

This subworkflow depends on the alignment subworkflow.

Which callers to run and merge into family VCFs that are used for subsequent annotation and ranking is determined by the `--sv_callers` parameter, e.g. `--sv_callers sniffles,hificnv`. The priority of the merging in SVDB is set by the order of the callers. This can be overwritten with the `--sv_callers_merge_priority` parameter.

Sometimes you might want to run more callers than you use for merging, this can be controlled with the `--sv_callers_to_run` and `--sv_callers_to_merge` parameters. By default these are the same as `--sv_callers` but can be overwritten.

!!!info "Choosing a Sniffles version"

    Two versions of Sniffles are available: `sniffles` (v2) and `sniffles1` (v1.0.12). Both can be run at the same time, but only one can be merged. For example, `--sv_callers sniffles --sv_callers_to_run sniffles,sniffles1` calls SVs with both versions and merges only `sniffles` for annotation and ranking. With `--publish_unannotated_family_svs`, the `sniffles1` family VCF is published as `{family}_sniffles1_svs.vcf.gz`.

!!!info "Variant merging strategies"

    Variant calls from samples within the same family are first merged into one family-level VCF per caller. Then, the family-caller files are merged into a final family file, which can then be annotated, ranked and filtered. The merging is done in this order so that different callers can have different merge parameters.

    Sniffles, Severus and HiFiCNV uses SVDB for both merging steps. Sawfish however, has a built in joint-calling step which always needs to be run, and is used by default instead of SVDB in the first merging step. To force the joint-calling step to only run on one indivdual at a time (and use SVDB to merge into the Sawfish family-level VCF), one can run with `--force_sawfish_joint_call_single_samples`.

!!!tip "Family-level VCFs per caller"

    Unannotated family-level VCFs per caller can be output with `--publish_unannotated_family_svs`.

The SVDB matching settings of the two merging steps are set with the parameters below. Each is available for the merge of one caller across samples (`svdb_merge_by_caller_*`) and for the merge of callers into the family VCF (`svdb_merge_by_family_*`).

| Parameter                                                                            | Description                                                                                   | Default (by caller / by family) |
| ------------------------------------------------------------------------------------ | --------------------------------------------------------------------------------------------- | ------------------------------- |
| `svdb_merge_by_caller_overlap`, `svdb_merge_by_family_overlap`                       | **Optional**: Minimum reciprocal overlap for deletions and duplications (0-1)                 | 0.5 / 0.7                       |
| `svdb_merge_by_caller_bnd_distance`, `svdb_merge_by_family_bnd_distance`             | **Optional**: Maximum distance in bp between breakpoints of translocations and inversions     | 1000 / 2000                     |
| `svdb_merge_by_caller_ins_distance`, `svdb_merge_by_family_ins_distance`             | **Optional**: Maximum distance in bp between insertion positions                              | 100 / 100                       |
| `svdb_merge_by_caller_ins_svlen_ratio`, `svdb_merge_by_family_ins_svlen_ratio`       | **Optional**: Minimum ratio of the smaller to the larger insertion length (0-1)               | 0.5 / 0.5                       |
| `svdb_merge_by_caller_ins_seq_similarity`, `svdb_merge_by_family_ins_seq_similarity` | **Optional**: Minimum insertion sequence similarity (0-1), 0 disables the sequence comparison | 0 / 0                           |

Two settings are fixed and cannot be changed with these parameters: the merge by caller always uses `--bnd_distance 10000` for HiFiCNV, and adds `--no_intra` for Sawfish unless `--force_sawfish_joint_call_single_samples` is set.

If HiFiCNV or Sawfish are used, the following files are required:

| Parameter              | Description                                                                                                                                                                                     |
| ---------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `cnv_expected_xy_cn`   | Expected XY copy number regions for your reference genome (e.g. [expected_cn.hg38.XY.bed](https://github.com/PacificBiosciences/HiFiCNV/raw/main/data/expected_cn/expected_cn.hg38.XY.bed))     |
| `cnv_expected_xx_cn`   | Expected XX copy number regions for your reference genome (e.g. [expected_cn.hg38.XX.bed](https://github.com/PacificBiosciences/HiFiCNV/raw/main/data/expected_cn/expected_cn.hg38.XX.bed))     |
| `cnv_excluded_regions` | BED file specifying regions to exclude (e.g. [cnv.excluded_regions.hg38.bed.gz](https://github.com/PacificBiosciences/HiFiCNV/raw/main/data/excluded_regions/cnv.excluded_regions.hg38.bed.gz)) |

By default, HiFiCNV and Sawfish output optional SNV MAF tracks. This depends on the results of the SNV calling subworkflow, so it may introduce significant wait time and slow down execution.
You can disable this behavior for both callers by setting `--create_maf_track` to `false` or control it for each caller separately using `--create_hificnv_maf_track` and `--create_sawfish_maf_track`.
With the MAF track disabled, HiFiCNV and Sawfish also run with `--skip_snv_calling`.

!!!tip "Family-level VCFs per caller"

    Unannotated family-level VCFs per caller can be output with `--publish_unannotated_family_svs`.

Turned off with `--skip_sv_calling`.

#### Call mitochondrial variants

This subworkflow specifically calls mitochondrial variants. The resulting VCF file is then merged together with the VCF containing the nuclear variants.
The mitochondrial caller can be selected with `--mitochondrial_caller`. Note that the mitorsaw [license](https://github.com/PacificBiosciences/mitorsaw/blob/main/LICENSE.md) doesn't generally allow usage of ONT data.

| Caller      | Parameter value | Compatible data |
| ----------- | --------------- | --------------- |
| Mitorsaw    | `mitorsaw`      | Pacbio          |
| Deepvariant | `deepvariant`   | Pacbio, ONT     |

The following parameters can be used:

| Parameter                     | Description                                                                                                                                 |
| ----------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------- |
| `mitorsaw_minimum_maf`        | Minimum minor allele frequency (MAF) for mitorsaw variant calling.                                                                          |
| `mitorsaw_minimum_read_count` | Minimum read count to consider a heteroplasmic variant.                                                                                     |
| `mitochondrial_sv_min_size`   | Minimum allele length difference (abs(strlen(REF)-strlen(ALT))) to classify a mitochondrial variant as an SV rather than a SNV/small indel. |

#### Phasing

This subworkflow phases variants and haplotags aligned BAM files, and such relies on the alignment, SNV calling subworkflows, but requires no additional files.

If SVs were called, they are phased together with SNVs if supported by the selected phaser.
The phaser can be chosen using the `--phaser` argument. See the following table for capabilites:

| Phaser    | Parameter Value | Supports SV phasing | Supported SV callers |
| --------- | --------------- | ------------------- | -------------------- |
| Longphase | `longphase`     | Yes                 | Any                  |
| WhatsHap  | `whatshap`      | No                  |                      |
| HiPhase   | `hiphase`       | Yes                 | Sawfish only         |

Turned off with `--skip_phasing`.

#### Methylation calling

This subworkflow relies on alignment and short variant calling subworkflows. By default, modkit is run when `--preset ONT_R10` is active, while methbat is run when `--preset revio` is active.

Methylation annotation runs by default whenever a methylation caller runs, and requires phasing. It summarises methylation over the regions in `--methylation_regions`: methbat profiles each region, and with modkit, `modkit dmr` compares haplotype 1 with haplotype 2 in each region.

| Parameter             | Description                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| --------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `methylation_regions` | A tsv file with only regions of interest ([example](https://github.com/PacificBiosciences/MethBat/blob/main/data/cpgIslandExt.sorted.hg38.tsv)), or with both regions and background cohort values ([example](https://github.com/PacificBiosciences/MethBat/blob/main/data/meth_profile_model.tsv)), made with methbat build. Used by both methbat and modkit. Required with methbat, and with modkit unless `--skip_methylation_annotation` is set. |
| `methbat_map`         | A tsv file mapping genomic regions to HGNC gene names and region types (e.g. imprinted regions, promoters), used to annotate methbat output. Required with methbat unless `--skip_methylation_annotation` is set.                                                                                                                                                                                                                                    |

If modkit is used, the following optional parameter can be provided:

| Parameter         | Description                                                                                                                                                                                                                                 |
| ----------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `bigwig_modcodes` | A comma-separated list of codes of base modifications to include in bigWig files for visualization. Defaults to `h,m`, i.e. 5hmC and 5mC. See [the SAM specification](https://samtools.github.io/hts-specs/SAMtags.pdf) for a complete list |

Turned off with `--skip_methylation_calling`. Methylation annotation alone is turned off with `--skip_methylation_annotation`.

!!!tip

    By default, samples are compared to the background cohort with the same sex as found in the sample metadata. If the background cohort tsv file does not contain MALE and FEMALE labels, this can be changed with `--methbat_male_label` and `--methbat_female_label`. Additional labels can be added with --profile-label through the `--extra_methbat_profile_options` parameter.

#### Gens input preparation

This subworkflow prepares coverage and B-allele frequency (BAF) files for downstream use in [Gens](https://github.com/SMD-Bioinformatics-Lund/gens). It relies on the alignment and SNV calling subworkflows and requires the following additional files:

| Parameter                      | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| ------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `gens_baf_positions`           | Tab-delimited file with variant positions used to calculate B-allele frequencies for Gens inputs.                                                                                                                                                                                                                                                                                                                                                                                                 |
| `gens_panel_of_normals_female` | Panel of normals of female samples (HDF5) used to standardize coverage for Gens inputs. See the GATK guide for [creating a read count panel of normals](https://gatk.broadinstitute.org/hc/en-us/articles/360040510031-CreateReadCountPanelOfNormals). This can be generated using https://github.com/nf-core/createpanelrefs. For long reads we have used mosdepth to calculate coverage per-bin rather than counting reads per bin, and then created a panel of normals using the GATK command. |
| `gens_panel_of_normals_male`   | Panel of normals of male samples (HDF5) used to standardize coverage for Gens inputs. See the GATK guide for [creating a read count panel of normals](https://gatk.broadinstitute.org/hc/en-us/articles/360040510031-CreateReadCountPanelOfNormals). This can be generated using https://github.com/nf-core/createpanelrefs. For long reads we have used mosdepth to calculate coverage per-bin rather than counting reads per bin, and then created a panel of normals using the GATK command.   |
| `gens_coverage_bins`           | BED file with bins for which to calculate coverage. Typically 100bp bins across the genome are used in Gens. The bins should match those used to prepare the panel of normals.                                                                                                                                                                                                                                                                                                                    |

Turned off with `--skip_prepare_gens_input`.

#### Repeat calling

This subworkflow requires haplotagged BAM files, and such relies on aligment, SNV calling and phasing subworkflows. It requires the following additional files:

| Parameter    | Description                                                                                                                                                                                 |
| ------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `str_bed`    | a BED file with tandem repeats matching your reference genome (e.g. [pathogenic_repeats.hg38.bed](https://github.com/PacificBiosciences/trgt/raw/main/repeats/pathogenic_repeats.hg38.bed)) |
| `str_caller` | The tool to be used for repeat calling. `trgt` for TRGT (default for presets `revio`, `pacbio`, disallowed with `ONT_R10`) or `strdust` for STRdust (default for preset `ONT_R10`)          |

Turned off with `--skip_repeat_calling`.

#### Paralogs annotation

This subworkflow depends on the the mapping and paralogs calling (Paraphase) subworkflows. No additional files are required, but a rule-file for _Paraphrase_ is recommended if you want to be able to flag values. For more information and example files, see https://github.com/Clinical-Genomics/paraphrase.

| Parameter          | Description                                                                                                                                                                           |
| ------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `paraphrase_rules` | A file path to a YAML with rules for paraphrase to use when annotating paralogs. For an example, see: https://github.com/Clinical-Genomics/paraphrase/blob/main/test-data/rules.yaml. |

Turned off with `--skip_annotate_paralogs`.

#### Repeat annotation

This subworkflow relies on the alignment, SNV calling, phasing and repeat calling subworkflows. It requires the following additional files:

| Parameter                 | Description                                                                                                                                                                                           |
| ------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `stranger_repeat_catalog` | a variant catalog matching your reference (e.g. [stranger_repeat_catalog_grch38.json](https://github.com/Clinical-Genomics/stranger/raw/main/stranger/resources/stranger_repeat_catalog_grch38.json)) |

Additionally, `--strdrop_training_set_json` must be supplied when [strdrop](https://github.com/dnil/strdrop) is used to annotate drops in coverage at STR loci in TRGT vcf files:

| Parameter                   | Description                                               |
| --------------------------- | --------------------------------------------------------- |
| `strdrop_training_set_json` | A JSON file containing the training set for strdrop       |
| `strdrop_fraction`          | Case average adjusted sequencing depth ratio cutoff       |
| `strdrop_alpha`             | Unadjusted probability confidence level for coverage test |
| `strdrop_edit`              | Allele similarity Levenshtein edit distance ratio cutoff  |

Turned off with `--skip_repeat_annotation`.

#### SNV annotation

This subworkflow relies on the alignment and SNV calling. If phasing is enabled, phased SNVs will be annotated.

The following additional files are required:

<!-- TODO: genmod_score_config_snvs, genmod_reduced_penetrance and variant_consequences_snvs should link to real examples -->

| Parameter                            | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| ------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `vep_cache`                          | VEP cache matching your reference genome, either as a `.tar.gz` archive or path to a directory (e.g. [homo_sapiens_vep_110_GRCh38.tar.gz](https://ftp.ensembl.org/pub/release-110/variation/vep/homo_sapiens_vep_110_GRCh38.tar.gz))                                                                                                                                                                                                                               |
| `vep_files` <sup>1</sup>             | A CSV/TSV/JSON/YAML file with VEP plugin and custom annotation files, and the VEP options that use them. pLI and LoFtool are required. Example provided below.                                                                                                                                                                                                                                                                                                     |
| `echtvar_snv_databases` <sup>2</sup> | **Optional**: A CSV/TSV/JSON/YAML file with annotation databases from [echtvar encode](https://github.com/brentp/echtvar) (e.g. [`gnomad.v3.1.2.echtvar.popmax.v2.zip`](https://surfdrive.surf.nl/files/index.php/s/LddbAYQAYPqtYu6/download))                                                                                                                                                                                                                     |
| `extra_vep_options_snv`              | **Optional**: Options appended to the VEP core command for nuclear SNV annotation. Defaults to standard enrichment annotations including SIFT and PolyPhen. To add plugins (e.g. CADD, SpliceAI), supply the default flags plus your additions (e.g. `'--appris --biotype ... --plugin CADD,snv.tsv.gz'`). Plugins and custom annotations are preferably added with `type` and `options` in `vep_files`.                                                           |
| `extra_vep_options_snv_mito`         | **Optional**: Options appended to the VEP core command for mitochondrial SNV annotation. Defaults to the same enrichment annotations as `extra_vep_options_snv` minus nuclear-only flags (`--sift`, `--polyphen`, `--humdiv`). To add MT-specific plugins (e.g. `gnomADMt` for heteroplasmy-aware allele frequencies), supply the default flags plus your additions. Plugins and custom annotations are preferably added with `type` and `options` in `vep_files`. |
| `variant_consequences_snvs`          | A list of SO terms listed in the order of severity from most severe to lease severe for annotating genomic and mitochondrial SNVs. Sample file [here](https://github.com/nf-core/test-datasets/blob/raredisease/reference/variant_consequences_v2.txt). You can learn more about these terms [here](https://ensembl.org/info/genome/variation/prediction/predicted_data.html)                                                                                      |

Below are parameters specific to VEP:

| Parameter             | Description                                                                                                                                                                   | Default |
| --------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------- |
| `vep_buffer_size_snv` | The number of variants VEP reads into memory at once (`--buffer_size`) when annotating nuclear and mitochondrial SNVs. Lowering it reduces memory usage at the cost of speed. | `20000` |

<sup>1</sup> Example file for input with `--vep_files`

```
file,type,options,snv,snv_mito,sv
/path/to/LoFtool_scores.txt,plugin,"LoFtool,LoFtool_scores.txt",true,true,false
/path/to/pLI_values.txt,plugin,"pLI,pLI_values.txt",true,true,true
/path/to/spliceai_scores.raw.snv.hg38.vcf.gz,plugin,"SpliceAI,snv=spliceai_scores.raw.snv.hg38.vcf.gz,indel=spliceai_scores.raw.indel.hg38.vcf.gz",true,false,false
/path/to/spliceai_scores.raw.snv.hg38.vcf.gz.tbi,,,,,
/path/to/spliceai_scores.raw.indel.hg38.vcf.gz,,,,,
/path/to/spliceai_scores.raw.indel.hg38.vcf.gz.tbi,,,,,
/path/to/clinvar.vcf.gz,custom,"clinvar.vcf.gz,CLINVAR,vcf,exact,0,CLNSIG,CLNVID,CLNREVSTAT",true,true,false
/path/to/clinvar.vcf.gz.tbi,,,,,
```

All files are staged in the VEP working directory, so options should refer to files by their file name only. `type` (`plugin` or `custom`) and `options` are added to the VEP command as `--<type> <options>`, in the order the rows are listed, when annotating the variant types set to `true`: nuclear SNVs (`snv`), mitochondrial SNVs (`snv_mito`) and SVs (`sv`). Rows without `type` and `options`, such as indices, only stage the file. Since the options contain commas, they need to be quoted in a CSV file.

<sup>2</sup> Example file for input with `--echtvar_snv_databases`:

```
sample,file
gnomad,/path/to/gnomad.v3.1.2.echtvar.popmax.v2.zip
cadd,/path/to/cadd.v1.6.hg38.zip
```

!!!tip

    Optionally, to calculate CADD scores for small indels, supply a path to a folder containing cadd annotations with `--cadd_resources` and prescored indels with `--cadd_prescored_indels`. Equivalent of the `data/annotations/` and `data/prescored/` folders described [here](https://github.com/kircherlab/CADD-scripts/#manual-installation). CADD scores for SNVs can be annotated through echtvar and `--echtvar_snv_databases`.

Turned off with `--skip_snv_annotation`.

!!!tip

    If variants are annotated with allele frequencies, these can be used in the `chromograph` subworkflow to generate plots with regions of autozygosity from [chromograph](https://github.com/Clinical-Genomics/chromograph). By default only coverage plots are generated, since the pipeline doesn't require annotation with allele frequencies. Annotate variants with allele frequencies (e.g. from gnomAD), and set the tag using `--chromograph_af_tag`. If `echtvar` annotation is skipped, the unannotated vcfs can be used as input to `chromograph`.

#### Rank SNVs and INDELs

This subworkflow ranks SNVs, and relies on the alignment, SNV calling and SNV annotation subworkflows. It requires the following additional files:

| Parameter                       | Description                                                                                                                                                                                                                                                          |
| ------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `genmod_score_config_snvs`      | Used by GENMOD when ranking nuclear SNVs. Sample file [here](https://github.com/nf-core/test-datasets/blob/raredisease/reference/rank_model_snv.ini)                                                                                                                 |
| `genmod_score_config_snvs_mito` | Required when ranking mitochondrial SNVs; not required with `--skip_mitochondrial_calling` or `--skip_rank_variants`. Should reference only fields produced by the MT VEP command (i.e. exclude nuclear-only annotations such as SIFT, PolyPhen, SpliceAI, LoFtool). |
| `genmod_reduced_penetrance`     | A list of loci that show [reduced penetrance](https://medlineplus.gov/genetics/understanding/inheritance/penetranceexpressivity/) in people. Sample file [here](https://github.com/nf-core/test-datasets/blob/raredisease/reference/reduced_penetrance.tsv)          |

Turned off with `--skip_rank_variants`.

#### SV annotation

This subworkflow relies on the alignment and SV calling subworkflows. If SV phasing is enabled, phased SVs will be annotated.

The following additional files are required:

| Parameter                        | Description                                                                                                                                                                                                                                                                                                                                        |
| -------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `svdb_sv_databases` <sup>1</sup> | CSV/TSV/JSON/YAML file with databases (VCFs) used for structural variant annotation                                                                                                                                                                                                                                                                |
| `vep_cache`                      | VEP cache matching your reference genome, either as a `.tar.gz` archive or path to a directory (e.g. [homo_sapiens_vep_110_GRCh38.tar.gz](https://ftp.ensembl.org/pub/release-110/variation/vep/homo_sapiens_vep_110_GRCh38.tar.gz))                                                                                                               |
| `vep_files` <sup>2</sup>         | A CSV/TSV/JSON/YAML file with VEP plugin and custom annotation files, and the VEP options that use them. pLI is required. Example provided below.                                                                                                                                                                                                  |
| `extra_vep_options_sv`           | **Optional**: Options appended to the VEP core command for SV annotation. Defaults to standard enrichment annotations. To add plugins, supply the default flags plus your additions (e.g. `'--appris --biotype ... --plugin CADD,sv.tsv.gz'`). Plugins and custom annotations are preferably added with `type` and `options` in `vep_files`.       |
| `variant_consequences_svs`       | A list of SO terms listed in the order of severity from most severe to lease severe for annotating SVs. Sample file [here](https://github.com/nf-core/test-datasets/blob/raredisease/reference/variant_consequences_v2.txt). You can learn more about these terms [here](https://ensembl.org/info/genome/variation/prediction/predicted_data.html) |

Below are parameters specific to VEP:

| Parameter            | Description                                                                                                                                        | Default |
| -------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------- | ------- |
| `vep_buffer_size_sv` | The number of variants VEP reads into memory at once (`--buffer_size`) when annotating SVs. Lowering it reduces memory usage at the cost of speed. | `100`   |

The SVDB matching settings used when annotating against the databases are set with the parameters below.

| Parameter                       | Description                                                                                   | Default |
| ------------------------------- | --------------------------------------------------------------------------------------------- | ------- |
| `svdb_query_overlap`            | **Optional**: Minimum reciprocal overlap for deletions and duplications (0-1)                 | 0.7     |
| `svdb_query_bnd_distance`       | **Optional**: Maximum distance in bp between breakpoints of translocations and inversions     | 1000    |
| `svdb_query_ins_distance`       | **Optional**: Maximum distance in bp between insertion positions                              | 100     |
| `svdb_query_ins_svlen_ratio`    | **Optional**: Minimum ratio of the smaller to the larger insertion length (0-1)               | 0.5     |
| `svdb_query_ins_seq_similarity` | **Optional**: Minimum insertion sequence similarity (0-1), 0 disables the sequence comparison | 0       |

<sup>1</sup> Example file for input with `--svdb_sv_databases`:

```
filename,in_freq_info_key,in_allele_count_info_key,out_freq_info_key,out_allele_count_info_key
https://github.com/genomic-medicine-sweden/test-datasets/raw/b9ff54b59cdd39df5b6e278a30b08d94075a644c/reference/colorsdb.test_data.vcf.gz,AF,AC,colorsdb_af,colorsdb_ac
```

These databases could for example come from [CoLoRSdb](https://zenodo.org/records/13145123).

<sup>2</sup> Example file for input with `--vep_files`

```
file,type,options,snv,snv_mito,sv
/path/to/LoFtool_scores.txt,plugin,"LoFtool,LoFtool_scores.txt",true,true,false
/path/to/pLI_values.txt,plugin,"pLI,pLI_values.txt",true,true,true
/path/to/spliceai_scores.raw.snv.hg38.vcf.gz,plugin,"SpliceAI,snv=spliceai_scores.raw.snv.hg38.vcf.gz,indel=spliceai_scores.raw.indel.hg38.vcf.gz",true,false,false
/path/to/spliceai_scores.raw.snv.hg38.vcf.gz.tbi,,,,,
/path/to/spliceai_scores.raw.indel.hg38.vcf.gz,,,,,
/path/to/spliceai_scores.raw.indel.hg38.vcf.gz.tbi,,,,,
/path/to/clinvar.vcf.gz,custom,"clinvar.vcf.gz,CLINVAR,vcf,exact,0,CLNSIG,CLNVID,CLNREVSTAT",true,true,false
/path/to/clinvar.vcf.gz.tbi,,,,,
```

All files are staged in the VEP working directory, so options should refer to files by their file name only. `type` (`plugin` or `custom`) and `options` are added to the VEP command as `--<type> <options>`, in the order the rows are listed, when annotating the variant types set to `true`: nuclear SNVs (`snv`), mitochondrial SNVs (`snv_mito`) and SVs (`sv`). Rows without `type` and `options`, such as indices, only stage the file. Since the options contain commas, they need to be quoted in a CSV file.

Turned off with `--skip_sv_annotation`.

#### Rank SVs

This subworkflow ranks SVs, and relies on the mapping, SV calling and SV annotation subworkflows, and requires the following additional files:

| Parameter                   | Description                                                                                                                                                                                                                                                 |
| --------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `genmod_score_config_svs`   |  Used by GENMOD when ranking variants. Sample file [here](https://github.com/nf-core/test-datasets/blob/raredisease/reference/rank_model_snv.ini)                                                                                                           |
| `genmod_reduced_penetrance` | A list of loci that show [reduced penetrance](https://medlineplus.gov/genetics/understanding/inheritance/penetranceexpressivity/) in people. Sample file [here](https://github.com/nf-core/test-datasets/blob/raredisease/reference/reduced_penetrance.tsv) |

`--skip_rank_variants`.

#### Filter variants

This subworkflow filters SNVs and SVs to generate a "clinical" set of variants before ranking. It requires the SNV and SV annotation subworkflows, and so also the alignment, SNV and SV calling subworkflows.

| Parameter                               | Description                                                                                                                                                               |
| --------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `filter_variants_hgnc_ids` <sup>1</sup> |  Used by filter_vep to filter variants on HGNC IDs. Requires a tsv/csv file with a `hgnc_ids` column, that has one numerical HGNC ID per row, e.g. `4281` or `HGNC:4281`. |
| `filter_bcftools_snvs_expression`       | An expression that is passed to bcftools view to filter SNVs, e.g. `--filter_bcftools_snvs_expression "-e 'INFO/AQ>60'"`                                                  |
| `filter_bcftools_svs_expression`        | An expression that is passed to bcftools view to filter SVs, e.g.`--filter_bcftools_svs_expression "-e 'INFO/AQ>60'"`                                                     |
| `filter_vep_snvs_expression`            | An expression passed to filter_vep for SNVs, e.g. `--filter_vep_snvs_expression "IMPACT is HIGH"`. Do not include `--filter`.                                             |
| `filter_vep_svs_expression`             | An expression passed to filter_vep for SVs, e.g. `--filter_vep_svs_expression "IMPACT is HIGH"`. Do not include `--filter`.                                               |

VEP expressions can be used without an HGNC ID file. When both are supplied, the HGNC restriction and the expression are parenthesized and combined with `and` in a single VEP filter. If a bcftools expression is also supplied, bcftools filtering runs before VEP filtering.

The `ENSEMBLVEP_FILTERVEP` module runs `filter_vep` with `--only_matched`. This removes non-matching `CSQ` consequence annotations from retained variants in the clinical VCF, as well as removing variants with no matching annotation. This applies to both the VEP expressions and the HGNC ID filter.

<sup>1</sup> Example file for input with `--filter_variants_hgnc_ids`:

```
hgnc_id
4865
14150
```

Filtering of variants only happens if any of these five parameters is active.

!!!tip

    The `pre_vep_snv_filter_expression` parameter can be used to filter SNVs earlier, during the annotation step. Note that this filter applies to _both_ the research and clinical VCFs.

### Target regions

The `--target_regions` parameter can be used to limit parts of the analysis to interesting regions: `--snv_call_regions` and `--sv_call_regions` which limits the SNV and SV calling, `--qc_regions` which is passed on to `--mosdepth_regions` (mosdepth) and `--sambamba_regions` (sambamba depth), and `--modkit_call_regions` which limits the methylation pileup regions. These four parameters are set to the same as `--target_regions` by default, but can also be set independently.

!!!warning

    Note that when using `--snv_call_regions` together with `--snv_calling_processes > 1` and you are interested in ranking compound variants, make sure that the regions in your BED file doesn't break any genes, since genmod relies on the variants being in the same file. Because of this, Nallo will not split entries in the BED file any further.

!!!note

    When running with the `revio` preset, methbat is used instead of modkit. To limit the output profile, the input region file would need to be edited to contain only regions of interest and then passed with `--methylation_regions`.

### Parallelization

- By default the pipeline splits the input files into 8 pieces, performs parallel alignment and then merges the files. This can be changed to a different number with `--alignment_processes`, or turned off by supplying a value of 1. Parallel alignment comes with some additional overhead, but can speed up the pipeline significantly.

- By default the SNV-calling, annotation and ranking is split into 13 parallel processes by creating regions from either the reference genome, or `--target_regions`/`--snv_call_regions` if provided. This already speeds up the pipeline significanly, but can also be increased further by setting `--snv_calling_processes` to a different number, or to 1 to turn off parallel processing.

## Runtime estimates

Version 0.5.1 of the pipeline processed a ~32x coverage PacBio trio (HG002, HG003, HG004) in 5h 52m using 1,033 CPUh, or HG002 only in 5h 54min using 370 CPUh, on a cluster with 68 compute nodes (dual Intel Xeon Gold 6248R, 24 cores @ 3.0GHz). This included all steps of the pipeline except filtering on HGNC IDs with `filter_vep`, which would currently add approximately 3 hours of total runtime or 3 CPUh per sample.

## Reproducibility

It is a good idea to specify the pipeline version when running the pipeline on your data. This ensures that a specific version of the pipeline code and software are used when you run your pipeline. If you keep using the same tag, you'll be running the same version of the pipeline, even if there have been changes to the code since.

First, go to the [genomic-medicine-sweden/nallo releases page](https://github.com/genomic-medicine-sweden/nallo/releases) and find the latest pipeline version - numeric only (eg. `0.2.0`). Then specify this when running the pipeline with `-r` (one hyphen) - eg. `-r 0.2.0`. Of course, you can switch to another version by changing the number after the `-r` flag.

This version number will be logged in reports when you run the pipeline, so that you'll know what you used when you look back in the future. For example, at the bottom of the MultiQC reports.

To further assist in reproducibility, you can use share and re-use [parameter files](#running-the-pipeline) to repeat pipeline runs with the same settings without having to write out a command with every single parameter.

!!!tip

    If you wish to share such profile (such as upload as supplementary material for academic publications), make sure to NOT include cluster specific paths to files, nor institutional specific profiles.

## Core Nextflow arguments

!!!note

    These options are part of Nextflow and use a _single_ hyphen (pipeline parameters use a double-hyphen).

### `-profile`

Use this parameter to choose a configuration profile. Profiles can give configuration presets for different compute environments.

Several generic profiles are bundled with the pipeline which instruct the pipeline to use software packaged using different methods (Docker, Singularity, Podman, Shifter, Charliecloud, Apptainer, Conda) - see below.

The pipeline also dynamically loads configurations from [https://github.com/nf-core/configs](https://github.com/nf-core/configs) when it runs, making multiple config profiles for various institutional clusters available at run time. For more information and to check if your system is supported, please see the [nf-core/configs documentation](https://github.com/nf-core/configs#documentation).

Note that multiple profiles can be loaded, for example: `-profile test,docker` - the order of arguments is important!
They are loaded in sequence, so later profiles can overwrite earlier profiles.

If `-profile` is not specified, the pipeline will run locally and expect all software to be installed and available on the `PATH`. This is _not_ recommended, since it can lead to different results on different machines dependent on the computer environment.

- `test`
  - A profile with a complete configuration for automated testing
  - Includes links to test data so needs no other parameters
- `docker`
  - A generic configuration profile to be used with [Docker](https://docker.com/)
- `singularity`
  - A generic configuration profile to be used with [Singularity](https://sylabs.io/docs/)
- `podman`
  - A generic configuration profile to be used with [Podman](https://podman.io/)
- `shifter`
  - A generic configuration profile to be used with [Shifter](https://nersc.gitlab.io/development/shifter/how-to-use/)
- `charliecloud`
  - A generic configuration profile to be used with [Charliecloud](https://charliecloud.io/)
- `apptainer`
  - A generic configuration profile to be used with [Apptainer](https://apptainer.org/)
- `wave`
  - A generic configuration profile to enable [Wave](https://seqera.io/wave/) containers. Use together with one of the above (requires Nextflow ` 24.03.0-edge` or later).
- `conda`
  - A generic configuration profile to be used with [Conda](https://conda.io/docs/). Please only use Conda as a last resort i.e. when it's not possible to run the pipeline with Docker, Singularity, Podman, Shifter, Charliecloud, or Apptainer.

### `-resume`

Specify this when restarting a pipeline. Nextflow will use cached results from any pipeline steps where the inputs are the same, continuing from where it got to previously. For input to be considered the same, not only the names must be identical but the files' contents as well. For more info about this parameter, see [this blog post](https://www.nextflow.io/blog/2019/demystifying-nextflow-resume.html).

You can also supply a run name to resume a specific run: `-resume [run-name]`. Use the `nextflow log` command to show previous run names.

### `-c`

Specify the path to a specific config file (this is a core Nextflow command). See the [nf-core website documentation](https://nf-co.re/usage/configuration) for more information.

## Custom configuration

### Resource requests

Whilst the default requirements set within the pipeline will hopefully work for most people and with most input data, you may find that you want to customise the compute resources that the pipeline requests. Each step in the pipeline has a default set of requirements for number of CPUs, memory and time. For most of the pipeline steps, if the job exits with any of the error codes specified [here](https://github.com/nf-core/rnaseq/blob/4c27ef5610c87db00c3c5a3eed10b1d161abf575/conf/base.config#L18) it will automatically be resubmitted with higher resources request (2 x original, then 3 x original). If it still fails after the third attempt then the pipeline execution is stopped.

To change the resource requests, please see the [max resources](https://nf-co.re/docs/running/configuration/nextflow-for-your-system#set-max-resources) and [customise process resources](https://nf-co.re/docs/running/configuration/nextflow-for-your-system#customize-process-resources) section of the nf-core website.

### Custom Containers

In some cases, you may wish to change the container or conda environment used by a pipeline steps for a particular tool. By default, nf-core pipelines use containers and software from the [biocontainers](https://biocontainers.pro/) or [bioconda](https://bioconda.github.io/) projects. However, in some cases the pipeline specified version maybe out of date.

To use a different container from the default container or conda environment specified in a pipeline, please see the [updating tool versions](https://nf-co.re/docs/running/configuration/nextflow-for-your-system#update-tool-versions) section of the nf-core website.

### Custom Tool Arguments

A pipeline might not always support every possible argument or option of a particular tool used in pipeline. Fortunately, nf-core pipelines provide some freedom to users to insert additional parameters that the pipeline does not include by default.

To learn how to provide additional arguments to a particular tool of the pipeline, please see the [customising tool arguments](https://nf-co.re/docs/running/configuration/nextflow-for-your-system#modifying-tool-arguments) section of the nf-core website.

### nf-core/configs

In most cases, you will only need to create a custom config as a one-off but if you and others within your organisation are likely to be running nf-core pipelines regularly and need to use the same settings regularly it may be a good idea to request that your custom config file is uploaded to the `nf-core/configs` git repository. Before you do this please can you test that the config file works with your pipeline of choice using the `-c` parameter. You can then create a pull request to the `nf-core/configs` repository with the addition of your config file, associated documentation file (see examples in [`nf-core/configs/docs`](https://github.com/nf-core/configs/tree/master/docs)), and amending [`nfcore_custom.config`](https://github.com/nf-core/configs/blob/master/nfcore_custom.config) to include your custom profile.

See the main [Nextflow documentation](https://www.nextflow.io/docs/latest/config.html) for more information about creating your own configuration files.

If you have any questions or issues please send us a message on [Slack](https://nf-co.re/join/slack) on the [`#configs` channel](https://nfcore.slack.com/channels/configs).

## Running in the background

Nextflow handles job submissions and supervises the running jobs. The Nextflow process must run until the pipeline is finished.

The Nextflow `-bg` flag launches Nextflow in the background, detached from your terminal so that the workflow does not stop if you log out of your session. The logs are saved to a file.

Alternatively, you can use `screen` / `tmux` or similar tool to create a detached session which you can log back into at a later time.
Some HPC setups also allow you to run nextflow within a cluster job submitted your job scheduler (from where it submits more jobs).

## Nextflow memory requirements

In some cases, the Nextflow Java virtual machines can start to request a large amount of memory.
We recommend adding the following line to your environment to limit this (typically in `~/.bashrc` or `~./bash_profile`):

```bash
NXF_OPTS='-Xms1g -Xmx4g'
```

## Running the pipeline without internet access

### Download pipeline and containers

The pipeline and container images can be downloaded using `nf-core download`, e.g.:

```bash
nf-core download genomic-medicine-sweden/nallo -r 0.3.2
```

The [offline section](https://nf-co.re/docs/usage/offline#nextflow) from the nf-core docs should be followed for more information about offline usage.
