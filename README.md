# Rosalind solutions

My solutions to [Rosalind](https://rosalind.info) problems: bioinformatics and programming exercises in Python.

**Author:** Lesly Kelly Fähnrich · Chemist (M.Sc. Optics and Photonics, KIT) · Data Science
Rosalind profile: <!-- add your Rosalind username link here -->

## Why this repository

I use Rosalind to practise Python and to learn the basics of bioinformatics (DNA, RNA, proteins, sequence analysis).
Each solution is a short script that reads the Rosalind dataset from a file and writes the answer to a file.

## Solved problems

| Section | ID | Problem | Solution | Concepts |
| --- | --- | --- | --- | --- |

| Python Village | INI5 | [Working with Files](https://rosalind.info/problems/ini5/) | [ini5.py](python-village/ini5.py) | reading and writing files, loops |

| Python Village | INI6 | [Dictionaries](https://rosalind.info/problems/ini6/) | [ini6.py](python-village/ini6.py) | dictionaries, counting words |

| Bioinformatics Stronghold | DNA | [Counting DNA Nucleotides](https://rosalind.info/problems/dna/) | [dna.py](bioinformatics-stronghold/dna.py) | counting, dictionaries |

| Bioinformatics Stronghold | RNA | [Transcribing DNA into RNA](https://rosalind.info/problems/rna/) | [rna.py](bioinformatics-stronghold/rna.py) | loops, string building |

| Bioinformatics Stronghold | REVC | [Complementing a Strand of DNA](https://rosalind.info/problems/revc/) | [revc.py](bioinformatics-stronghold/revc.py) | dictionaries, string reversal |

| Bioinformatics Stronghold | FIB | [Rabbits and Recurrence Relations](https://rosalind.info/problems/fib/) | [fib.py](bioinformatics-stronghold/fib.py) | recurrence relations, dynamic programming, lists |

## How to run

1. Download the dataset from the problem page and save it in the `data/` folder.
2. From the repository folder, run:

```bash
python python-village/ini5.py
```

The answer is written to `data/output_ini5.txt`. Datasets and outputs are not stored in this repository (see `.gitignore`).

## Tools

Python 3.12 · VS Code · Git
