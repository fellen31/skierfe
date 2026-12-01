/*
 * Workflow to call mitochondrial variants
 */

include { BCFTOOLS_REHEADER                   } from '../../../modules/nf-core/bcftools/reheader/main'
include { BCFTOOLS_VIEW as BCFTOOLS_VIEW_MITO } from '../../../modules/nf-core/bcftools/view/main'
include { COLLAPSE_MITOCHONDRIAL_GT           } from '../../../modules/local/collapse_mitochondrial_gt/main'
include { DEEPVARIANT_RUNDEEPVARIANT          } from '../../../modules/nf-core/deepvariant/rundeepvariant/main'
include { GAWK as GAWK_STRIP_CONTIG_HEADER    } from '../../../modules/nf-core/gawk/main'
include { MITORSAW_HAPLOTYPE                  } from '../../../modules/nf-core/mitorsaw/haplotype/main'

workflow CALL_MITOCHONDRIAL_VARIANTS {
    take:
    ch_bam_bai           // channel: [val(meta), path(bam), path(bai)]
    ch_fasta             // channel: [val(meta), path(fasta)]
    ch_fai               // channel: [val(meta), path(fai)]
    ch_par_bed           // channel: [val(meta), path(bed)]  – PAR regions (deepvariant)
    ch_mitochondrial_bed // channel: [val(meta), path(bed)]  – mitochondrial interval (deepvariant)
    ch_snv_call_regions  // channel: [val(meta), path(bed)]  – SNV call regions
    ch_sv_call_regions   // channel: [val(meta), path(bed)]  – structural variant call regions
    mitochondrial_caller // string

    main:
    ch_fasta_fai = ch_fasta
        .join(ch_fai)
        .collect()

    if (mitochondrial_caller == "mitorsaw") {
        MITORSAW_HAPLOTYPE(
            ch_bam_bai,
            ch_fasta_fai,
            [],
            [],
        )

        ch_vcf = MITORSAW_HAPLOTYPE.out.vcf
        ch_tbi = MITORSAW_HAPLOTYPE.out.tbi
    }
    else if (mitochondrial_caller == "deepvariant") {

        /*
         * Add the mitochondrial BED to every sample, skip if BED is empty. We do not want to run Deepvariant with an empty bed.
         * The BED can be empty if there is no chrM region in the original BED processed in SCATTER_GENOME
         */
        ch_deepvariant_in = ch_bam_bai
            .combine(ch_mitochondrial_bed)
            .filter { _bam_meta, _bam, _bai, _mitochondrial_meta, bed -> bed.size() > 0 }
            .map { bam_meta, bam, bai, mitochondrial_meta, bed ->
                [bam_meta + [genome: mitochondrial_meta.genome, num_intervals: mitochondrial_meta.num_intervals], bam, bai, bed]
            }

        DEEPVARIANT_RUNDEEPVARIANT(
            ch_deepvariant_in,
            ch_fasta,
            ch_fai,
            [[], []],
            ch_par_bed,
        )

        ch_vcf = DEEPVARIANT_RUNDEEPVARIANT.out.vcf ?: channel.empty()
        ch_tbi = DEEPVARIANT_RUNDEEPVARIANT.out.vcf_index ?: channel.empty()
    }

    /*
     * Split VCF into SNVs/small indels and SVs for callers that produce both. The logic is in the config.
     * Deepvariant is SNV-only, so no split is needed.
     */
    if (mitochondrial_caller != "deepvariant") {

        /*
         * Mitochondrial-specific callers produce VCFs with only ##contig=<ID=chrM> in the header.
         * bcftools reheader --fai only appends missing contigs — it does not replace existing ones.
         * So we first strip all ##contig lines with GAWK, then reheader FAI
         * This ensures all contigs appear in reference order so the downstream sort places chrM correctly.
         */

        GAWK_STRIP_CONTIG_HEADER(
            ch_vcf.map { meta, vcf -> [meta, [vcf], 'vcf'] },
            [],
            false,
        )

        BCFTOOLS_REHEADER(
            GAWK_STRIP_CONTIG_HEADER.out.output.map { meta, vcf -> [meta, vcf, [], []] },
            ch_fai.collect(),
        )

        /*
         * Mitorsaw reports one GT entry per detected mitochondrial haplotype (e.g. `1|1|1|1|1`
         * or `0|0|0|1|0`), which is not a standard diploid genotype and breaks interoperability
         * with the rest of the pipeline. Collapse it to 0/0, 0/1 or 1/1 based on whether the ALT
         * allele is absent, present in some, or present in all haplotypes.
         */
        COLLAPSE_MITOCHONDRIAL_GT(BCFTOOLS_REHEADER.out.vcf)

        /*
         * Use ch_snv/sv_call_regions to filter the mitochondrial caller's SNV/SV output directly via
         * bcftools view --regions-file
         */
        ch_call_regions = ch_snv_call_regions
            .map { _meta, bed -> ['snv', bed] }
            .mix(ch_sv_call_regions.map { _meta, bed -> ['sv', bed] })

        ch_bcftools_view_input = COLLAPSE_MITOCHONDRIAL_GT.out.vcf
            .join(COLLAPSE_MITOCHONDRIAL_GT.out.tbi)
            .flatMap { meta, vcf, tbi ->
                [
                    ['snv', meta + [variant_type: "snv"], vcf, tbi],
                    ['sv', meta + [variant_type: "sv"], vcf, tbi],
                ]
            }
            .combine(ch_call_regions, by: 0)
            .multiMap { _type, meta, vcf, tbi, bed ->
                vcf_tbi: [meta, vcf, tbi]
                bed: bed
            }

        BCFTOOLS_VIEW_MITO(
            ch_bcftools_view_input.vcf_tbi,
            ch_bcftools_view_input.bed,
            [],
            [],
        )

        ch_mito_vcf_split = BCFTOOLS_VIEW_MITO.out.vcf.branch { meta, _vcf ->
            snv: meta.variant_type == "snv"
            sv: meta.variant_type == "sv"
        }

        ch_mito_tbi_split = BCFTOOLS_VIEW_MITO.out.index.branch { meta, _tbi ->
            snv: meta.variant_type == "snv"
            sv: meta.variant_type == "sv"
        }

        ch_snv_vcf = remove_variant_type_from_meta(ch_mito_vcf_split.snv)
        ch_snv_tbi = remove_variant_type_from_meta(ch_mito_tbi_split.snv)
        ch_sv_vcf = remove_variant_type_from_meta(ch_mito_vcf_split.sv)
        ch_sv_tbi = remove_variant_type_from_meta(ch_mito_tbi_split.sv)
    }
    else {
        ch_snv_vcf = ch_vcf
        ch_snv_tbi = ch_tbi
        ch_sv_vcf = channel.empty()
        ch_sv_tbi = channel.empty()
    }

    emit:
    mitochondrial_snv_vcf = ch_snv_vcf // channel: [val(meta), path(vcf)]
    mitochondrial_snv_tbi = ch_snv_tbi // channel: [val(meta), path(tbi)]
    mitochondrial_sv_vcf  = ch_sv_vcf  // channel: [val(meta), path(vcf)]
    mitochondrial_sv_tbi  = ch_sv_tbi  // channel: [val(meta), path(tbi)]
}

def remove_variant_type_from_meta(channel) {
    channel.map { meta, file -> [meta - meta.subMap('variant_type'), file] }
}
