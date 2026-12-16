RStudio opens on the left (port 8787). If it does not, use **Preview → RStudio** in the menu, or [open RStudio](open_preview https://{{domain8787}}/ panel=A).

The test `test-r-stats` grades the functions in `r/stats.R` with the hidden script `.guides/secure/grade_stats.py` (it runs `Rscript`): 25 points per function, **50 of 100** as shipped, **3 attempts**.

## Run it from the R console

R starts in `/home/codio`, so use paths under `~/workspace`:

```r
source("~/workspace/r/check.R")
check_assessment("test-r-stats")
```

`r/check.R` is a small "add-in": it calls `codio-tools assessment run`, takes the `runId` from the output and calls `codio-tools assessment status --wait`. It uses `codio-tools` by name if R finds it (`Sys.which("codio-tools")`), otherwise the full path `/usr/share/codio-tools/codio-tools`.

The same by hand:

```r
system2("/usr/share/codio-tools/codio-tools", c("assessment", "run", "test-r-stats"), stdout = TRUE)
system2("/usr/share/codio-tools/codio-tools", c("assessment", "status", "--wait", "<runId>"))
```

After the 3rd attempt, `check_assessment()` prints `ALREADY_EXISTS: Number of allowed attempts exceeded` and stops with "no runId in the output above".

Or with the button:

{Check It!|assessment}(test-r-stats)

## Get 0, 50 or 100 points

Edit `r/stats.R` (in RStudio: **File → Open File → workspace/r/stats.R**) and save it:

- **50**: leave it as it is.
- **100**: fix `my_mean` and `my_range` (the lines marked `# bug`).
- **0**: uncomment `stop("broken on purpose")` at the top.

## Needs the RStudio stack

This page works only if the assignment uses a stack with RStudio: see the README of this repository, section "RStudio stack".
