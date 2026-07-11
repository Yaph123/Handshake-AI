There's an Apache-style access log at /app/access.log. Parse it and write a
summary report to /app/report.json.

The report must be a JSON object with exactly these three keys:
- total_requests: the total number of log lines (requests) in the file
- unique_ips: the number of distinct client IP addresses that appear
- top_path: the request path (e.g. /index.html) that appears most often

Your solution is complete when:
1. /app/report.json exists and contains valid JSON.
2. total_requests equals the number of request lines in the access log.
3. unique_ips equals the number of distinct client IPs in the log.
4. top_path equals the single most frequently requested path in the log.