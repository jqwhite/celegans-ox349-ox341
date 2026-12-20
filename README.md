# What became of *ox349* and *ox341*?

**Two *C. elegans* pheromone-response mutants from an F2 ENU screen**

Jorgensen laboratory, University of Utah · Experimental records from 2006–2013 · Reconstructed in 2026

I screened clonal F2 lines for two behaviors. Males normally approach a source of hermaphrodite pheromone. Hermaphrodites avoid it under the conditions of these assays. I wanted to know whether a mutation could disrupt one response while leaving the other intact.

We mapped two mutants against the Hawaiian strain CB4856 and sequenced their genomes with Solexa in 2009. When I returned to the project years later, I wanted to know how far we had got with the cloning and whether any of the original reads still existed.

| Mutant | What survives | Where the evidence stops |
| --- | --- | --- |
| [*ox349* · deficient male attraction](docs/reconstruction.md#ox349) | Two files with a `.txt` extension held 26,474,868 FASTQ reads. They support a premature stop in *pdk-1* and the expected [*him-5(e1490)* background](docs/reconstruction.md#him-5). | A second *pdk-1* allele showed a similar behavioral pattern. The contribution of the stop mutation remains unproven. |
| [*ox341* · deficient hermaphrodite avoidance](docs/reconstruction.md#ox341) | Removing the single C flagged in 2009 from the old reference produces an exact 10,000-base match to the WBcel235 N2 reference. | The putative deletion no longer distinguishes this strain from the reference. Rescue was inconclusive. The gene remains unknown. |

## Did the males stop responding, or did they avoid the pheromone?

The most informative behavioral result survived in a talk. The right panel of this [December 2012 figure](docs/presentations.md) compares wild type, *ox349*, and *pdk-1(sa680)*. The males of both mutant strains appear to avoid the pheromone.

<img src="figures/heidelberg-2012.png" width="580" alt="Heidelberg figure comparing neuron ablations on the left and genotypes on the right. In males, both mutant strains show weaker attraction and stronger avoidance than wild type.">

Blue denotes males and red denotes hermaphrodites. Attraction above the line and avoidance below it are separate measures. The historical label *pdk-1(ox349)* reflects the working hypothesis in 2012. This comparison predates the 2013 rescue experiments. The underlying counts are still missing.

## Read the record

- [Cloning reconstruction](docs/reconstruction.md) follows the evidence from the screen through the two rescue attempts.
- [Discussion](docs/discussion.md) explains what changed on reopening the archive, which claims might hold up in a short report, and how the results fit the published literature.
- [Sequencing inventory](docs/sequencing.md) distinguishes readable FASTQ files from preserved CLC collections and gives the original file checksums where available.
- [Source index](docs/sources.md) identifies the laboratory records behind the claims, down to the relevant slide, worksheet row, or sequence feature.

## Check the sequence comparisons

With Python 3.9 or later, run this from the repository root.

```sh
python3 analysis/verify.py
```

The [analysis guide](analysis/README.md) explains what can be reproduced offline and what requires the original lanes. The repository contains selected sequence models, reference windows, summary counts and the historical figure. The full lab archive and sequencing runs remain offline.

## Provenance

Jamie White initiated this reconstruction of work from the Jorgensen lab. The [2006 mapping abstract](docs/sources.md#mapping) credits Eliott Davidson, Jamie White and Erik M. Jorgensen. The rescue records document additional work by Sean. ChatGPT assisted with archive searches, sequence comparisons, literature review, code and drafting. The [discussion](docs/discussion.md) incorporates my recollections and corrections. This is a retrospective research record. It has not undergone peer review.
