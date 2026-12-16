---
title: BioCrash
short_title: Introduction
subtitle: A crash course in Bioinformatics
---

Welcome! This is a crash course in bioinformatics, written by someone who's taking it. Yes, really.

## Who am I?

I'm Rob Treharne, a senior lecturer in the School of Biosciences at the University of Liverpool.

Here's the awkward bit: I'm a physicist by training, and I haven't formally studied biology since A-level.

## Why am I doing this?

Mainly because I'm going to need to start teaching bioinformatics soon, so I'd better understand it.

I'd also like to join in conversations with my colleagues without sounding like a total idiot.

And I want this book to show what can be done right now with generative AI (GAI) and open access sources.

## A playground for new toys

I've been waiting for GAI all my life. Blame a childhood spent reading Asimov and Philip K. Dick.

Not everyone in education is a fan. Like any tool, it can be used badly, or for completely the wrong job. I'm still learning to use it well, like everyone else. But we can now carry much of humanity's knowledge around in our pockets, and I plan to use that to supercharge my own learning.

It's also great for building things. I get a real kick out of students using my tools, and I can now make apps about a hundred times faster than when I was scrabbling around on Stack Overflow.

So this book is my playground. GAI helps me draft it, and it's the first real test for my app, **Show That You Know** (STYK).

### What's STYK?

It's practice questions that are there to help you learn, not to judge you.

The idea owes a lot to the book *Make It Stick* by Peter C. Brown, Henry L. Roediger III and Mark A. McDaniel. It showed me why something I'd always done by instinct works: going back over things again and again, with gaps in between.

Here's how it goes:

1. AI drafts objectives, notes and questions from a page of this book.
2. I check them and publish them.
3. You answer the questions.

Your score shows how well you know the material and how much of it you've covered. Stay away too long and the coverage part starts to fade. (STYK notices.)

Each week of the course will end with a link to its questions. No students have used STYK yet, so we'll find out together what works.

## Can you trust any of this?

Mostly, I hope, but keep your wits about you. I'm learning this subject, not teaching it from years of experience. I check facts and links, and I review what the AI drafts, but I can't yet spot every biology mistake on my own.

If something matters, check it against the linked sources. And if you spot an error, please tell me!

### How to report a problem

Problems are tracked as **issues** on GitHub, the site that holds this book's files. Anyone with a free GitHub account can open one:

1. Go to the [new issue page](https://github.com/rtreharne/biocrash/issues/new), signing in or signing up if asked.
2. Give it a short title, such as "Week 2: mistake in the codon example".
3. Say which page and section you mean, what looks wrong and, if you can, where you found the right answer.
4. Submit the form.

Typos, broken links and "this bit made no sense" all count. You can see what's already been reported on the [issues list](https://github.com/rtreharne/biocrash/issues). The GitHub icon near the top of each page takes you to the book's files.

## What's in the course?

The main course is **30 hours**: six weeks at five hours a week, starting on 4 January 2027. It covers:

- genomes and how we read their DNA (sequencing)
- RNA-seq, which measures which genes are switched on, and how strongly
- protein structure and design

You'll finish with a one-page research idea: a question, the data, a method and the main risk.

### Week by week

**Theory** means reading, notes, check questions and STYK. A **workshop** is hands-on work at a computer.

| Week | Topic | Theory | Workshop | Total | What you'll do in the workshop |
| --- | --- | --- | --- | --- | --- |
| 1 | [Cells, molecules and DNA](week-1.md) | 5 h | none | 5 h | |
| 2 | [From gene to protein](week-2.md) | 5 h | none | 5 h | |
| 3 | [Regulation and statistics](week-3.md) | 5 h | none | 5 h | |
| 4 | [Genomes and sequencing](week-4.md) | 4 h | 1 h | 5 h | An online introduction to bioinformatics |
| 5 | [Evolution and sequence comparison](week-5.md) | 3 h | 2 h | 5 h | Search for relatives of a light-harvesting protein with BLAST |
| 6 | RNA-seq and protein structure | none | 5 h | 5 h | RNA-seq in Galaxy and Python, then test an AlphaFold prediction |
| **Total** | | **22 h** | **8 h** | **30 h** | |

There's also a two-week extra on machine learning and deep learning, planned from 15 February 2027. It isn't about chatbots, even though one is helping me write this.

| Week | Topic | Theory | Workshop | Total | What you'll do in the workshop |
| --- | --- | --- | --- | --- | --- |
| 7 | Machine learning basics and pitfalls | 4 h | 1 h | 5 h | See how the way you split data can fool you |
| 8 | Deep learning on sequences and structures | 4 h | 1 h | 5 h | Check how confident AlphaFold is about a light-harvesting protein |
| **Total** | | **8 h** | **2 h** | **10 h** | |

Much of the reading is in free OpenStax textbooks and published papers. I link to them rather than copying them.

## The rules of the game

Nobody's checking. But you'll get more out of it if you play it this way:

1. **Do the reading first.** Each week's links are on the [reading list](reading.md). Skimming counts.
2. **Then work through the week's page.** The notes pull the reading together.
3. **Do the workshop**, if there is one.
4. **Try the "Check yourself" questions** before opening the answers. No peeking.
5. **Do STYK last.** It's there to show what has stuck, so give things a chance to stick.
6. **Keep going back to STYK.** Try again after a few days, then a week or so later, then whenever your score has faded. A few minutes is plenty.

Struggling to remember something is normal, and it's part of how it works. Get it wrong, look it up, try again another day.

## What do you need?

No biology, and you don't need to be able to code in Python. You will need to use tools, including GAI ones, that can help you write it. It also helps to be at ease with basic maths.

Right. Let's get started.
