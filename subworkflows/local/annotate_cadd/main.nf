//
// A subworkflow to annotate snvs
//

include { BCFTOOLS_ANNOTATE as ANNOTATE_INDELS } from '../../../modules/nf-core/bcftools/annotate/main'
include { BCFTOOLS_ANNOTATE as RENAME_CHRNAMES } from '../../../modules/nf-core/bcftools/annotate/main'
include { BCFTOOLS_VIEW                        } from '../../../modules/nf-core/bcftools/view/main'
include { CADD                                 } from '../../../modules/nf-core/cadd/main'
include { GAWK as REFERENCE_TO_CADD_CHRNAMES   } from '../../../modules/nf-core/gawk/main'
include { GAWK as CADD_TO_REFERENCE_CHRNAMES   } from '../../../modules/nf-core/gawk/main'
include { HTSLIB_BGZIPTABIX as TABIX_CADD      } from '../../../modules/nf-core/htslib/bgziptabix/main'

workflow ANNOTATE_CADD {
    take:
    ch_fai                   // channel: [mandatory] [ val(meta), path(fai) ]
    ch_vcf                   // channel: [mandatory] [ val(meta), path(vcfs) ]
    ch_index                 // channel: [optional]  [ val(meta), path(tbis) ]
    ch_header                // channel: [mandatory] [ val(meta), path(txt) ]
    ch_cadd_resources        // channel: [mandatory] [ val(meta), path(dir) ]
    ch_cadd_prescored_indels // channel: [mandatory] [ val(meta), path(dir) ]

    main:
    REFERENCE_TO_CADD_CHRNAMES(
        ch_fai.map { meta, fai -> [meta, fai, 'txt'] },
        [],
        false,
    )

    CADD_TO_REFERENCE_CHRNAMES(
        ch_fai.map { meta, fai -> [meta, fai, 'txt'] },
        [],
        false,
    )

    ch_rename_chrnames_in = ch_vcf
        .join(ch_index, failOnMismatch: true, failOnDuplicate: true)
        .map { meta, vcf, tbi -> [meta, vcf, tbi, [], [], [], []] }
        .combine(REFERENCE_TO_CADD_CHRNAMES.out.output.map { _meta, txt -> txt })

    RENAME_CHRNAMES(
        ch_rename_chrnames_in
    )

    BCFTOOLS_VIEW(
        RENAME_CHRNAMES.out.vcf.map { meta, vcf -> [meta, vcf, []] },
        [],
        [],
        [],
    )

    CADD(BCFTOOLS_VIEW.out.vcf, ch_cadd_resources, ch_cadd_prescored_indels)

    TABIX_CADD(
        CADD.out.tsv.map { meta, tsv -> [meta, tsv, [], []] },
        'compress',
        true,
        'tsv',
    )

    ch_annotate_indels_in = RENAME_CHRNAMES.out.vcf
        .join(TABIX_CADD.out.output, failOnMismatch: true, failOnDuplicate: true)
        .join(TABIX_CADD.out.index, failOnMismatch: true, failOnDuplicate: true)
        .map { meta, vcf, annotations, annotations_index -> [meta, vcf, [], annotations, annotations_index, []] }
        .combine(ch_header.map { _meta, header -> header })
        .combine(CADD_TO_REFERENCE_CHRNAMES.out.output.map { _meta, txt -> txt })

    ANNOTATE_INDELS(
        ch_annotate_indels_in
    )

    emit:
    vcf = ANNOTATE_INDELS.out.vcf   // channel: [ val(meta), path(vcf) ]
    tbi = ANNOTATE_INDELS.out.index // channel: [ val(meta), path(tbi) ]
}
