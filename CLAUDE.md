# BioCrash: A crash course in Bioinformatics

A free, public crash course in bioinformatics, built with MyST and hosted on GitHub.
It starts as my own self-study course. I am not teaching it yet.

## Learner

- PhD in experimental physics (photovoltaics), returning to research
- No formal biology since A-level
- Confident in Python

Write for this reader: don't teach programming or basic maths, do explain every biology term.

### Other readers

The course is public, and readers don't need to be able to code in Python. They do need to use tools, including GAI ones, that can help them write it. So each practical with code should:

- say how to get GAI help writing the code
- say how to check that the code did the right thing

This is not a reason to add programming lessons.

## Goals

- Read the literature and work with bioscience collaborators
- Draft a credible research idea
- Core course: 30 hours, 6 weeks at 5 hours, starting 4 January 2027
- Areas: genomics and sequencing, RNA-seq, protein structure and design

## Core plan

OpenStax Biology 2e chapters unless stated. Base URL: https://openstax.org/books/biology-2e/pages/

| Week | Topic | Reading | Practical |
| --- | --- | --- | --- |
| 1 | Cells, molecules, DNA | 3.4, 3.5; ch. 4 (skim); 14.2 | none |
| 2 | Gene to protein | rest of ch. 14 (replication, repair); ch. 15 | none |
| 3 | Regulation and statistics | ch. 16; OpenStax Introductory Statistics 2e ch. 9; DESeq2 paper | none |
| 4 | Genomes and sequencing | ch. 17 | EMBL-EBI "Bioinformatics for the terrified" (1 h) |
| 5 | Evolution and sequence comparison | 18.1, 20.2, 20.3 | BLAST a light-harvesting chain from PDB 1NKZ (2 h) |
| 6 | RNA-seq and protein structure | none | Galaxy RNA-seq concepts (1 h), PyDESeq2 pasilla (2 h), AlphaFold vs 1NKZ (2 h) |

Check questions for each week:

1. What sets a protein's fold? Why do the two DNA strands have a direction?
2. How can one eukaryotic gene give several proteins? What does a frameshift do?
3. Why do two cell types with the same genome differ? If you test 20,000 genes at p < 0.05 with no real effects, how many appear significant?
4. Why is assembling short reads hard in repetitive regions? How does a genome differ from a transcriptome?
5. What is the difference between similarity and homology? What does an E-value tell you?
6. Why are biological replicates needed? Where would you distrust an AlphaFold model?

Optional physics link: section 8.2 (light-dependent reactions).

## Resources

- DESeq2 paper: https://doi.org/10.1186/s13059-014-0550-8
- EMBL-EBI terrified: https://www.ebi.ac.uk/training/online/courses/bioinformatics-terrified/
- EMBL-EBI introductory pathway: https://www.ebi.ac.uk/training/online/courses/introductory-bioinformatics-pathway/
- EMBL-EBI AlphaFold guide: https://www.ebi.ac.uk/training/online/courses/alphafold
- Galaxy RNA-seq tutorial: https://training.galaxyproject.org/topics/transcriptomics/tutorials/ref-based/tutorial.html
- PyDESeq2 pasilla: https://pydeseq2.readthedocs.io/en/stable/auto_examples/plot_pasilla.html
- Biopython tutorial: https://biopython.org/docs/latest/Tutorial/
- PDB 1NKZ (LH2 complex): https://www.rcsb.org/structure/1NKZ
- Books: Pevsner, *Bioinformatics and Functional Genomics*, 3rd ed. (2015); Durbin et al., *Biological Sequence Analysis* (1998)

## AI extension (planned; pages not yet written)

10 hours, 2 weeks at 5 hours from 15 February 2027. Machine learning and deep learning in bioinformatics, **not LLMs**.

| Week | Topic | Reading | Practical |
| --- | --- | --- | --- |
| 7 | ML basics and pitfalls | OpenStax Principles of Data Science ch. 6 and ch. 7 (neural networks and CNNs only) (3 h); Whalen et al. (1 h) | Random split vs related-protein-aware split (1 h; exercise still to be written, dataset not chosen) |
| 8 | Deep learning on sequence and structure | Eraslan et al. (1.5 h); Jumper et al. (1.5 h); Distill GNN intro (1 h) | Inspect AlphaFold confidence for a light-harvesting protein (1 h) |

Check questions:

7. Why can a model score 95% yet be useless? Why is a random split misleading for proteins?
8. What does a convolutional filter in a DNA model correspond to biologically? Why might AlphaFold be confident about a chain but wrong about its pigment positions?

Links:

- OpenStax Principles of Data Science (link only, never copy or feed to AI): https://openstax.org/books/principles-data-science/pages/preface
- Whalen et al. 2022: https://escholarship.org/uc/item/6f5210xq
- Eraslan et al. 2019 (library access): https://doi.org/10.1038/s41576-019-0122-6
- Jumper et al. 2021: https://pmc.ncbi.nlm.nih.gov/articles/PMC8371605/
- Distill GNN intro: https://distill.pub/2021/gnn-intro/

## Research direction

Open, with a liking for photosynthetic light harvesting. Prefer computational work on public data.

- **A (recommended start):** excitonic couplings between pigments from public structures, compared across species
- **B:** residue differences against shifts in absorption peaks
- **C:** reanalysis of public light-stress RNA-seq

Novelty has not been checked against the literature.

Capstone: a one-page research idea (question, data, method, risk).

## STYK ("Show That You Know")

My web app for formative practice. A lecturer uploads material or gives a web address, AI drafts learning objectives and notes, the lecturer reviews and publishes, and students answer questions. Score = mastery x coverage, and coverage fades over time. AI use is capped at £10 a month.

- Each week is a MyST page with objectives and explanatory notes, ending with its STYK link
- STYK is given only our own pages
- Review every STYK draft before publishing; I am not yet able to spot biology errors unaided

## Licensing rules (important)

- OpenStax Biology 2e is CC BY-NC-SA 4.0. Its pages also forbid ingestion into LLMs or generative AI without OpenStax's permission.
- **Never** copy OpenStax text or figures into this repository, or give its pages or URLs to STYK. Link to them.
- Write all notes in original words. Do not closely paraphrase a source.
- Don't open OpenStax pages to draft notes unless permission has been obtained.
- Check the licence of any other figure or dataset before adding it.
- Licence for this repository: CC0 1.0 (see `LICENSE`).

## Writing style

- UK English, plain and concise
- Verify facts and links before adding them, and say when something is unverified

## Next step

Write the Week 1 MyST page and try it in STYK.
