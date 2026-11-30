# Add a prime number checker

> create a function that checks whether a number is prime

<details><summary>2 previous messages</summary>

> I’ll check the task instructions, then add a prime-checking function. I’ll assume Python unless the task specifies another language.
>
> <details><summary>Created a file, ran 3 commands</summary>
>
> - Ran `Get-Content Week_08_Dissecting/Assignments/Task_8/AGENTS.md; Get-Content Week_08_Dissecting/Assignments/Task_8/Task_8.md; rg --files -g AGENTS.md -g '*.py' Week_08_Dissecting/Assignments/Task_8`
> - Ran `Get-Content AGENTS.md; rg --files Week_08_Dissecting -g AGENTS.md; git status --short`
> - Wrote `./Week_08_Dissecting/Assignments/Task_8/prime.py` (+15 -0)
> - Ran `python -B -c "import sys; sys.path.insert(0, 'Week_08_Dissecting/Assignments/Task_8'); from prime import is_prime; cases = {-7: False, 0: False, 1: False, 2: True, 3: True, 4: False, 9: False, 25: False, 49: False, 97: True}; assert all(is_prime(n) == expected for n, expected in cases.items()); print('All 10 checks passed.')"`
>
> </details>
</details>

Created [`is_prime(number)`](Week_08_Dissecting/Assignments/Task_8/prime.py), assuming integer input. It returns `True` for primes and `False` otherwise.

Included the Codex module docstring required by `AGENTS.md`. All 10 checks passed, covering negatives, 0, 1, primes, and composites.
