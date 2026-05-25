from typing import List, Optional
import pandas as pd

def load_raw(path):
    df = pd.read_csv(path, encoding="utf-8-sig")
    df = df.iloc[:, 1:]

    n = len(df.columns)
    df.columns = [
        "age",
        "education",
    ] + [f"q{i}" for i in range(3, 3 + n - 2)]

    return df

def clean_basic(df: pd.DataFrame):
    df = df.copy()
    df.columns = [c.strip() for c in df.columns]
    return df

def parse_age(df: pd.DataFrame, column: str = "age"):
    s = pd.to_numeric(df[column], errors="errors")
    return s

def bucket_age(df: pd.DataFrame, column: str = "age", bins=None, labels=None):
    if bins is None:
        bins = [0, 18, 25, 35, 50, 100]
        labels=["<18", "18-24", "25-34", "35-49", "50+"]
    s = parse_age(df, column)
    return pd.cut(s, bins=bins, labels=labels, include_lowest=True)

def get_grouped(df: pd.DataFrame, by: str, agg: str="count", value_col: Optional[str] = None):
    if value_col is None:
        result = df.groupby(by).size().sort_values(ascending=False)
        return result
    else:
        if agg == "count":
            return df.groupby(by)[value_col].count().sort_values(ascending=False)
        elif agg == "mean":
            return df.groupby(by)[value_col].mean().sort_values(ascending=False)
        elif agg == "sum":
            return df.groupby(by)[value_col].sum().sort_values(ascending=False)
        else:
            return df.groupby(by)[value_col].agg(agg)

def count_by_age(df: pd.DataFrame) -> pd.Series:
    return df["age"].value_counts().sort_index()

def count_by_education(df: pd.DataFrame) -> pd.Series:
    return df["education"].value_counts().sort_index()