
import argparse, numpy as np, pandas as pd
from pathlib import Path
def simulate(n=2000, seed=42):
    rng=np.random.default_rng(seed); mid=100 + rng.normal(0,0.1,n).cumsum(); spread=rng.uniform(0.01,0.05,n)
    bid=mid-spread/2; ask=mid+spread/2; vol=rng.lognormal(5,0.4,n)
    return pd.DataFrame(dict(t=np.arange(n), mid=mid, bid=bid, ask=ask, vol=vol))
def main(n,out):
    out=Path(out); out.parent.mkdir(parents=True, exist_ok=True); simulate(n).to_csv(out,index=False)
if __name__=="__main__":
    p=argparse.ArgumentParser(); p.add_argument("--n", type=int, default=2000); p.add_argument("--out", type=str, default="data/quotes.csv"); a=p.parse_args(); main(a.n,a.out)
