Three code tests grade the files in `python/`. As shipped, each one gives **50 of 100** points (partial points). Each test allows **3 attempts**.
The grading scripts and unit tests are in `.guides/secure`; students do not see that folder.

| Test | Assessment id | File | Grading |
|---|---|---|---|
| Standard Code Test | `code-output-compare-sum` | `python/sum_numbers.py` | 4 output cases, 25 points each |
| Advanced Code Test, custom script | `test-custom-calc` | `python/calc.py` | `.guides/secure/grade_calc.py`, 25 points per function |
| Advanced Code Test, Python Unit Test | `test-unittest-text` | `python/text_tools.py` | `.guides/secure/test_text_tools.py`, 25 points per test |

## Option 1: Check It

{Check It!|assessment}(code-output-compare-sum)

{Check It!|assessment}(test-custom-calc)

{Check It!|assessment}(test-unittest-text)

## Option 2: the terminal

`run` starts a test and prints a `runId` at once; `status --wait` waits for the result and prints it as JSON:

```
codio-tools assessment run test-custom-calc
codio-tools assessment status --wait <runId>
```

All three tests in one go:

```
for id in code-output-compare-sum test-custom-calc test-unittest-text; do
  out=$(codio-tools assessment run $id 2>&1)
  rid=$(echo "$out" | grep -o '"runId": *"[^"]*"' | cut -d'"' -f4)
  echo "== $id ${rid:-(no run)}"
  if [ -z "$rid" ]; then echo "$out"; continue; fi
  codio-tools assessment status --wait "$rid"
done
```

A student's run counts as a **Check It** attempt: it shows up above under LAST RUN and in the teacher's course progress.
In the author project, runs test the current draft and are not recorded.

## Attempt limit

Every run uses one of the 3 attempts, the same as **Check It**. The 4th run of a test is refused at once, without a `runId`:

```
ALREADY_EXISTS: Number of allowed attempts exceeded
```

The loop above prints this message for that test and goes on with the next one.

## Get 0, 50 or 100 points

Each file has the same comments at the top:

- **50**: leave the file as it is.
- **100**: fix the lines marked `# bug` (in `sum_numbers.py`: remove `if n > 0`).
- **0**: uncomment the `raise ...` line at the top.

[Open a terminal](open_terminal)
