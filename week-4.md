---
title: "Week 4: Genomes and sequencing"
---

So far you've met DNA one gene at a time. This week it's the whole lot: how you read a genome, when the machine can only manage small pieces of it at once.

Allow about 5 hours, including a 1 hour practical.

## Listen

An audio lecture of about 5 minutes on this week's ideas, as a warm-up or a recap. It doesn't replace the reading. AI wrote it and a synthetic voice reads it.

<iframe src="https://rtreharne.github.io/biocrash/listen/player.html?week=4" title="Week 4 audio lecture" width="100%" height="60" style="border: 0; max-width: 40rem;"></iframe>

[Read the transcript](audio/week-4.txt) or [download the MP3](https://rtreharne.github.io/biocrash/listen/week-4.mp3).

## Objectives

By the end of the week you should be able to:

1. Say what genomes, transcriptomes and proteomes are, and how they differ.
2. Compare short-read and long-read sequencing.
3. Explain how reads are assembled or mapped, and why repeats cause trouble.
4. Calculate sequencing coverage and interpret a base quality score.
5. Recognise the FASTA and FASTQ file formats.
6. Find your way around the main kinds of public biological database.

## Reading

In OpenStax *Biology 2e*, chapter 17, on biotechnology and genomics (links are on the [reading list](reading.md#week-4)). Skim the biotechnology and genome mapping sections, and spend your time on whole-genome sequencing and what follows.

## The "omes"

| Name | What it is | Does it change from cell to cell? |
| --- | --- | --- |
| **Genome** | All the DNA of an organism | Hardly at all |
| **Transcriptome** | All the RNA transcripts in a cell or sample | Yes, with cell type and conditions |
| **Proteome** | All the proteins in a cell or sample | Yes |

**Genomics** is the study of whole genomes.

## Copying a chosen stretch: PCR

The **polymerase chain reaction** (**PCR**) makes many copies of a chosen piece of DNA. Two short primers mark its ends. Repeated heating and cooling then separates the strands, lets the primers attach and lets a DNA polymerase copy, roughly doubling the target each cycle.

## Sequencing machines

Week 1 covered Sanger sequencing, which reads one DNA fragment at a time. Modern methods read enormous numbers at once. Each sequence that comes out is a **read**.

| | Short reads | Long reads |
| --- | --- | --- |
| Main platforms | Illumina | PacBio, Oxford Nanopore |
| Read length | A few hundred bases at most | Often 10,000 bases or more |
| Strengths | Huge numbers of accurate reads | Can span repeats and large rearrangements |
| Weakness | Too short to place in repeats | Historically more errors, though this has improved a lot |

- **Illumina** sequences millions of clusters of identical DNA fragments side by side. In each cycle, every cluster gains one fluorescent nucleotide, a camera records the colours, and the cycle repeats.
- **PacBio** watches a single polymerase as it adds fluorescent nucleotides. Its "HiFi" reads go over the same molecule repeatedly to reach 99% accuracy or better.
- **Nanopore** pulls a strand through a tiny hole and reads the sequence from changes in the electric current.

A machine can't read a whole chromosome from end to end in one go, so the DNA is usually broken into fragments first.

## Putting the pieces together

There are two main routes.

- **Mapping (alignment):** place each read on a **reference genome**, an agreed sequence for the species. This is the usual choice if a good reference exists.
- **De novo assembly:** build the sequence from the reads alone, by finding where they overlap.

In assembly, overlapping reads are joined into continuous stretches called **contigs**. Contigs are then ordered and oriented into **scaffolds**, which may still have gaps.

### Why repeats are a nuisance

About half of the human genome is repetitive sequence. If a repeat is longer than your reads, a read from inside it matches every copy equally well. You can't tell which copy it came from, how many copies there are, or which unique sequence belongs on either side.

It's like a jigsaw with a large area of plain blue sky. Longer reads help because they reach right across the repeat into distinctive sequence at both ends.

The human genome was declared complete in 2003 but still had gaps. A truly end-to-end version, published in 2022 using long reads, added the missing 8% or so, much of it repetitive.

## Coverage and quality

**Coverage** (or **depth**) is the average number of reads covering each base. For $N$ reads of length $L$ and a genome of length $G$:

$$
\text{coverage} = \frac{NL}{G}
$$

Higher coverage helps to tell real differences from sequencing errors.

Each base also gets a **Phred quality score**, $Q = -10 \log_{10} P$, where $P$ is the estimated probability that the base is wrong. Q20 means 1 error in 100, and Q30 means 1 in 1,000.

## Files you'll meet

A **FASTA** file holds sequences. Each starts with a header line beginning `>`:

    >my_sequence a short description
    ATGGCATTCGGATAA

A **FASTQ** file holds reads with their quality scores, four lines per read:

    @read_1
    ATGGCATTCG
    +
    IIIIHHHGF#

The last line has one character per base, each encoding a Phred score.

## After assembly: annotation

A raw genome is a very long string of letters. **Annotation** is working out what's in it: where the genes are, and what they're likely to do. Much of that relies on comparing sequences with ones already known, which is next week.

## Practical: Bioinformatics for the terrified

Take EMBL-EBI's free online course [Bioinformatics for the terrified](https://www.ebi.ac.uk/training/online/courses/bioinformatics-terrified/). There's no code.

EMBL-EBI lists it as 1 hour, but also says the main body takes about 3 hours to read. If you're sticking to an hour, start with:

1. What is bioinformatics?
2. The role of public databases
3. What makes a good bioinformatics database?

As you go, note one database you could use to find:

- a DNA sequence
- a protein sequence
- a protein structure

## Check yourself

Answer out loud or on paper before opening the answers.

**1. Why is assembling short reads hard in repetitive regions?**

:::{dropdown} Answer
A read shorter than the repeat can't be placed uniquely, because it matches every copy. The assembler can't tell how many copies there are or how the unique sequences around them connect, so contigs break or copies are wrongly merged.
:::

**2. How does a genome differ from a transcriptome?**

:::{dropdown} Answer
The genome is all of an organism's DNA, and is essentially the same in all its cells. The transcriptome is all the RNA transcripts in a particular cell or sample, so it depends on which genes are being expressed, and changes with cell type and conditions.
:::

**3. You sequence a 4 million base bacterial genome with 1 million reads of 150 bases. What is the average coverage?**

:::{dropdown} Answer
$10^6 \times 150 / (4 \times 10^6) = 37.5$, usually written 37.5×.
:::

## Show That You Know

Practise this week's material here, then come back for another go in a few days. Part of your score fades if you don't.

<iframe src="https://styk.uniwebdev.co.uk/embed/AevqFazqxf3S2k66PII6bA/blocks/145/" title="Practise Week 4: Genomes and sequencing on STYK" width="100%" height="720" allow="fullscreen" style="border: 0; max-width: 40rem;"></iframe>

[Open Week 4: Genomes and sequencing on STYK in a new tab](https://styk.uniwebdev.co.uk/join/AevqFazqxf3S2k66PII6bA/blocks/145/)
