# Explain test_analysis.py

> Spawn one subagent to read Week_03_Prompting\Assignments\Task_4\test_analysis.py and explain its purpose, inputs, and outputs concisely. Use only one subagent, do not allow further delegation, and summarize its result when it finishes.

<details><summary>Worked for 12s</summary>

> I’ll ask one subagent to read the file and explain its purpose, inputs, and outputs, with no further delegation.
>
> Subagent action
>
> Action: wait
> Status: completed
> Receiver threads: 0
</details>

The single subagent finished without further delegation.

- **Purpose:** Four unit tests validate statistical functions in `analyze.py`: McNemar tests, permutation p-values, Holm correction, and paired bootstrap confidence intervals.
- **Inputs:** Hard-coded examples, a NumPy stratum mask, random seed `2026`, and 1,000 bootstrap samples. No external files or user input.
- **Outputs:** `unittest` pass/fail results and assertion details; no saved files.

Assumption: the local `analyze` module and NumPy are available.
