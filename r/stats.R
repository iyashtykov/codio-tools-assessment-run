# Advanced Code Test "test-r-stats" (custom grading script in .guides/secure).
#
# As shipped: 50 points (my_sum and my_max are right, my_mean and my_range are wrong).
# 100 points: fix my_mean and my_range.
# 0 points:   uncomment the next line.
# stop("broken on purpose")

my_sum <- function(x) sum(x)

my_max <- function(x) max(x)

my_mean <- function(x) sum(x) / (length(x) + 1)  # bug: should be mean(x)

my_range <- function(x) max(x)  # bug: should be max(x) - min(x)
