---
title: "Week 3: Regulation and statistics"
---

Nearly every cell in your body has the same genome, yet a neuron looks nothing like a liver cell. This week is about how that happens, and how you tell which genes have really changed without fooling yourself.

Allow about 5 hours. There's no practical this week.

## Listen

An audio lecture of about 5 minutes on this week's ideas, as a warm-up or a recap. It doesn't replace the reading. AI wrote it and a synthetic voice reads it.

<iframe src="https://rtreharne.github.io/biocrash/listen/player.html?week=3" title="Week 3 audio lecture" width="100%" height="60" style="border: 0; max-width: 40rem;"></iframe>

[Read the transcript](audio/week-3.txt) or [download the MP3](https://rtreharne.github.io/biocrash/listen/week-3.mp3).

## Objectives

By the end of the week you should be able to:

1. Explain why cells with the same genome can behave very differently.
2. Describe how the *lac* operon switches genes on and off.
3. Name the stages at which eukaryotic cells control gene expression.
4. Say what goes wrong when you test thousands of genes at once, and what to do about it.
5. Explain what DESeq2 does with RNA-seq counts, and why.

## Reading

Links are on the [reading list](reading.md#week-3).

- OpenStax *Biology 2e*, chapter 16, on gene regulation
- OpenStax *Introductory Statistics 2e*, chapter 9, on hypothesis testing (skim it if this is familiar)
- The DESeq2 paper by Love, Huber and Anders (2014). Read it for the ideas and don't worry about every derivation.

## Same genome, different cells

A gene is **expressed** when its information is used to make a product. **Gene regulation** is the control of which genes are expressed, when, and how much.

A neuron and a liver cell differ mainly because they express different sets of genes. Some genes are needed everywhere and stay on: these are often called **housekeeping genes**. Others are switched on only in certain cells, at certain times or in response to a signal.

Much of this control is done by **transcription factors**: proteins that bind DNA and raise or lower transcription. One that raises it is an **activator**, and one that lowers it is a **repressor**.

## Switches in bacteria

Bacteria often group related genes so that they're transcribed together as one mRNA. Such a group, with its control sequences, is an **operon**.

The classic case is the *lac* operon of the gut bacterium *E. coli*, which holds genes for using the sugar lactose. It has a promoter, where RNA polymerase binds, and an **operator**, a stretch of DNA where a repressor can sit.

| Lactose | Glucose (the preferred sugar) | What happens | *lac* genes |
| --- | --- | --- | --- |
| Absent | Either | The repressor sits on the operator and gets in the way | Off, or very nearly |
| Present | Present | The repressor lets go, but the activator isn't bound | Low |
| Present | Absent | The repressor lets go and an activator, **CAP**, helps RNA polymerase | High |

The repressor lets go because a molecule made from lactose binds to it and changes its shape. So the cell makes the equipment mainly when there is lactose to use and nothing better on offer.

## Control in eukaryotes

Eukaryotes can regulate at many stages between gene and working protein.

| Stage | Example |
| --- | --- |
| Access to the DNA | How tightly the DNA is packed |
| Transcription | Which transcription factors are bound |
| RNA processing | Alternative splicing |
| RNA survival | How quickly an mRNA is broken down |
| Translation | How often ribosomes translate an mRNA |
| After translation | Chemical tags that switch a protein on or off, or mark it for destruction |

### Packing and epigenetics

Eukaryotic DNA is wound around proteins called **histones**. One such spool with its DNA is a **nucleosome**, and the whole DNA and protein material is **chromatin**. Tightly packed chromatin is hard to transcribe.

Cells adjust the packing by adding and removing chemical tags:

- **acetyl groups** on histones generally go with looser chromatin and active transcription
- **methyl groups** on DNA, at gene promoters, generally help keep genes off

Changes like these can be passed on when a cell divides, without any change to the DNA sequence. This is **epigenetics**.

### Enhancers and other controls

An **enhancer** is a stretch of DNA that boosts transcription of a gene, sometimes from very far away: the DNA loops round to bring it near the promoter. Most genes respond to a combination of transcription factors, so a modest number of factors can produce many patterns.

After transcription, small RNAs called **microRNAs** can pair with an mRNA and cause it to be broken down or translated less. A chain of copies of a small protein called **ubiquitin** can be attached to a protein to mark it for destruction.

When regulation fails, genes that drive cell division may be stuck on, or genes that restrain it stuck off. Both can contribute to **cancer**.

### A light-harvesting example

Purple bacteria don't always make the same light-harvesting equipment. Some species and strains make a variant of the LH2 antenna, called **LH3**, when the light is dim or the temperature is low. The genome hasn't changed, but what the cell makes from it has.

## Measuring expression

**RNA-seq** sequences the RNA in a sample. Each short sequence, called a **read**, is matched to the gene it came from, and the reads are counted. More reads suggest more mRNA from that gene. You'll run an analysis in week 6.

The usual question is **differential expression**: which genes differ between two conditions, such as high and low light? The size of a change is usually given as a **log₂ fold change**, where 1 means doubled and −1 means halved.

You need **biological replicates**, meaning separate samples grown or collected independently, to know how much a gene varies anyway.

## Testing thousands of genes

A p-value is the probability of data at least this extreme if there is no real effect. Test one gene at p < 0.05 and a false alarm is a 1 in 20 chance. Test 20,000 genes and false alarms arrive by the hundred.

There are two common fixes.

| Approach | Controls | In practice |
| --- | --- | --- |
| Bonferroni | The chance of even one false positive | Test each gene at 0.05 / number of tests. Very strict. |
| Benjamini–Hochberg | The **false discovery rate** (FDR): the expected fraction of your "hits" that are false | Less strict. Standard for gene expression. |

For Benjamini–Hochberg, sort the $m$ p-values from smallest to largest. For a target FDR of $q$, find the largest rank $k$ with $p_{(k)} \le \frac{k}{m}q$, and call the genes ranked 1 to $k$ significant. This controls the FDR when the tests are independent, and under some kinds of dependence.

Software reports an **adjusted p-value** for each gene. If you keep genes with an adjusted p-value below 0.05, you accept that about 5% of that list may be false positives, on average.

## What DESeq2 does

RNA-seq gives you whole-number counts, often from only a few replicates. DESeq2 deals with that like this.

1. **Normalisation.** Samples are sequenced to different depths, so it estimates a **size factor** for each and allows for it.
2. **A noise model.** Counts vary more between biological replicates than Poisson statistics predict. DESeq2 uses a **negative binomial** distribution, with variance $\mu + \alpha\mu^2$ for mean $\mu$. The **dispersion** $\alpha$ measures the extra spread.
3. **Sharing information.** A few replicates give a poor estimate of $\alpha$ for one gene. DESeq2 pulls each estimate towards the trend seen in genes with similar average counts. This is called **shrinkage**.
4. **Taming fold changes.** Genes with little information can show huge fold changes by chance, so these can be shrunk towards zero too. The paper presents this as part of the method, but in current software it's a separate step you ask for.
5. **Testing.** Each gene gets a p-value from a Wald test. Genes with too little data to be worth testing are filtered out, and the rest get a Benjamini–Hochberg adjustment.

A small adjusted p-value doesn't mean a change is large or biologically important. Look at the fold change as well.

## Check yourself

Answer out loud or on paper before opening the answers.

**1. Why do two cell types with the same genome differ?**

:::{dropdown} Answer
They express different genes, or the same genes in different amounts. Transcription factors, chromatin packing and later controls on RNA and protein decide this, and some of the settings are passed on when cells divide.
:::

**2. If you test 20,000 genes at p < 0.05 with no real effects, how many appear significant?**

:::{dropdown} Answer
About 1,000 on average (20,000 × 0.05). All of them are false positives.
:::

**3. Why isn't a Poisson model enough for RNA-seq counts?**

:::{dropdown} Answer
A Poisson variable's variance equals its mean. Counts from biological replicates usually vary more than that, because the samples really do differ. The negative binomial adds a dispersion term for the extra spread.
:::

## Show That You Know

Practise this week's material here, then come back for another go in a few days. Part of your score fades if you don't.

<iframe src="https://styk.uniwebdev.co.uk/embed/AevqFazqxf3S2k66PII6bA/blocks/144/" title="Practise Week 3: Regulation and statistics on STYK" width="100%" height="720" allow="fullscreen" style="border: 0; max-width: 40rem;"></iframe>

[Open Week 3: Regulation and statistics on STYK in a new tab](https://styk.uniwebdev.co.uk/join/AevqFazqxf3S2k66PII6bA/blocks/144/)
