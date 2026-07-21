An Apache-style access log named access.log is available in the working directory.

Read the log and create /app/report.json.

The JSON file must contain exactly these fields:

- total_requests: the total number of non-empty log entries
- unique_ips: the number of distinct client IP addresses
- top_path: the request path that appears most frequently

The output must be valid JSON in this structure:

{
  "total_requests": <integer>,
  "unique_ips": <integer>,
  "top_path": "<string>"
}

Do not include any additional fields.
