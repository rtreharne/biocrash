---
title: "Week 2: From gene to protein"
---

Last week was the parts list. This week is about what happens to the information in DNA: how it gets copied, how mistakes get fixed, and how a gene becomes a protein.

Allow about 5 hours. There's no practical this week.

## Listen

An audio lecture of about 6 minutes on this week's ideas, as a warm-up or a recap. It doesn't replace the reading. AI wrote it and a synthetic voice reads it.

<iframe src="https://rtreharne.github.io/biocrash/listen/player.html?week=2" title="Week 2 audio lecture" width="100%" height="60" style="border: 0; max-width: 40rem;"></iframe>

[Read the transcript](audio/week-2.txt) or [download the MP3](https://rtreharne.github.io/biocrash/listen/week-2.mp3).

## Objectives

By the end of the week you should be able to:

1. Describe how a cell copies its DNA, and why one new strand is made in pieces.
2. Name the main ways DNA damage and copying errors are put right.
3. Follow a gene through transcription, RNA processing and translation.
4. Use the genetic code to turn a DNA sequence into a protein sequence.
5. Explain how one gene can give several proteins.
6. Predict the effect of different kinds of mutation, including a frameshift.

## Reading

In OpenStax *Biology 2e* (links are on the [reading list](reading.md#week-2)):

- sections 14.3 to 14.6, on DNA replication and repair
- chapter 15, on genes and proteins

## Copying DNA

Before a cell divides, it copies its DNA. This is **replication**. The two strands separate and each acts as a template for a new partner, so each daughter molecule has one old strand and one new one. This is called **semi-conservative** replication.

The work is done by **enzymes** (proteins that speed up chemical reactions):

| Enzyme | Job |
| --- | --- |
| Helicase | Unzips the two strands |
| Primase | Lays down a short RNA starter, called a **primer** |
| DNA polymerase | Adds new nucleotides, following the template |
| Ligase | Joins separate pieces of DNA |

The place where the strands are being pulled apart is the **replication fork**.

### Why one strand is made in pieces

DNA polymerase can only add nucleotides to the 3′ end of a growing strand, so new DNA always grows 5′ to 3′. But the two template strands point in opposite directions.

- On one side, the new strand can grow steadily towards the fork. This is the **leading strand**.
- On the other, it has to grow away from the fork, in short stretches that each need their own primer. This is the **lagging strand**, and the stretches are **Okazaki fragments**. The primers are later replaced with DNA and ligase joins the pieces.

Bacteria usually have a circular chromosome with one starting point. Eukaryotes have long linear chromosomes with many starting points.

Linear chromosomes have a snag: the very ends can't be fully copied, so they shorten with each division. They are capped with repeated sequences called **telomeres**. An enzyme called **telomerase** can rebuild them, and is active in cells that need to keep dividing, such as those that make eggs and sperm.

## Fixing mistakes

A change to the DNA sequence that persists is a **mutation**. Cells work hard to keep them rare:

- **Proofreading (while copying):** DNA polymerase checks the base it has just added, and removes it if it's wrong.
- **Mismatch repair:** other enzymes catch wrongly paired bases that slipped through.
- **Excision repair:** a damaged stretch, for example one injured by ultraviolet light, is cut out and remade using the other strand.

## The big picture

Information usually flows like this:

    DNA  →  RNA  →  protein
      transcription  translation

This is often called the **central dogma** of molecular biology. Not every gene ends in a protein: for some, the RNA is the finished product.

## Transcription: DNA to RNA

**Transcription** means making an RNA copy of a gene. An enzyme called **RNA polymerase** starts at a signal in the DNA called a **promoter**, reads one strand (the **template strand**) and builds RNA 5′ to 3′.

The RNA therefore matches the *other* DNA strand, called the **coding strand**, with U in place of T. Gene sequences in databases are usually given as the coding strand.

An RNA that carries the recipe for a protein is called **messenger RNA** (**mRNA**).

| | Bacteria | Eukaryotes |
| --- | --- | --- |
| Where transcription happens | Cytoplasm | Mainly the nucleus |
| RNA polymerases | One kind | Several; polymerase II makes mRNA |
| Translation | Can start while the RNA is still being made | Happens later, in the cytoplasm |

In eukaryotes, RNA polymerase needs helper proteins called **transcription factors** to find the promoter. They matter a lot next week.

## RNA processing in eukaryotes

A new eukaryotic mRNA is a rough draft. Before most of them leave the nucleus:

- a protective **cap** is added to the 5′ end
- a string of A bases, the **poly-A tail**, is added to the 3′ end
- **splicing** removes stretches called **introns** and joins the remaining stretches, called **exons**

Splicing is done by a large machine made of RNA and protein, the **spliceosome**.

### One gene, several proteins

The exons of a gene don't have to be joined the same way every time. One may be skipped in one cell type and kept in another. This is **alternative splicing**, and it lets a single gene produce several related proteins.

It's one reason why around 20,000 human protein-coding genes can give a much larger number of different proteins. Another is that proteins can be trimmed or chemically tagged after they're made.

## The genetic code

mRNA is read three bases at a time. Each triplet is a **codon**.

- There are 64 possible codons.
- 61 stand for amino acids. There are only 20 standard amino acids, so most have more than one codon.
- The other 3 are **stop codons**, which end the protein.
- AUG is the usual **start codon**. It also codes for the amino acid methionine.

The code is almost, but not quite, the same in all living things. Mitochondria, for instance, use a few codons differently.

## Translation: RNA to protein

**Translation** happens on ribosomes. The adaptors are small RNAs called **transfer RNA** (**tRNA**). Each carries one amino acid and has a three-base **anticodon** that pairs with a matching codon.

1. The ribosome finds the start codon.
2. tRNAs arrive one by one, and the ribosome links their amino acids into a chain, from N-terminus to C-terminus.
3. At a stop codon the chain is released.

The ribosome is itself built from RNA and protein, and it is the RNA part that forms the peptide bonds.

## Mutations and reading frames

Because codons are read in threes with no gaps, where you start matters. Each way of grouping the bases into triplets is a **reading frame**. A strand has three, so double-stranded DNA has six.

| Mutation | What changes | Likely effect |
| --- | --- | --- |
| Synonymous | One base, same amino acid | Often little or none |
| Missense | One base, different amino acid | Anything from nothing to serious |
| Nonsense | One base, creating a stop codon | Protein cut short |
| In-frame insertion or deletion | A multiple of three bases | Amino acids added or lost |
| Frameshift | Insertion or deletion not a multiple of three | Everything downstream is misread |

### A frameshift in action

Here is a tiny coding sequence, split into codons:

    ATG GCA TTC GGA TAA
    Met Ala Phe Gly Stop

Delete the G at position 4 and regroup:

    ATG CAT TCG GAT AA
    Met His Ser Asp

Every amino acid after the first has changed, and the original stop codon is no longer read as one. In a real gene, a frameshift often runs into a new stop codon before long, giving a short and useless protein.

## Check yourself

Answer out loud or on paper before opening the answers.

**1. How can one eukaryotic gene give several proteins?**

:::{dropdown} Answer
Mainly by alternative splicing: the exons are joined in different combinations, giving different mRNAs. Starting or ending transcription at different places, and modifying the protein after translation, add more variety.
:::

**2. What does a frameshift do?**

:::{dropdown} Answer
An insertion or deletion that isn't a multiple of three shifts the reading frame. All the codons after it are read wrongly, usually with an early stop codon, so the protein is often cut short and doesn't work.
:::

**3. Why is one new DNA strand made in pieces?**

:::{dropdown} Answer
DNA polymerase only adds nucleotides to a 3′ end, and the two template strands run in opposite directions. One new strand can follow the replication fork continuously, but the other must be made backwards, in short fragments that are then joined.
:::

## Show That You Know

Practise this week's material here, then come back for another go in a few days. Part of your score fades if you don't.

<iframe src="https://styk.uniwebdev.co.uk/embed/AevqFazqxf3S2k66PII6bA/blocks/143/" title="Practise Week 2: From gene to protein on STYK" width="100%" height="720" allow="fullscreen" style="border: 0; max-width: 40rem;"></iframe>

[Open Week 2: From gene to protein on STYK in a new tab](https://styk.uniwebdev.co.uk/join/AevqFazqxf3S2k66PII6bA/blocks/143/)
