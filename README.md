# codio-tools assessment run: example

A small Codio assignment that shows how to run code tests from the box terminal and from RStudio, with
`codio-tools assessment run` / `codio-tools assessment status`. These commands run the same test as the
guide's **Check It** button, including grading files from `.guides/secure` that students cannot see.

Every test uses partial points, allows **3 attempts** per student and gives **50 of 100** as shipped. A one-line change gives **100** or **0**
(see the comments at the top of each file).

## Files

| Path | What it is |
|---|---|
| `python/sum_numbers.py` | Code for the Standard Code Test `code-output-compare-sum` (4 output cases) |
| `python/calc.py` | Code for the Advanced Code Test `test-custom-calc` (custom grading script) |
| `python/text_tools.py` | Code for the Advanced Code Test `test-unittest-text` (Python Unit Test) |
| `r/stats.R` | Code for the Advanced Code Test `test-r-stats` (custom script that runs `Rscript`) |
| `r/check.R` | `check_assessment(id)`: run + status from the R console, an "add-in" in a few lines |
| `.guides/secure/` | Hidden grading scripts and unit tests |
| `.guides/assessments/` | The four tests; the file name without `.json` is the id for `codio-tools` |
| `.guides/content/` | Two guide pages: Python (Check It + terminal), RStudio (opens RStudio, R console) |
| `.codio` | Menu **Preview → RStudio** (port 8787) |

## Import

Course → **Edit Assignments → Add Assignment → Import → Git URL** with this repository's URL, then **Publish**.

- **Python page only:** any stack where `python` runs Python 3 (for example Codio Ubuntu 26.04 or Super Stack).
- **Both pages:** the RStudio stack below. One assignment has one stack, and `python` is in that stack too.

## Commands

```
codio-tools assessment run <assessment id>      # prints JSON with "runId" at once
codio-tools assessment status --wait <runId>     # waits and prints the result (status, points, feedback)
codio-tools assessment status <runId>            # without --wait: in_progress until it ends
```

- In the **author project** a run tests the current draft and is not recorded.
- In a **student project** a run tests the published version and counts as a Check It attempt
  (guide LAST RUN, course progress, attempt limit).

## Attempt limit

Each test allows 3 attempts (`maxAttemptsCount` in `.guides/assessments/*.json`). In a student project
every `run` uses one attempt, the same as **Check It**. The 4th `run` of the same test is refused at once,
without a `runId`:

```
ALREADY_EXISTS: Number of allowed attempts exceeded
```

`codio-tools` exits with code 1, and the guide no longer shows "N left" for that test. In a group project the
group shares the 3 attempts. Author runs are not recorded, so the limit is reached only in a student project.
To try it again, the teacher resets the student's assignment (or set `maxAttemptsCount` to 0 for no limit).

## RStudio stack

Do this once in a project of your own on Codio Ubuntu 26.04 (or 22.04), then use the stack for the assignment.

1. **Tools → Install Software → R Studio.**
2. RStudio from Install Software does not start (December 2026: "Failed to read database options from
   /etc/rstudio/database.conf: Permission denied"). Fix:
   ```
   sudo chown codio /etc/rstudio/database.conf
   ```
   RStudio opens at **Preview → RStudio** after about 15 seconds.
3. Let R find `codio-tools` by name (RStudio does not read the terminal's PATH):
   ```
   echo 'PATH=${PATH}:/usr/share/codio-tools' | sudo tee -a /etc/R/Renviron.site
   ```
   Without it, `r/check.R` falls back to the full path `/usr/share/codio-tools/codio-tools`.
4. Remove your own RStudio session, or students get "Session restored from your saved work":
   ```
   sudo systemctl stop rstudio-server-codio; rm -r ~/.local/share/rstudio; sudo systemctl start rstudio-server-codio
   ```
   Do not open RStudio again before the next step.
5. **Project → Stack → Create New...** (about 4 minutes). Choose that stack when you import this assignment.

## Get 0, 50 or 100

| File | 50 (as shipped) | 100 | 0 |
|---|---|---|---|
| `python/sum_numbers.py` | negative numbers skipped | remove `if n > 0` | uncomment `raise SystemExit(...)` |
| `python/calc.py` | `mul`, `div` wrong | fix the `# bug` lines | uncomment `raise Exception(...)` |
| `python/text_tools.py` | `reverse`, `is_palindrome` wrong | fix the `# bug` lines | uncomment `raise Exception(...)` |
| `r/stats.R` | `my_mean`, `my_range` wrong | fix the `# bug` lines | uncomment `stop(...)` |
