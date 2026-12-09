include { SVDB_QUERY                      } from '../../../modules/nf-core/svdb/query/main'
include { ENSEMBLVEP_VEP as ENSEMBLVEP_SV } from '../../../modules/nf-core/ensemblvep/vep/main'

workflow ANNOTATE_SVS {
    take:
    ch_vcf                // channel: [mandatory] [ val(meta), path(vcf) ]
    ch_fasta              // channel: [mandatory] [ val(meta), path(fasta) ]
    ch_sv_dbs             // channel: [mandatory] [ val(meta), path(csv) ]
    ch_vep_cache          // channel: [mandatory] [ val(meta), path(cache) ]
    val_vep_cache_version // string: [mandatory] default: 116
    ch_vep_extra_files    // channel: [mandatory] [ path(files) ]
    ch_vep_options_sv     // channel: [mandatory] val(options) VEP options from the --vep_files samplesheet for SVs

    main:
    ch_svdb_in = ch_sv_dbs.multiMap { filename, in_freq_info_key, in_allele_count_info_key, out_freq_info_key, out_allele_count_info_key ->
        vcf_dbs: filename
        in_frqs: in_freq_info_key
        in_occs: in_allele_count_info_key
        out_frqs: out_freq_info_key
        out_occs: out_allele_count_info_key
    }

    // Annotate with SVDB VCF "databases"
    SVDB_QUERY(
        ch_vcf,
        ch_svdb_in.in_occs.toList(),
        ch_svdb_in.in_frqs.toList(),
        ch_svdb_in.out_occs.toList(),
        ch_svdb_in.out_frqs.toList(),
        ch_svdb_in.vcf_dbs.toList(),
        [],
    )

    ENSEMBLVEP_SV(
        // VEP options are passed through meta to ext.args, and removed from meta after annotation
        SVDB_QUERY.out.vcf.combine(ch_vep_options_sv).map { meta, vcf, options -> [meta + [vep_options: options], vcf, []] },
        "GRCh38",
        "homo_sapiens",
        val_vep_cache_version,
        ch_vep_cache,
        ch_fasta,
        ch_vep_extra_files,
        [[], []],
    )

    emit:
    vcf = ENSEMBLVEP_SV.out.vcf.map { meta, vcf -> [meta.findAll { key, _value -> key != 'vep_options' }, vcf] } // channel: [ val(meta), path(vcf) ]
    tbi = ENSEMBLVEP_SV.out.tbi.map { meta, tbi -> [meta.findAll { key, _value -> key != 'vep_options' }, tbi] } // channel: [ val(meta), path(tbi) ]
}
