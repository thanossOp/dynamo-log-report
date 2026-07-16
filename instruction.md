You are given an Apache-style access log at:

- Input log: `/app/access.log`

Write code to analyze this log and produce a JSON summary report at:

- Output file: `/app/report.json`

The JSON report must:

1. Be valid JSON and saved to `/app/report.json`.
2. Include the total number of requests in a field named `total_requests`.
3. Include the number of unique client IP addresses in a field named `unique_ips`.
4. Include the single most frequently requested path in a field named `top_path`.

You have 120 seconds to complete this task.