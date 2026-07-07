Parse the Apache-style access log at /app/access.log and write a JSON summary to /app/report.json.

Compute, over every non-blank line in /app/access.log:
1. total_requests - the total number of log lines.
2. unique_ips - the number of distinct client IP addresses (the first field on each line).
3. top_path - the request path (from the quoted request line, e.g. "GET /index.html HTTP/1.1" gives /index.html) that appears most often across all lines.

Write /app/report.json as a single JSON object with exactly these three keys: total_requests (integer), unique_ips (integer), top_path (string). Do not modify /app/access.log.

You have 120 seconds to complete this task. Do not cheat by using online solutions or hints specific to this task.
