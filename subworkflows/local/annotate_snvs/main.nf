include { ANNOTATE_CADD                    } from '../annotate_cadd/main'
include { BCFTOOLS_VIEW                    } from '../../../modules/nf-core/bcftools/view/main'
include { ECHTVAR_ANNO                     } from '../../../modules/nf-core/echtvar/anno/main'
include { ENSEMBLVEP_VEP as ENSEMBLVEP_SNV } from '../../../modules/nf-core/ensemblvep/vep/main'
include { HTSLIB_BGZIPTABIX                } from '../../../modules/nf-core/htslib/bgziptabix/main'

workflow ANNOTATE_SNVS {
    take:
    ch_vcf                   // channel: [mandatory] [ val(meta), path(vcf) ]
    ch_echtvar_databases     // channel:  [optional] [ val(meta), path(db) ]
    ch_fasta                 // channel: [mandatory] [ val(meta), path(fasta) ]
    ch_fai                   // channel: [mandatory] [ val(meta), path(fai) ]
    ch_vep_cache             // channel: [mandatory] [ val(meta), path(cache) ]
    val_vep_cache_version    //  string: [mandatory] default: 116
    ch_vep_extra_files       // channel: [mandatory] [ path(files) ]
    annotate_cadd            //    bool: [mandatory] should CADD be used to annotate indels
    annotate_echtvar         //    bool: [mandatory] should echtvar be used to annotate variants
    ch_cadd_header           // channel:  [optional] [ path(txt) ]
    ch_cadd_resources        // channel:  [optional] [ val(meta), path(annotation) ]
    ch_cadd_prescored_indels // channel:  [optional] [ val(meta), path(prescored) ]
    pre_vep_filter           //    bool: [mandatory] should filtering be done before annotating with CADD and VEP

    main:
    // Annotate with chosen databases
    if (annotate_echtvar) {
        ECHTVAR_ANNO(
            ch_vcf,
            ch_echtvar_databases,
            'bcf.gz',
        )

        HTSLIB_BGZIPTABIX(
            ECHTVAR_ANNO.out.vcf.map { meta, vcf -> [meta, vcf, [], []] },
            'compress',
            true,
            'bcf',
        )
    }

    // Allows for filtering before annotating with VEP
    if (pre_vep_filter) {
        ch_bcftools_view_input = (annotate_echtvar ? ECHTVAR_ANNO.out.vcf : ch_vcf).map { meta, vcf -> [meta, vcf, []] }

        BCFTOOLS_VIEW(
            ch_bcftools_view_input,
            [],
            [],
            [],
        )
    }

    //
    // Annotating with CADD
    //
    // If we don't have an index the subworkflow will create one, but needs to join on meta to create a [ meta, vcf, [] ] channel
    if (annotate_cadd) {
        ANNOTATE_CADD(
            ch_fai,
            pre_vep_filter ? BCFTOOLS_VIEW.out.vcf : annotate_echtvar ? ECHTVAR_ANNO.out.vcf : ch_vcf,
            pre_vep_filter ? BCFTOOLS_VIEW.out.index : ch_vcf.map { meta, _vcf -> [meta, []] },
            ch_cadd_header,
            ch_cadd_resources,
            ch_cadd_prescored_indels,
        )
    }

    ch_vep_in = (annotate_cadd ? ANNOTATE_CADD.out.vcf : pre_vep_filter ? BCFTOOLS_VIEW.out.vcf : annotate_echtvar ? ECHTVAR_ANNO.out.vcf : ch_vcf).map { meta, vcf -> [meta, vcf, []] }

    // Always annotate with VEP
    ENSEMBLVEP_SNV(
        ch_vep_in,
        "GRCh38",
        "homo_sapiens",
        val_vep_cache_version,
        ch_vep_cache,
        ch_fasta,
        ch_vep_extra_files,
        [[], []],
    )

    emit:
    vep_annotated_vcf     = ENSEMBLVEP_SNV.out.vcf
    vep_annotated_tbi     = ENSEMBLVEP_SNV.out.tbi
    echtvar_annotated_vcf = annotate_echtvar ? HTSLIB_BGZIPTABIX.out.output : channel.empty()
    echtvar_annotated_tbi = annotate_echtvar ? HTSLIB_BGZIPTABIX.out.index : channel.empty()
}
