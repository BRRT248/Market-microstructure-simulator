
import argparse, numpy as np, pandas as pd
from pathlib import Path
def twap(total_qty, n_slices):
    q=np.full(n_slices, total_qty//n_slices); q[:total_qty % n_slices]+=1; return q
def vwap(total_qty, vols):
    w=vols/vols.sum(); return np.round(w*total_qty).astype(int)
def pov(total_qty, vols, participation=0.1):
    target=np.round(vols*participation).astype(int); diff=total_qty-target.sum()
    if diff>0: target[:diff]+=1; return target
def execute(quotes, schedule):
    k=0.02; prices=[]
    for i,qty in enumerate(schedule):
        row=quotes.iloc[i]
        if qty<=0: continue
        impact=k*(qty/max(row["vol"],1)); fill=row["ask"]*(1+impact); prices.append((fill,qty))
    if not prices: return np.nan
    cost=sum(p*q for p,q in prices); qty=sum(q for _,q in prices); return cost/qty
def main(data, artifacts):
    artifacts=Path(artifacts); artifacts.mkdir(parents=True, exist_ok=True)
    qt=pd.read_csv(data); total=50_000; slices=50; vols=qt["vol"].values[:slices]
    tw=twap(total, slices); vw=vwap(total, vols); pv=pov(total, vols, participation=0.1)
    tw_px=execute(qt.iloc[:slices], tw); vw_px=execute(qt.iloc[:slices], vw); pv_px=execute(qt.iloc[:slices], pv)
    mid_start=qt["mid"].iloc[0]
    pd.DataFrame({"strategy":["TWAP","VWAP","POV"],"avg_price":[tw_px,vw_px,pv_px],"slippage":[tw_px-mid_start, vw_px-mid_start, pv_px-mid_start]}).to_csv(artifacts/"results.csv", index=False)
    pd.DataFrame({"t":qt["t"], "mid":qt["mid"]}).to_csv(artifacts/"price_path.csv", index=False)
    pd.DataFrame({"twap":tw, "vwap":vw, "pov":pv}).to_csv(artifacts/"schedules.csv", index=False)
if __name__=="__main__":
    p=argparse.ArgumentParser(); p.add_argument("--data", type=str, default="data/quotes.csv"); p.add_argument("--artifacts", type=str, default="artifacts"); a=p.parse_args(); main(a.data,a.artifacts)
