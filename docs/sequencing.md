# What survived of the Solexa runs

[Overview](../README.md) · [Cloning reconstruction](reconstruction.md) · [Analysis guide](../analysis/README.md)

The archive contains two kinds of sequencing records. The *ox349* files could be read end to end. For *ox341* the number of reads could be recovered from the collection headers. The two totals have different evidentiary weight.

## ox349

Both lane files were stored as plain text. The extension concealed their FASTQ format. The archive also contains CLC imports, assemblies and variant tables.

| Original file | Bytes | Reads | Length |
| --- | ---: | ---: | ---: |
| `run23_lane6.ox349.txt` | 3,007,121,640 | 14,079,801 | 76 nt |
| `run23_lane8_ox349.txt` | 2,648,001,226 | 12,395,067 | 76 nt |
| **Total** | **5,655,122,866** | **26,474,868** | |

Every four-line record had an `@` header, a `+` separator and equal sequence and quality lengths. Both files ended on complete records. The first full pass on 2 November 2026 and a second pass while preparing this repository gave the same SHA-256 values and site counts. No original sequencing-center checksum was available for comparison.

| Lane | SHA-256 of the archived file |
| --- | --- |
| 6 | `58fb6b198be3bec78beff79e4933e8f71d42553ed6d5c22bc84e14ca8b5eecd0` |
| 8 | `f379b950ecf0cb559fcfe490fd344492e99271937ed3dd1da6738c5642796f65` |

### Targeted read check

For each site the search required 20 exact WBcel235 bases on either side, accepting any of A, C, G, T or N at the center. We searched both strands and report the central base in forward genomic orientation. Each cell gives **alternate / reference** matches.

| Site on WBcel235 | Lane 6 | Lane 8 | Total | Alternate matches by strand (+ / −) |
| --- | ---: | ---: | ---: | ---: |
| *pdk-1* X:1,326,427 C>T | 5 / 0 | 5 / 0 | **10 / 0** | 4 / 6 |
| *him-5* V:14,091,472 G>A | 1 / 0 | 2 / 0 | **3 / 0** | 1 / 2 |

No other central bases were found. This test misses reads with a difference in either flank and reads that end too close to the site. It does not filter by quality, remove duplicates, test genome-wide uniqueness or estimate allele frequency. These counts should not be added to the historical [CLC counts](sources.md#clc-tables), which used the same project data and different criteria.

## ox341

| CLC read collection | Bytes | Reads in header |
| --- | ---: | ---: |
| `Run_18_lane_3_ox341.clc` | 616,795,440 | 3,129,593 |
| `Run_18_lane_4_ox341.clc` | 1,361,456,928 | 6,909,495 |
| `Run_19_lane_3_ox341.clc` | 1,643,032,912 | 8,330,350 |
| `Run_20_lane_4_ox341.clc` | 1,768,891,056 | 8,974,388 |
| **Total** | **5,390,176,336** | **27,343,826** |

The total agrees with the [assembly report, S25](sources.md#clc-tables), which lists 26,422,322 matched and 921,504 unmatched single reads of 76 bases each. A seven-contig assembly and SNP and indel tables also survive.

The collection headers and selected tables were readable. The sequence blocks have yet to be decoded and checked in full. No standalone *ox341* FASTQ was located in the searches. The [deletion comparison](reconstruction.md#the-reference-comparison) therefore uses a historical sequence model and the saved candidate flanks. It is possible to reproduce this comparison without recovering any *ox341* reads.

## What is available here

The [machine-readable inventory](../evidence/sequencing.json) includes file sizes, read counts, *ox349* checksums and matches by strand. The [analysis guide](../analysis/README.md) separates arithmetic and sequence comparisons possible with this repository from the full read check, which requires the two original lane files. The raw runs and CLC projects remain in the private archive.
