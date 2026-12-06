
process RESOLVI {
    tag "${meta.id}"
    label 'process_medium'

    container "${ workflow.containerEngine == 'singularity' && !task.ext.singularity_pull_docker_container ?
        'https://community-cr-prod.seqera.io/docker/registry/v2/blobs/sha256/3a/3ad3d0e4f3ecb02f92d1538ed9b8bf9a11a475ded38e09a861fef26e18d2ca9e/data' :
        'community.wave.seqera.io/library/python_pip_anndata_numcodecs_pruned:3e1b36665016a671' }"

    input:
    tuple val(meta), path(spatialdata)

    output:
    tuple val(meta), path("${prefix}.resolvi.zarr"), emit: spatialdata
    tuple val("${task.process}"), val('scviva-tools'), eval("python -c 'import scviva; print(scviva.__version__)'"), topic: versions, emit: versions_scviva

    script:
    def args = task.ext.args ?: ''
    prefix = task.ext.prefix ?: "${meta.id}"

    // Exit if running this module with -profile conda / -profile mamba
    if (workflow.profile.tokenize(',').intersect(['conda', 'mamba']).size() >= 1) {
        error("RESOLVI module does not support Conda. Please use Docker / Singularity / Podman instead.")
    }

    """
    resolvi.py \\
        --input "${spatialdata}" \\
        --output "${prefix}.resolvi.zarr" \\
        ${args}
    """

    stub:
    // Exit if running this module with -profile conda / -profile mamba
    if (workflow.profile.tokenize(',').intersect(['conda', 'mamba']).size() >= 1) {
        error("RESOLVI module does not support Conda. Please use Docker / Singularity / Podman instead.")
    }
    
    prefix = task.ext.prefix ?: "${meta.id}"
    """
    mkdir -p "${prefix}.resolvi.zarr"
    touch "${prefix}.resolvi.zarr/zarr.json"
    """
}
