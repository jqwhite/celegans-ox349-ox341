# Source index

[Overview](../README.md) · [Reconstruction](reconstruction.md) · [Sequencing inventory](sequencing.md) · [Presentation search](presentations.md)

These identifiers refer to records in two surviving copies of the Jorgensen lab archive. The tables give filenames or descriptive titles and the specific observations used here. They preserve the numbering of the private source index. Copies, templates and plans are included because each can be mistaken for an additional experiment.

The public files include selected [sequence excerpts](../evidence/archive-models.fa), [CLC calls](../evidence/historical-calls.json), [run summaries](../evidence/sequencing.json), [reference data](../analysis/README.md#reference-snapshot) and the [behavioral figure](../figures/heidelberg-2012.png). Most original documents remain offline. Claims based only on those documents depend on this transcription.

## Mapping

ID | Record | What to look for
--- | --- | ---
S01 | *Mapping mutants for gender-specific social behaviors*, Eliott Davidson, Jamie White and Erik M. Jorgensen, draft dated 1 May 2006 | Clonal F2 screen, control behaviors, map intervals and the possible chromosome III enhancer of *ox349*.
S02 | Attraction and avoidance mutant allele chart | Sheet1, rows 8–19 (*ox341*) and 42–53 (*ox349*). Cell F17 records removal of *him-5* from *ox341*. Also records outcrosses and other phenotypes.

## ox349 sequence

ID | Record | What to look for
--- | --- | ---
S03 | `ox349 X contig SNP Region.xls` | X contig SNP Detection Table, A19:P19. The *pdk-1* entry gives 22/22, separate consensus and reference positions and the earlier Ala → Val annotation.
S04 | `pdk-1_spliced.dna` | Predicted wild-type coding model, 13 January 2010. Includes the terminal stop, 1,899 nt in total.
S05 | `_ox349_earlystop.dna` | Paired model with C>T at base 1,570. A predicted sequence, derived from the call.
S06 | `X-1326350_1326449.dna` | Historical 100-base genomic interval. Base 73 is marked. The filename uses historical coordinates.
S16 | `new_ox349_V contig SNP Detection Table.numbers` | A594:K594. Cell B594 identifies *him-5*. Old V:14,091,451 G>A, 6/6.

## ox349 rescue

The dates below identify the records. S08–S13 form pairs of key and score sheet by date.

ID | Record | What to look for
--- | --- | ---
S26 | `AvoidanceExperimentsNeeded_20120214.pages` | Further *ox349* male avoidance and *pdk-1(sa680)* assays proposed on 14 February 2012.
S07 | `pSAM79 pdk-1 [4-3].ape` | 5 September 2012 design and neighboring pSAM76–78 component files.
S08 | `Rescue_130130_Key.numbers` | Describes cloning and injection of the *pdk-1* genomic region. Result tables unfilled.
S09 | `Rescue_130211_Key.numbers` | Strain key and assay setup. No completed outcome located.
S10 | `Rescue_130212_Key.numbers` | Strain key and unfilled tables. Compare S13–S15.
S11 | `Rescue_130130_Score.numbers` | Plate identifiers and score template.
S12 | `Rescue_130211_Score.numbers` | Plate identifiers and score template.
S13 | `Rescue_130212_Score.numbers` | Attraction and avoidance tables with blank scoring fields. Saved preview checked visually.
S14 | `Rescue_130212_Photos` | 193 JPEGs, DSCF9515–9707, including labels. Metadata gives 13 February 2013.
S15 | `DSCF9515.JPG` | Title card in S14 identifies *ox349* rescue with *pdk-1* and gives 13 February 2013.

## ox341 candidates

ID | Record | What to look for
--- | --- | ---
S27 | *R06B10.2* Sanger sequence folder, 1 December 2006 | FASTA and AB1 files. Chromatograms were not reinterpreted or used to assign a lesion.
S17 | `ox341_SNPs.rtf` | Two substitutions and two single-base deletions on III. Four neighboring sequences appear as `S17_*` in the public FASTA.
S18 | `III-1022578-1032578_rc.ape` | Historical reverse-complement reference, 10,001 bases. The deletion feature marks base 3,810. Annotations include *E_BE45912.2*, *Y34F4.5* and *Y34F4.4*.
S19 | `GeneHunt_090529a.pages` | Gene prediction and sequence similarity around the proposed deletion. Transcript structure remained a hypothesis.
S23 | Common chromosome III SNPs, comparison list 1 | Sheet1 A8:F8, old III:1,323,866 G>A, 8/8.
S24 | Common SNPs, comparison list 2 | Sheet1 row 276, same position and change, 5/5.
S28 | `ox341 region.ape`, 2012 | Design retains the historical extra C. Physical clone sequence unverified.
S20 | `pSAM80 ox341 [4-3].ape` | 5 November 2012 design annotated for *Y34F4.5*. Component files pSAM97–99 nearby.
S21 | `Rescue_130117_Key.numbers` | Notes and Key table describe four lines, poor movement, failed control avoidance and the inability to interpret rescue.
S22 | `Rescue_130123_Key.numbers` | The internal `index.xml` checksum matches S21. No second result inferred.

## CLC tables

The [six transcribed calls](../evidence/historical-calls.json) use 1-based **data rows excluding the header**. This accounts for the one-row offset between C02 and the spreadsheet S16. Positions in the keys refer to the historical reference. A dash denotes a deletion and `null` indicates an unavailable consensus position.

ID | Record | Entry used
--- | --- | ---
C01 | `X contig SNP Detection Table.clc` | *ox349*, data row 70, *pdk-1*, 25/25.
C02 | `V contig SNP Detection Table.clc` | *ox349*, data row 593, *him-5*, 6/6.
C03 | `Contig table (7 contigs) ox341 SNP table.clc` | Data rows 252–253, the III substitutions at 857,717 and 1,323,866.
C04 | `ox341 DIP ChrIII.clc` | Data rows 13–14, the one-base deletions at 1,028,769 and 1,153,121.
S25 | `Assembly report for ox341.clc` | Single-read length and matched and unmatched totals. Compare the [four collection headers](sequencing.md#ox341).

## Presentations

ID | Presentation or asset | Entry used
--- | --- | ---
P03 | Ascona, September 2007 | Slide 108 names both mutants and describes cloning in progress.
P04 | GRC, August 2008 | Slide 187 gives the same status.
P05 | Jorgensen group meeting, January 2009 | Slide 2 lists both projects.
P02 | Nencki draft, 30 November 2012 | Slide 24, general cloning illustration and speaker notes.
P01 | Heidelberg, 14 December 2012 | Slide 31, general illustration. Slides 71–72, behavioral comparison.
P06 | `-0.50.51.0-1.00-2.pdf` inside P01 | Original two-panel graphic. The [figure note](presentations.md#how-the-figure-was-identified) gives its checksum, slide association and limitations.

## Later recollections

Jamie White identified ENU as the mutagen, recalled difficulties preparing the rescue construct and suggested that scores may have been kept on paper. He clarified that the cloning illustration was generic. These recollections are distinguished from contemporaneous records in the [discussion](discussion.md). No conclusion about the present availability of strains or constructs follows from the file inventory.
