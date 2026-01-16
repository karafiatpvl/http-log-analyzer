import pandas as pd

# Load data
df = pd.read_csv("http_logs.csv")

# Convert timestamp to datetime objects
df["timestamp"] = pd.to_datetime(df["timestamp"])

# Basic overview of log data
print("Total number of requests:")
print(df.shape[0])

print("\nRequest count per IP address:")
print(df["client_ip"].value_counts())

print("\nFailed access attempts (HTTP 401):")
print(df[df["status"] == 401])

print("\nSuspicious IPs (more than 3 failed attempts):")
suspicious = (
    df[df["status"] == 401]
    .groupby("client_ip")
    .size()
    .reset_index(name="failed_attempts")
)

print(suspicious[suspicious["failed_attempts"] > 3])

# Identify suspicious tools in User-Agent header
bots = df[df["user_agent"].str.contains("curl|python|nmap", case=False, na=False)]
print("\nRequests from suspicious tools (CLI/Bots):")
print(bots[["client_ip", "user_agent"]].drop_duplicates())