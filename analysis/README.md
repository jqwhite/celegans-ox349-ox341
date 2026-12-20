# Repeating the comparisons

[Overview](../README.md) · [Sequence interpretation](../docs/reconstruction.md) · [Run inventory](../docs/sequencing.md) · [Source identifiers](../docs/sources.md)

Both checks use the Python 3.9+ standard library. Run them from the top of the repository. Neither requires a network connection. A failed check exits with an error.

## With the public files

```sh
python3 analysis/verify.py
```

[verify.py](verify.py) first checks the SHA-256 digest of each evidence file and the rendered figure against [SHA256SUMS](../SHA256SUMS). The digests identify the copies used here. They cannot authenticate the original experimental material.

| Input | What the script recomputes | Expected result |
| --- | --- | --- |
| S04 and S05 | Compare the two archived spliced models base by base. | One difference at base 1,570, CAG → TAG. |
| S06 | Find the historical 100-base sequence in the X window. Project marked base 73 into each *pdk-1* coding sequence. | X:1,326,427. Codon 524 in a.1 and 528 in b.1 changes to a stop. |
| D1086.4a.1 and C02 | Locate the last base of intron 3 and substitute the called allele. | V:14,091,472. The *him-5* splice acceptor changes from AG to AA. |
| S18 | Reverse-complement the 10,001 bases, anchor the first 200 in the III window and try removing each base in turn. Compare the remainder exactly. | Two adjacent Cs are equivalent. Removing either gives 10,000 of 10,000 matches. |
| S17 | Place each of four saved flanks in the corresponding III window. | Three exact matches and one mismatch. The latter gives TTG → TTA in both *K02F3.12* transcripts. |
| Lane summaries and S25 | Check sizes, read lengths, count totals and agreement between *ox341* collection headers and the assembly report. | 26,474,868 *ox349* reads and 27,343,826 *ox341* header entries. |

The [archive FASTA](../evidence/archive-models.fa) preserves S18 in its saved reverse orientation. It spans old III:1,022,578–1,032,578. Base 3,810 in that orientation corresponds to old III:1,028,769. The number after each `S17_` is a historical call position. The program searches each supplied window in forward orientation for the unique ungapped placement with the fewest mismatches. Uniqueness applies only within that window. The full S18 test separately allows one deletion.

The [call table](../evidence/historical-calls.json) supplies allele bases and historical positions. The [source index](../docs/sources.md#clc-tables) explains how to read its rows. No constant offset was applied to move between assemblies. The *him-5* position is defined by the published splice-site lesion and the saved exon boundary. The read check below tests that prediction directly.

## Reference snapshot

[WBcel235.fa](../evidence/reference/WBcel235.fa) contains six reference windows retrieved from Ensembl on 2 November 2026. Headers use `chromosome:start..end:1` for the forward strand. Each identifier follows `https://rest.ensembl.org/sequence/region/caenorhabditis_elegans/` in the original request, as in the [chromosome X window](https://rest.ensembl.org/sequence/region/caenorhabditis_elegans/X:1326300..1326500:1). Coordinates start at 1 and include both endpoints.

Reduced Ensembl gene records for [*pdk-1*](../evidence/reference/pdk-1.json), [*him-5*](../evidence/reference/him-5.json) and [*K02F3.12*](../evidence/reference/K02F3.12.json) retain their query URLs, exon coordinates and transcript identifiers. Online annotations may change. The script uses the saved records. For the two coding substitutions it intersects exons with each genomic coding interval, checks the length including the stop codon and reads the target codon from the local reference. All codons tested are wholly inside the supplied windows.

## With the original ox349 lanes

This additional step needs the **two uncompressed files** named in the [inventory](../docs/sequencing.md#ox349). They are absent from this repository. Set `OX349_DIR` to their containing directory, then run

```sh
python3 analysis/verify_fastq.py "$OX349_DIR"
```

[verify_fastq.py](verify_fastq.py) streams the LF-terminated, four-line FASTQ records, checks their structure and lengths, hashes the original bytes and searches both orientations for the [two specified sites](../docs/sequencing.md#targeted-read-check). The program compares each lane against [sequencing.json](../evidence/sequencing.json). In `matches`, `+` and `-` indicate search orientation. All base names are reported in forward genomic orientation. An empty object means zero matches.

Both archived files passed this check when preparing the repository. There were ten T matches at *pdk-1* and three A matches at *him-5*. Genome-wide alignment and validation of the *ox341* read blocks remain outside these checks. The public script can verify the arithmetic of the saved counts without inspecting the raw lanes. Only this second step can recount matches in the original reads.
