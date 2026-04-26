import pandas as pd
import random
from datetime import datetime, timedelta

ips = [
    "192.168.1.10",
    "192.168.1.20",
    "192.168.1.30",
    "192.168.1.40",
    "192.168.1.50",
    "10.0.0.5",
    "10.0.0.8"
]

actions = ["login", "file_access", "password_change"]
status = ["success", "failed"]

rows = []

start_time = datetime.now()

for i in range(5000):

    timestamp = start_time + timedelta(seconds=i*5)

    ip = random.choice(ips)

    action = random.choice(actions)

    result = random.choice(status)

    rows.append([timestamp, ip, action, result])

df = pd.DataFrame(rows, columns=[
    "timestamp",
    "ip_address",
    "action",
    "status"
])

# إضافة هجوم brute force متعمد
for i in range(30):
    rows.append([
        start_time + timedelta(seconds=600+i),
        "185.220.101.5",
        "login",
        "failed"
    ])

df = pd.DataFrame(rows, columns=[
    "timestamp",
    "ip_address",
    "action",
    "status"
])

df.to_csv("data/security_logs.csv", index=False)

print("Dataset created!")
for i in range(40):

    rows.append([
        start_time + timedelta(seconds=800+i),
        "185.220.101.99",
        "login",
        "failed"
    ])