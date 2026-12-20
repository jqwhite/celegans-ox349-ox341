# Reconstructing the cloning

[Overview](../README.md) · [Source index](sources.md) · [Discussion](discussion.md)

## The screen and the map

The question was whether male attraction to hermaphrodite pheromone and hermaphrodite avoidance of it could be separated genetically. Jamie White recalls using ENU. A May 2006 abstract describes the clonal F2 screen, the secondary assays and the mapping. Both strains filled their sensory neurons with dye and avoided copper. Both also showed defects in high-osmolarity avoidance, mild in *ox349* and strong in *ox341*. These observations qualify any claim of pheromone specificity. [S01–S02](sources.md#mapping)

Linkage to GFP insertions and bulk-segregant SNP mapping against CB4856 placed *ox349* on X and *ox341* on III. The allele chart records four outcrosses for *ox349* and eight for *ox341*. The 2007 and 2008 presentations describe cloning as in progress. Both lines were still active projects at a January 2009 group meeting. The [Solexa records](sequencing.md) date from 2009. [P03–P05](sources.md#presentations)

Throughout this account, **historical reference positions**, CLC **consensus positions**, and **WBcel235 positions** refer to different coordinate systems. Coordinates are 1-based. Endpoints are inclusive. The old assembly release has not been established here. Each comparison uses its own sequence anchor.

## ox349

### The X-linked candidate

The original mapping had an unusually broad interval on the left arm of X and evidence for an enhancer on III. The 2006 abstract proposed genotyping recombinants before behavioral scoring to control chromosome III. The surviving records do not establish that this resolved the modifier. The chart also mentions posture, body length and slightly slow growth. [S01–S02](sources.md#mapping)

Two analysis outputs identify the same substitution in *pdk-1* (H42K12.1, WBGene00003965). The X shortlist reports 22 T calls in 22 reads at old X:1,326,423 C>T. The CLC table reports 25/25 at the same reference position, with consensus position 1,298,766. The counts come from different analyses of the sequencing project and cannot be pooled as independent evidence. [S03](sources.md#ox349-sequence) · [C01](sources.md#clc-tables)

The spreadsheet had labeled the change Ala → Val. Two spliced models dated 13 January 2010 tell a different story. Both are 1,899 bases long, including the terminal stop. Their only difference is base 1,570, which changes CAG to TAG. The saved 100-base genomic window marks base 73. It matches WBcel235 X:1,326,355–1,326,454 exactly, placing the marked C at **X:1,326,427**. [S04–S06](sources.md#ox349-sequence)

| *pdk-1* transcript | Normal length | Coding change | Predicted consequence |
| --- | ---: | --- | --- |
| H42K12.1a.1, matching the historical model at this site | 632 aa | c.1570C>T | p.Gln524Ter |
| H42K12.1b.1, canonical in the saved annotation | 636 aa | c.1582C>T | p.Gln528Ter |

These are two descriptions of one genomic substitution. Both predict loss of the final 109 residues if a truncated protein is made. Protein abundance, residual activity and null status remain unknown. [Transcript snapshot](../evidence/reference/pdk-1.json) · [How to reproduce the calculations](../analysis/README.md)

Two surviving FASTQ lanes corroborate that the sequenced strain carried this change. With 20 exact bases required on either side, five reads in each lane supported T and none supported C. These ten matches are a subset of the original data. This check cannot establish that the variant caused the behavior. [Read counts and search limits](sequencing.md#targeted-read-check)

### The behavioral comparison

A February 2012 note asked about additional *pdk-1(sa680)* assays and avoidance in *ox349* males. By December, a [figure prepared for Heidelberg](presentations.md) compared both strains with wild type. The label *pdk-1(ox349)* shows how the candidate was being interpreted then. Males of both mutant groups showed qualitatively less attraction and more avoidance than wild-type males. Hermaphrodites showed substantial avoidance across all three groups. The figure lacks the counts needed to quantify uncertainty. [S26](sources.md#ox349-rescue) · [P01 and P06](sources.md#presentations)

### Where rescue testing stopped in the record

The September 2012 files include pSAM76–78 and the assembled pSAM79 design. The subsequent keys say that the *pdk-1* genomic region was cloned and injected into the *ox349* background. This establishes that the project progressed to rescue testing. A design file alone cannot verify the sequence of the injected material. [S07–S10](sources.md#ox349-rescue)

Keys and score sheets survive for 30 January, 11 February and 12 February 2013. The score fields reviewed were blank. The last folder contains 193 JPEGs, including labels and plate images. The title card and photo metadata both give **13 February 2013**. The image count gives no sample size. The photos have not been rescored. Paper scores may survive, according to later recollection. [S11–S15](sources.md#ox349-rescue)

**Assessment.** A premature stop in *pdk-1* is well supported in the sequenced strain. The mapping and second allele make it a strong candidate. The reviewed record contains no conclusive rescue, complementation or segregation result establishing that this substitution accounts for the phenotype. The effect of the chromosome III background remains open.

## him-5

The attraction screen used a *him-5* background. The chromosome V table labels a G>A substitution at old V:14,091,451 as *him-5*, with six supporting reads out of six. The consensus coordinate was 13,959,895. [S16](sources.md#ox349-sequence) · [C02](sources.md#clc-tables)

[Meneely and colleagues (2012)](https://pmc.ncbi.nlm.nih.gov/articles/PMC3316641/) identified *him-5* as D1086.4 (WBGene00001864). The *e1490* lesion alters the splice acceptor at the end of intron 3. The distinct allele *e1467* affects the start codon.

In the [saved D1086.4a.1 model](../evidence/reference/him-5.json), exon 4 begins at V:14,091,473. The expected change at **WBcel235 V:14,091,472 G>A** converts AG to AA. Three reads met the same exact-flank criterion, one in lane 6 and two in lane 8. All three carried A. This supports the expected *him-5(e1490)* background. It cannot independently authenticate the strain or assign the attraction phenotype. The allele chart explicitly records outcrossing *him-5* away from *ox341*. [S02](sources.md#mapping)

## ox341

### Which gene was being pursued?

The 2006 interval was approximately −25 to −22.4 map units on III, estimated then to contain about 40 genes. The four-call shortlist included two substitutions and two one-base deletions. Most of the subsequent sequence work centered on a C deletion at old III:1,028,769. [S01](sources.md#mapping) · [S17–S19](sources.md#ox341-candidates)

An annotated reverse-complement sequence marks the putative deletion among the historical models *E_BE45912.2*, *Y34F4.5* and *Y34F4.4*. Gene prediction work and the later pSAM80 construct point to this region. A rescue note described a proposed TRP-like channel. That was a working hypothesis. The [WBcel235 region annotation](https://rest.ensembl.org/overlap/region/caenorhabditis_elegans/III:1020000-1040000?feature=gene) used here lists *Y34F4.5* and *E_BE45912.2* as separate, overlapping models with uncharacterized products. [S19–S21](sources.md#ox341-candidates)

### The reference comparison

After orienting the historical reference in chromosome order, removing one C makes **all 10,000 remaining bases** identical to N2 WBcel235 III:1,022,591–1,032,590. Two adjacent Cs give equivalent historical descriptions at 1,028,769 and 1,028,770. The 72-base sequence beside the original call also matches WBcel235 exactly. [Sequence inputs](../evidence/archive-models.fa) · [Comparison method](../analysis/README.md)

The result undermines the case for a mutant-specific deletion. It leaves open whether the older reference was discrepant or whether the actual parental stock differed from today's reference. The 2012 region design still includes the extra C. Its sequence cannot settle the parental genotype. [S18 and S28](sources.md#ox341-candidates)

| Historical call on III | CLC support | Reassessment against WBcel235 |
| --- | ---: | --- |
| 857,717 G>A | 53/53 | The 111-base sequence has one mismatch, at III:857,729. In *K02F3.12* the change is synonymous, TTG → TTA (p.Leu352= in a.1, p.Leu329= in b.1). Functional effects remain possible. |
| 1,028,769 delC | 10/10 | The putative deletion gives the reference sequence across the full interval. |
| 1,153,121 delT | 8/8 | The saved 90 bases match III:1,153,098–1,153,187. This short match alone cannot resolve the indel as confidently as the 10 kb comparison. |
| 1,323,866 G>A | 6/6 | The 102 bases match III:1,323,830–1,323,931. The change also appears in two archived comparison lists, 8/8 and 5/5. |

These are the four calls selected in the historical shortlist. The reconstruction did not search the entire genome for a replacement candidate. [S17, S23, S24](sources.md#ox341-candidates) · [C03–C04](sources.md#clc-tables) · [Historical table entries](../evidence/historical-calls.json)

### The rescue controls

The 17 January 2013 key describes four histone-GFP-marked lines, A, I, E and D. The animals moved poorly, and N2 hermaphrodites failed to show the expected avoidance. The notes raise wet plates as one possibility. A second key bearing a 23 January filename contains identical internal document XML. It contributes no independent replicate. [S21–S22](sources.md#ox341-candidates)

**Assessment.** The experiment was inconclusive. Neither a positive nor a negative rescue result can be inferred. No causal gene has been established for *ox341*. The four preserved CLC collections may permit reassessment if their read data can be recovered. [What survives](sequencing.md#ox341)
