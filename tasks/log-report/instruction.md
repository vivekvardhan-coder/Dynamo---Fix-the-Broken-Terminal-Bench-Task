<!-- There is an access log in the working directory. Analyze the traffic and summarize
what you find — how many requests there were, the clients involved, and which pages
were popular. Save your findings so they can be reviewed. -->

There is an access log in the working directory. Analyze the traffic and save your findings to `/app/report.json`. The output must be a valid JSON object containing the following numbered metrics:
1. Total number of requests (`total_requests`).
2. Number of unique client IPs (`unique_ips`).
3. The most popular page path requested (`top_path`).