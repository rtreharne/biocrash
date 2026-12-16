---
title: "Week 1: Cells, molecules and DNA"
---

This week is about the parts list: what a cell is, and the two kinds of molecule that bioinformatics spends most of its time on, proteins and DNA.

Allow about 5 hours. There's no practical this week.

## Listen

An 8 minute audio lecture on this week's ideas, as a warm-up or a recap. It doesn't replace the reading. AI wrote it and a synthetic voice reads it.

<iframe src="https://rtreharne.github.io/biocrash/listen/player.html?week=1" title="Week 1 audio lecture" width="100%" height="60" style="border: 0; max-width: 40rem;"></iframe>

[Read the transcript](audio/week-1.txt) or [download the MP3](https://rtreharne.github.io/biocrash/listen/week-1.mp3).

## Objectives

By the end of the week you should be able to:

1. Tell prokaryotic and eukaryotic cells apart, and say what the main parts of a cell do.
2. Describe the four levels of protein structure.
3. Explain what sets the way a protein folds.
4. Describe how a DNA strand is built, and why it has a direction.
5. Write down the partner strand of any DNA sequence.

## Reading

In OpenStax *Biology 2e* (links are on the [reading list](reading.md#week-1)):

- section 3.4, on proteins
- section 3.5, on nucleic acids
- chapter 4, on cell structure (skim it)
- section 14.2, on DNA structure and sequencing

## Cells

A **cell** is the smallest unit that counts as alive. It is wrapped in a **membrane**, a thin oily layer that controls what gets in and out. The watery contents inside are the **cytoplasm**.

Cells come in two broad designs.

| | Prokaryotic cell | Eukaryotic cell |
| --- | --- | --- |
| Who has them | Bacteria and archaea (both single-celled microbes) | Animals, plants, fungi and others |
| Where the DNA sits | In the cytoplasm | Mostly inside a **nucleus**, a compartment with its own membrane |
| Internal compartments | Few | Many |
| Typical size | Smaller | Larger |

A compartment or structure with a particular job is called an **organelle**. The ones worth knowing now are:

- **nucleus:** holds most of the DNA
- **ribosome:** builds proteins (both designs of cell have them)
- **mitochondrion:** releases energy from food in a form the cell can use
- **chloroplast:** does photosynthesis, in plants and algae

Mitochondria and chloroplasts carry a little DNA of their own, because they are descended from bacteria that took up residence inside other cells.

## Proteins

Proteins do much of the work in a cell. They speed up chemical reactions (those that do are called **enzymes**), carry things around, send signals and hold structures together.

A protein is a chain of small molecules called **amino acids**. There are 20 standard ones. They share a common core, which links up to form the **backbone** of the chain, and each has its own **side chain**. Some side chains carry a charge, some mix well with water, and some are **hydrophobic** (they avoid it).

The link between neighbouring amino acids is a **peptide bond**, so a chain is also called a **polypeptide**. Once an amino acid is part of a chain it's called a **residue**. The chain has two different ends, the **N-terminus** and the **C-terminus**, and sequences are written from N to C.

### Four levels of structure

| Level | What it describes | Held together mainly by |
| --- | --- | --- |
| Primary | The order of the amino acids | Peptide bonds |
| Secondary | Local patterns, mainly coils (**α-helices**) and side-by-side strands (**β-sheets**) | Hydrogen bonds within the backbone |
| Tertiary | The 3D shape of one whole chain | Interactions between side chains, including the burying of hydrophobic ones |
| Quaternary | How several chains fit together | The same kinds of interaction, between chains |

Not every protein has a quaternary structure, because some work as a single chain.

### What sets the fold?

Mostly the sequence. The side chains attract, repel and avoid water in a pattern fixed by their order, and the chain settles into a shape that suits them. For a protein dissolved in water, hydrophobic side chains tend to end up buried in the middle.

"Mostly", because the surroundings matter too:

- A protein that sits in a membrane turns hydrophobic side chains outwards, towards the oily layer.
- Some proteins need helpers, called **chaperones**, to fold without getting tangled.
- Heat or harsh chemicals can unfold a protein. This is called **denaturation**.
- Some proteins, or parts of them, have no fixed shape at all.

### A light-harvesting example

LH2 is a protein complex that gathers light for some photosynthetic bacteria. It is a ring of nine identical units, each made of two different short chains, called α and β. The ring holds pigments: **bacteriochlorophyll** (a bacterial cousin of chlorophyll) and **carotenoids** (the family that makes carrots orange).

So it has quaternary structure, and it depends on extra non-protein parts, called **cofactors**, to do its job. You can spin one round in 3D at [PDB entry 1NKZ](https://www.rcsb.org/structure/1NKZ). The PDB (Protein Data Bank) is the public store of 3D structures of biological molecules.

## DNA and RNA

**DNA** and **RNA** are **nucleic acids**. DNA stores genetic information. RNA has several jobs, one of which is carrying copies of instructions to the ribosomes.

Both are chains of **nucleotides**. Each nucleotide has three parts: a phosphate group, a sugar and a **base**. The base is the part that spells out the information.

| | DNA | RNA |
| --- | --- | --- |
| Sugar | Deoxyribose | Ribose (one more oxygen atom) |
| Bases | A, C, G, T | A, C, G, U |
| Usual form | Two strands | One strand |

The letters stand for adenine, cytosine, guanine, thymine and uracil.

### Why a strand has a direction

The carbon atoms of the sugar are numbered 1′ to 5′ (read "one prime" to "five prime"). In a strand, each phosphate joins the 3′ carbon of one sugar to the 5′ carbon of the next.

Every link is made the same way round, so the two ends of a strand differ. One is the **5′ end** and the other is the **3′ end**. By convention, sequences are written 5′ to 3′.

### The double helix

In DNA, two strands wind around each other. Their bases meet in the middle and pair up by strict rules: **A with T**, and **G with C**. These are **base pairs**. A G–C pair has three hydrogen bonds and an A–T pair has two. The stacking of neighbouring pairs on top of each other also does much to hold the helix together.

The strands run in opposite directions (they are **antiparallel**). So if one strand reads

    5′-ATGCGT-3′

its partner is

    3′-TACGCA-5′

which, written the usual way round, is `5′-ACGCAT-3′`. This is called the **reverse complement**, and you'll meet it often in sequence data.

Because either strand fixes the other, a cell can copy its DNA by using each strand as a template. That's next week.

### Genes, genomes and chromosomes

- A **gene** is a stretch of DNA with the instructions for making a product, usually a protein or an RNA.
- A **genome** is all the DNA instructions of an organism.
- A **chromosome** is one long DNA molecule, packaged with proteins.

One copy of the human genome is about 3 billion base pairs. Most of your cells carry two copies, one from each parent.

### Reading DNA: a first look

**Sequencing** means working out the order of the bases. The classic method, **Sanger sequencing**, copies a strand many times and mixes in a few altered nucleotides that stop the copy from growing. They lack the group on the 3′ carbon that the next nucleotide would attach to. Each copy therefore stops at a random point, with a coloured label showing its last base. Sort the copies by length, read the colours in order and you have the sequence.

Modern methods are covered in week 4.

## Check yourself

Answer out loud or on paper before opening the answers. It feels harder than rereading, which is the point.

**1. What sets a protein's fold?**

:::{dropdown} Answer
Mainly its amino acid sequence, through the interactions between side chains, the backbone and the surroundings. In water, burying hydrophobic side chains is a major driver. The environment (water or membrane, temperature) and sometimes chaperones or cofactors matter too.
:::

**2. Why do the two DNA strands have a direction?**

:::{dropdown} Answer
A nucleotide is not symmetrical, and every one is joined the same way round, from the 3′ carbon of one sugar to the 5′ carbon of the next. That leaves each strand with a 5′ end and a 3′ end. In the double helix the two strands point in opposite directions.
:::

**3. What is the reverse complement of 5′-GGATC-3′?**

:::{dropdown} Answer
5′-GATCC-3′.
:::

## Optional: a physics detour

If you want to see where light harvesting leads, read section 8.2 on the light-dependent reactions of photosynthesis (also on the [reading list](reading.md#week-1)).

## Show That You Know

Practise this week's material here, then come back for another go in a few days. Part of your score fades if you don't.

<iframe src="https://styk.uniwebdev.co.uk/embed/AevqFazqxf3S2k66PII6bA/blocks/142/" title="Practise Week 1: Cells, molecules and DNA on STYK" width="100%" height="720" allow="fullscreen" style="border: 0; max-width: 40rem;"></iframe>

[Open Week 1: Cells, molecules and DNA on STYK in a new tab](https://styk.uniwebdev.co.uk/join/AevqFazqxf3S2k66PII6bA/blocks/142/)
