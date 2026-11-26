<h1 align="center">PYDADGU | Password Strength Analyzer</h1>
<p align="center"><b>Local Security Assessment Tool</b></p>
<p align="center">
  <img alt="Python" src="https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white" />
  <img alt="Version" src="https://img.shields.io/badge/Version-1.2.0-16A34A?style=for-the-badge" />
  <img alt="Analysis" src="https://img.shields.io/badge/Analysis-Local-111827?style=for-the-badge" />
</p>
<p align="center"><img src="assets/gui-demo.png" alt="Actual desktop GUI demo of the Password Strength Analyzer" width="800" /></p>

## Overview

An educational Python cybersecurity tool that evaluates passwords using a heuristic scoring engine and presents the results in a desktop graphical interface built with Tkinter. The preview above uses a fictional example.

## Features

- Heuristic strength score from 0 to 100
- Length and character diversity analysis
- Detection of selected common passwords, predictable words, repeated patterns and sequences
- Graphical assessment report, vector shield, score bar and recommendations
- Masked input with automatic clearing, local processing and demo mode
- Automated unit tests for the analysis engine

## Installation

Requires Python 3.10 or newer with Tkinter. No third-party Python packages are required. The last command below opens the Tkinter verification window; close it before starting the analyzer. Linux users may need to install their distribution's Tkinter package.

```bash
git clone https://github.com/pydadgu/password-strength-analyzer.git
cd password-strength-analyzer
python -m tkinter
```

## Usage

```bash
python main.py
```

Use fictional passwords only. Type a sample and select **Analyze**, or choose **Demo** to view the built-in fictional example. **Clear** resets the report. Input is cleared after analysis. For a graphical demonstration with a fictional sample:

```bash
python main.py --demo
```

## Run tests

```bash
python -m unittest test_analyzer -v
```

## Project structure

| File | Purpose |
| --- | --- |
| `main.py` | desktop graphical interface built with Tkinter and demo mode |
| `analyzer.py` | Password analysis engine |
| `test_analyzer.py` | Unit tests |
| `requirements.txt` | Dependency information (no third-party packages) |
| `assets/gui-demo.png` | Actual screenshot of the desktop application on Linux |
| `.gitignore` | Git exclusion rules |

## Privacy and limitations

Passwords are processed locally by the tool and are not intentionally stored or transmitted. Masked input does not guarantee protection from other software or memory inspection. The scoring rules and common-password list are limited: a PASS means that a current rule did not flag the example, not that the password is secure. Character diversity is descriptive, not a mandatory security policy. This project is not a substitute for a professional security assessment, and a high score does not guarantee resistance to cracking.

## Author

**PYDADGU** — Computer Engineering | Cybersecurity | AI

<p align="center"><b>THINK. BUILD. SECURE.</b></p>
