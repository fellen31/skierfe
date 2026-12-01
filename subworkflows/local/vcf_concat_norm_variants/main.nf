include { BCFTOOLS_CONCAT                             } from '../../../modules/nf-core/bcftools/concat/main'
include { BCFTOOLS_NORM as BCFTOOLS_NORM_SINGLESAMPLE } from '../../../modules/nf-core/bcftools/norm/main'
include { VCFEXPRESS                                  } from '../../../modules/nf-core/vcfexpress/main'

//
// Workflow to concatenate and normalize variants
//
workflow VCF_CONCAT_NORM_VARIANTS {
    take:
    ch_vcfs               // channel: [mandatory] [ val(meta), path(vcf) ]
    ch_fasta              // channel: [mandatory] [ val(meta), path(fasta) ]
    variant_caller        // string: variant caller to tag the variants with, e.g. "deepvariant"
    ch_vcfexpress_prelude // path: [mandatory] lua file

    main:
    BCFTOOLS_CONCAT(
        ch_vcfs.map { meta, vcfs -> [meta, vcfs, []] }
    )

    // Add caller information to meta so vcfexpress can add the FOUND_IN tag based on sv_caller
    ch_vcfexpress_input = BCFTOOLS_CONCAT.out.vcf.map { meta, vcf ->
        [meta + [sv_caller: variant_caller], vcf]
    }

    VCFEXPRESS(
        ch_vcfexpress_input,
        ch_vcfexpress_prelude,
        'bcf.gz',
    )

    // Remove added caller information in meta
    ch_bcftools_norm_input = VCFEXPRESS.out.vcf.map { meta, vcf ->
        [meta - meta.subMap('sv_caller'), vcf, []]
    }

    BCFTOOLS_NORM_SINGLESAMPLE(
        ch_bcftools_norm_input,
        ch_fasta,
    )

    emit:
    vcf                 = BCFTOOLS_NORM_SINGLESAMPLE.out.vcf   // channel: [ val(meta), path(vcf) ]
    index               = BCFTOOLS_NORM_SINGLESAMPLE.out.index // channel: [ val(meta), path(tbi/csi) ]
    bcftools_concat_vcf = BCFTOOLS_CONCAT.out.vcf              // channel: [ val(meta), path(vcf) ]
}
