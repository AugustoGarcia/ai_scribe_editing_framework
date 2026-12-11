import sys
from pathlib import Path
import numpy as np
import pandas as pd
from config import DATE, DRAFT, FINAL, MATCH, FINAL_MATCH, PROFILES, WCCC, WOCC
from metrics import lexical, semantic, clinical, profile
from ewma import mcewma

src = Path(sys.argv[1] if len(sys.argv) > 1 else "data/example.csv")
out = Path("output")
out.mkdir(exist_ok=True)

df = pd.read_csv(src, keep_default_na=False)
df[MATCH] = df[MATCH].astype(str).str.upper().eq("TRUE")
df[FINAL_MATCH] = df[FINAL_MATCH].astype(str).str.upper().eq("TRUE")
df["week"] = pd.to_datetime(df[DATE]).dt.to_period("W-SUN").dt.start_time

cand = (~df[MATCH]) & df[FINAL_MATCH] & df[FINAL].ne("")
df["clinical"] = np.nan
df.loc[cand, "clinical"] = [clinical(a, b) for a, b in zip(df.loc[cand, DRAFT], df.loc[cand, FINAL])]
df["profile"] = [profile(a, b, m, f, c) for a, b, m, f, c in zip(df[DRAFT], df[FINAL], df[MATCH], df[FINAL_MATCH], df["clinical"])]

edited = df["profile"].isin([WCCC, WOCC])
df.loc[~edited, "clinical"] = np.nan
df["lexical"] = np.nan
df["semantic"] = np.nan
df.loc[edited, "lexical"] = [lexical(a, b) for a, b in zip(df.loc[edited, DRAFT], df.loc[edited, FINAL])]
df.loc[edited, "semantic"] = semantic(df.loc[edited, DRAFT], df.loc[edited, FINAL])
df.drop(columns="week").to_csv(out / "metrics.csv", index=False)

weeks = pd.date_range(df["week"].min(), df["week"].max(), freq="7D")
g = df.groupby("week")
series = {
    "lexical": g["lexical"].mean(),
    "semantic": g["semantic"].mean(),
    "clinical": df[df["profile"] == WCCC].groupby("week")["clinical"].mean(),
    **{p: 100 * g["profile"].apply(lambda s, p=p: (s == p).mean()) for p in PROFILES},
}
pd.concat([mcewma(s.reindex(weeks)).assign(week=weeks, measure=k) for k, s in series.items()]).to_csv(out / "ewma.csv", index=False)
