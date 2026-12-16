# BioCrash

**A crash course in Bioinformatics**

A free crash course in bioinformatics, written by someone who's taking it.

**Read the book:** https://rtreharne.github.io/biocrash/

I'm [Rob Treharne](https://github.com/rtreharne), a physicist turned senior lecturer in the School of Biosciences at the University of Liverpool. I haven't formally studied biology since A-level, so I'm putting that right in public. The [introduction](introduction.md) tells the story.

## What's covered

Six weeks at about five hours a week, starting on 4 January 2027.

| Week | Topic | Page |
| --- | --- | --- |
| 1 | Cells, molecules and DNA | [Drafted](week-1.md) |
| 2 | Gene to protein | [Drafted](week-2.md) |
| 3 | Regulation and statistics | [Drafted](week-3.md) |
| 4 | Genomes and sequencing | [Drafted](week-4.md) |
| 5 | Evolution and sequence comparison | [Drafted](week-5.md) |
| 6 | RNA-seq and protein structure | To come |

A two-week extension on machine learning in bioinformatics is planned from 15 February 2027.

## Who it's for

People comfortable with basic maths who want to get to grips with bioinformatics. You don't need any biology, or to be able to code in Python. You will need to use tools, including generative AI ones, that can help you write it.

## A health warning

Generative AI helps to draft this course, and I'm a learner rather than an expert. I check what I can, but there may be mistakes. If you spot one, please [open an issue](https://github.com/rtreharne/biocrash/issues).

## Build it yourself

The book is built with [MyST](https://mystmd.org). You'll need Node.js (I use version 22).

```bash
npm install -g mystmd
git clone https://github.com/rtreharne/biocrash.git
cd biocrash
myst start
```

Then open http://localhost:3000.

## Licence

The contents of this repository are released under [CC0 1.0](LICENSE): use them however you like. Credit is appreciated but not required.

This doesn't cover the books, papers and databases that the course links to. They have their own licences. In particular, OpenStax *Biology 2e* is CC BY-NC-SA 4.0, and nothing from it is copied here.

## Front page and colours

The published site opens on `landing/index.html`. After MyST builds the book, `landing/assemble.py` puts that page at the front and adds the Light, Sepia and Negative buttons to every book page. A local preview (`myst start`) shows the book without them.

The drawing on the front page is made by `landing/draw_ring.py` from [PDB entry 1NKZ](https://www.rcsb.org/structure/1NKZ) (CC0 1.0). The font in `landing/fonts/` is Libre Baskerville, which keeps its own licence (SIL Open Font License 1.1) and is not CC0.
