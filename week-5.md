---
title: "Week 5: Evolution and sequence comparison"
---

Last week ended with a long string of letters and the question "what's in it?" The usual answer is to look for something similar that we already know about. This works because of evolution.

Allow about 5 hours, including a 2 hour workshop.

## Listen

An audio lecture of about 4 minutes on this week's ideas, as a warm-up or a recap. It doesn't replace the reading. AI wrote it and a synthetic voice reads it.

<iframe src="https://rtreharne.github.io/biocrash/listen/player.html?week=5" title="Week 5 audio lecture" width="100%" height="60" style="border: 0; max-width: 40rem;"></iframe>

[Read the transcript](audio/week-5.txt) or [download the MP3](https://rtreharne.github.io/biocrash/listen/week-5.mp3).

## Objectives

By the end of the week you should be able to:

1. Explain how sequences change over time, and why some positions change less than others.
2. Distinguish similarity from homology, and orthologues from paralogues.
3. Read a simple phylogenetic tree.
4. Run a protein BLAST search and interpret the E-value, score and identity.
5. Judge how far to trust a match.

## Reading

In OpenStax *Biology 2e* (links are on the [reading list](reading.md#week-5)):

- section 18.1, on understanding evolution
- section 20.2, on working out evolutionary relationships
- section 20.3, on perspectives on the tree of life

## Change over time

**Evolution** is change in the inherited features of populations over generations. Several things drive it:

- **mutation** creates new variants
- **natural selection** makes variants that help survival and reproduction more common
- **genetic drift** changes their frequencies by chance
- **gene flow** moves them between populations

For sequences, this has a very useful consequence. A change that breaks something important tends to be weeded out. So a position that has stayed the same across distant organisms, said to be **conserved**, is probably doing a job.

## Similarity and homology

These get muddled constantly, sometimes by people who should know better.

- **Similarity** is something you measure, such as "45% of aligned positions are identical".
- **Homology** is a conclusion about history: two sequences descend from a common ancestor. They do or they don't, so "45% homologous" doesn't make sense.

Strong similarity is evidence for homology. But homologues can drift until little similarity is left, and unrelated things can come to look alike. The latter is **convergent evolution**.

Homologues come in two main kinds:

| Term | Separated by | Example pattern |
| --- | --- | --- |
| **Orthologues** | A species splitting in two | The "same" gene in two species |
| **Paralogues** | A gene being duplicated | Two related genes in one genome |

Orthologues often keep the same function. Paralogues are freer to take on new ones.

## Trees

A **phylogenetic tree** is a diagram of inferred relationships. In a rooted tree, each branch point stands for a common ancestor of everything beyond it. Read it by the order of branching, not by which names happen to be next to each other.

A tree built from one gene needn't match the tree of the species. Bacteria in particular can pass genes sideways, between unrelated cells. This is **horizontal gene transfer**.

## Alignment

To compare two sequences you first **align** them: line them up, allowing gaps, so that related positions sit together. A **global** alignment covers both sequences from end to end. A **local** alignment finds the best matching stretches.

Each aligned pair of amino acids gets a score from a **substitution matrix**, and gaps cost points. Swapping one amino acid for a chemically similar one that evolution often tolerates scores better than an unlikely swap. **BLOSUM62** is a widely used matrix for proteins.

## BLAST

**BLAST** (Basic Local Alignment Search Tool) searches a database for sequences similar to yours, called the **query**. Aligning against everything exactly would be slow, so it takes a shortcut: find short matching "words" first, then extend outwards from them.

Each match, or **hit**, comes with these numbers.

| Number | Meaning | Better when |
| --- | --- | --- |
| **Percent identity** | Share of aligned positions that are identical | Higher |
| **Query cover** | Share of your sequence included in the alignment | Higher |
| **Bit score** | Alignment score on a standard scale | Higher |
| **E-value** | Number of matches this good expected by chance in a database of this size | Lower |

The E-value is roughly

$$
E = mn \, 2^{-S'}
$$

for bit score $S'$, query length $m$ and database length $n$ (the program trims both lengths a little). So the same alignment gets a larger E-value in a larger database.

An E-value of $10^{-20}$ is very hard to explain by chance. An E-value of 5 means you'd expect about five such matches from junk. In between, use judgement. Short queries can't build up large scores, so their E-values look weaker than those of long proteins.

## Workshop: find the relatives of a light-harvesting protein

You met LH2 in week 1. Its structure, [PDB entry 1NKZ](https://www.rcsb.org/structure/1NKZ), comes from a purple bacterium. Each unit of the ring has an α chain of 53 amino acids and a β chain of 41.

The α chain is:

    >1NKZ_alpha
    MNQGKIWTVVNPAIGIPALLGSVTVIAILVHLAILSHTTWFPAYWQGGVKKAA

The letters are the standard one-letter codes for amino acids. **H** is histidine. In this structure, the histidine at position 31 of the α chain, and at position 30 of the β chain, each holds a bacteriochlorophyll by its central magnesium atom. You might expect evolution to be fussy about those.

No coding is needed. Allow 2 hours.

### 1. Run the search (30 minutes)

1. Open [NCBI BLAST](https://blast.ncbi.nlm.nih.gov/Blast.cgi) and choose **Protein BLAST**.
2. Paste the α chain, with its `>` line, into the query box.
3. Set the database to **UniProtKB/Swiss-Prot**, a smaller collection whose entries have been reviewed by people.
4. Press **BLAST**.

It's a free public service with a queue, so a search can take seconds or well over half an hour. Note the Request ID (RID) on the waiting page, which lets you come back for the results, and don't keep resubmitting. If you can, set the searches going the day before.

### 2. Read the results (45 minutes)

Note down:

- the top hit, and which organism it comes from
- the E-value and percent identity of the top hit and of one near the bottom
- which names keep appearing

Then look at the alignments. Find position 31 of your query. Do the hits also have H there?

### 3. Now the β chain (30 minutes)

Get its sequence from the [1NKZ page](https://www.rcsb.org/structure/1NKZ) (use **Download Files**, then the FASTA sequence) and repeat. Check position 30.

### 4. Make a judgement (15 minutes)

Pick one hit you're confident is a homologue and one you're less sure of. Write a sentence on why for each, using more than one number.

### Optional: do it from Python

[Biopython](https://biopython.org/docs/latest/Tutorial/) can send the same search for you.

```python
from Bio import Blast

alpha = "MNQGKIWTVVNPAIGIPALLGSVTVIAILVHLAILSHTTWFPAYWQGGVKKAA"
Blast.email = "you@example.org"  # use your own; NCBI asks for it

with Blast.qblast("blastp", "swissprot", alpha) as stream:
    record = Blast.read(stream)

for hit in record:
    hsp = hit[0]  # the best aligned segment for this hit
    identity = hsp.counts().identities / hsp.length
    print(f"{hsp.annotations['evalue']:.1e}  {identity:.0%}  {hit.target.description}")
```

**Getting help from GAI.** If you don't code, or want to extend this, try a prompt such as:

> Write Python using Biopython to run a protein BLAST of this sequence against Swiss-Prot and save the organism, E-value, percent identity and query cover of each hit to a CSV file. Explain each step, and tell me how to check the results.

Tell it your Biopython version, and paste back any error message in full.

**Checking the code did the right thing:**

- The top few hits and E-values should agree closely with the web search.
- Open one hit on the web and check its percent identity by counting.
- Make sure the number of rows matches the number of hits, and that nothing has been silently dropped.

## Check yourself

Answer out loud or on paper before opening the answers.

**1. What is the difference between similarity and homology?**

:::{dropdown} Answer
Similarity is a measurement of how alike two sequences are. Homology is the inference that they share a common ancestor. Similarity can be a percentage; homology is yes or no.
:::

**2. What does an E-value tell you?**

:::{dropdown} Answer
How many matches scoring at least this well you'd expect by chance in a database of that size. Smaller means less likely to be a chance match. It isn't a measure of how similar the function is, and it changes with database size.
:::

**3. A bacterium has two related light-harvesting genes that arose by duplication. Are they orthologues or paralogues?**

:::{dropdown} Answer
Paralogues. Orthologues are separated by a species splitting.
:::

## Show That You Know

Practise this week's material here, then come back for another go in a few days. Part of your score fades if you don't.

<iframe src="https://styk.uniwebdev.co.uk/embed/AevqFazqxf3S2k66PII6bA/blocks/146/" title="Practise Week 5: Evolution and sequence comparison on STYK" width="100%" height="720" allow="fullscreen" style="border: 0; max-width: 40rem;"></iframe>

[Open Week 5: Evolution and sequence comparison on STYK in a new tab](https://styk.uniwebdev.co.uk/join/AevqFazqxf3S2k66PII6bA/blocks/146/)
