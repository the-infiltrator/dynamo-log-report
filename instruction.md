The file `/app/access.log` contains Apache-style access log lines, one request per line. Each line begins with the client IP address, and the requested path appears inside the quoted request (for example `"GET /index.html HTTP/1.1"`).

Analyze the log and write a JSON summary to the absolute path `/app/report.json`. The file must be a single JSON object with exactly these keys:

- `total_requests` (integer): the number of request lines in the log (ignore blank lines).
- `unique_ips` (integer): the number of distinct client IP addresses (the first whitespace-separated field of each line).
- `top_path` (string): the request path that appears most often across all requests.

Success criteria:

1. `/app/report.json` exists and contains a single valid JSON object with the keys `total_requests`, `unique_ips`, and `top_path`.
2. `total_requests` equals the number of request lines in `/app/access.log`.
3. `unique_ips` equals the number of distinct client IP addresses in the log.
4. `top_path` equals the most frequently requested path in the log.
