# nf-core/spatialaxe: QC

## Introduction

This document describes the QC reports produced by the pipeline.

> [!NOTE]
> This is a work in progress.

## QC methods overview

The pipeline is built using [Nextflow](https://www.nextflow.io/) and inspects the quality of the data using the following methods:

- [MultiQC Xenium Extra Plugin](https://github.com/MultiQC/xenium-extra)
- [OPT](https://github.com/JEFworks-Lab/off-target-probe-tracker)
- [spoQC](https://spoqc.readthedocs.io/en/latest/index.html)
- [ResolVI](https://docs.scvi-tools.org/en/1.3.3/user_guide/models/resolvi.html)

## MultiQC Xenium Extra Plugin

## OPT

## spoQC

A full description of the report can be found here:

- [Base report](https://spoqc.readthedocs.io/en/latest/output_report.html)
- [Additional report](https://spoqc.readthedocs.io/en/latest/output_report_additional.html)

## ResolVI

ResolVI denoises the gene expression of the segmented cells. A full description of the method can be found in the [scvi-tools user guide](https://docs.scvi-tools.org/en/1.3.3/user_guide/models/resolvi.html).
