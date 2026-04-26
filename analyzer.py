import pandas as pd


def load_logs(path):

    df = pd.read_csv(path)

    df["timestamp"] = pd.to_datetime(df["timestamp"])

    return df


def detect_bruteforce(df):

    failed = df[df["status"] == "failed"]

    counts = failed["ip_address"].value_counts()

    return counts[counts > 10]


def detect_suspicious_login(df):

    login_activity = df[df["action"] == "login"]

    return login_activity.groupby("ip_address").size().sort_values(ascending=False)


def detect_failed_ratio(df):

    ratio = df.groupby("ip_address")["status"].apply(
        lambda x: (x == "failed").sum() / len(x)
    )

    return ratio[ratio > 0.7]


def detect_unusual_activity(df):

    activity = df.groupby("action").size()

    return activity