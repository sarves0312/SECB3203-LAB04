# AI USE LOG

<!-- SECB3203 prompt log. Policy: PROPOSED - for approval by the SECB3203 course team before circulation to students. Fill in, then run: python tools/check_ai_log.py AI_USE_LOG.md --assessment <key> -->
S
- Course: SECB3203
- Assessment: Lab 4
- Student name: SARVESWARI A/P VASUTHEVAN
- Matric no: A24CS0185
- Group ID: 
- AI level: 1
- Tools cited:  Google (2026). Gemini. Retrieved 16 November 2026 from https://gemini.google.com

## Declaration (tick exactly one)

- [ ] NIL RETURN: I did not use any generative AI tool for this assessment.
- [x] I used AI. Every interaction that influenced my work is logged below. The log is true and complete.

## Entry 1

- Date: 16 November 2026, 11:15 AM
- Tool: Google (2026). Gemini. Retrieved 16 November 2026 from https://gemini.google.com
- Purpose: debug
- Prompt: `give fully edited code of lookup.py` (following errors with `_AMINO_ACIDS` not defined and incomplete codon table length)
- Output: Provided the complete, corrected code for `src/lookup.py` including the full 64-character standard amino acid string and all required functions (`count_bases`, `kmer_counts`, `shared_genes`, `safe_expression`, `translate`).
- Verified by: Ran `python -m pytest` inside the `lab04` directory, verifying that all 9 visible and custom tests passed successfully.
- My change: Adopted the complete `src/lookup.py` structure and updated the test directory execution workflow.
- Used in: `src/lookup.py` and test execution.

## Entry 2

- Date: 16 November 2026, 11:30 AM
- Tool: Google (2026). Gemini. Retrieved 16 November 2026 from https://gemini.google.com
- Purpose: debug
- Prompt: `PS C:\Users\User\Downloads\SECB3203_lab04_starter\lab04> ruff check src` (handling import sorting errors)
- Output: Explained how to resolve the `I001` ruff linting warning using the automatic `--fix` command.
- Verified by: Executed `ruff check src --fix` followed by `ruff check src` to confirm clean results.
- My change: Ran the recommended ruff command to ensure code style compliance.
- Used in: `src/lookup.py` and `src/panel.py` import blocks.