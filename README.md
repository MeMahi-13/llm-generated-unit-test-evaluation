# LLM vs manual unit tests — 2-day pilot

Comparative experimental pilot for an SQA course paper.

**Title:** An Experimental Evaluation of LLM-Generated Unit Test Cases for Software Defect Detection

## What this is

10 pure Python functions, 2 seeded faults each, a researcher-written pytest-style suite, and one LLM suite. The runner scores line coverage, fault detection, redundancy, and runtime.

The LLM file in `tests/ai_tests.py` was generated in the planning session from `PROMPT.txt` plus `src/subjects.py`. It is a stand-in so the pipeline runs today. For the paper, replace that file with ChatGPT or Gemini output produced from `PROMPT.txt` without opening `src/mutants.py`, then re-run.

## Run

```bash
python run_experiment.py
```

Colab: upload this folder (or the zip), then `!python run_experiment.py`.

Outputs land in `results/`: `summary.csv`, `kill_matrix.csv`, `results.json`, `comparison.png`.

## Do not

- Edit mutants after you see the table.
- Hand-fix LLM tests and still call them AI-generated.
- Use the sample numbers from the proposal. Use `results/summary.csv`.
