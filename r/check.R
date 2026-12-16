# Run a Codio code test from R and wait for its result: an "add-in" in a few lines.
#
#   source("~/workspace/r/check.R")
#   check_assessment("test-r-stats")
#
# Uses `codio-tools` by name when the stack puts it on R's PATH,
# otherwise the full path (works in any box).

codio_tools <- function() {
  path <- Sys.which("codio-tools")
  if (nzchar(path)) path else "/usr/share/codio-tools/codio-tools"
}

check_assessment <- function(id) {
  tool <- codio_tools()
  # stderr = TRUE: show refusals such as "Number of allowed attempts exceeded".
  run <- suppressWarnings(system2(tool, c("assessment", "run", id), stdout = TRUE, stderr = TRUE))
  cat(run, sep = "\n")
  # `run` prints JSON with "runId"; base R has no JSON parser, so take it with a regex.
  text <- paste(run, collapse = "")
  if (!grepl('"runId"', text)) stop("no runId in the output above")
  run_id <- sub('.*"runId"[[:space:]]*:[[:space:]]*"([^"]+)".*', "\\1", text)
  result <- system2(tool, c("assessment", "status", "--wait", run_id), stdout = TRUE)
  cat(result, sep = "\n")
  invisible(result)
}
