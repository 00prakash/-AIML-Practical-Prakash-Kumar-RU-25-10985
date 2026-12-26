# AIML-Practical-Prakash-Kumar-RU-25-10985

**Name:** Prakash Kumar
**Roll No:** ERP:RU-25-10985

# Intro to AIML - Practicals & Tutorials

Folder structure:
- `AIML-Practical/`
  - `Unit - 01` (P01-P06 in Prolog `.pl`, tutorials T1-T3)
  - `Unit - 02` (P07-P12 in Prolog `.pl`, tutorials T4-T6)
  - `Unit - 03` (P13-P18 in Python `.py`, tutorials T7-T9)
  - `Unit - 04` (P19-P24 in Python `.py`, tutorials T10-T12)
  - `Unit - 05` (P25-P30 in Python `.py`, tutorials T13-T15)

Each unit folder also contains `Tutorial_Solutions.md` (worked answers) and `T##_*.py` scripts for tutorials that need a calculation or trace.

## How to run
**Prolog (Units 1-2)** - SWI-Prolog:
```
swipl -q -f P01_student_course_kb.pl -t halt
```
(`P01` and `P04` also have a `_visualprolog.pro` version for Visual Prolog.)

**Python (Units 3-5)** - Python 3.9+ (`pip install numpy pandas matplotlib` for Unit 5):
```
python P13_blocks_world.py
```
P17 and P18 accept `-i` (interactive); P23 accepts `-p` (play against the AI).
