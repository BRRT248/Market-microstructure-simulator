
import argparse, pandas as pd, numpy as np, matplotlib.pyplot as plt
from pathlib import Path
def main(artifacts, outdir):
    outdir=Path(outdir); outdir.mkdir(parents=True, exist_ok=True)
    px=pd.read_csv(Path(artifacts)/"price_path.csv"); res=pd.read_csv(Path(artifacts)/"results.csv"); sch=pd.read_csv(Path(artifacts)/"schedules.csv")
    plt.figure(); plt.plot(px["t"], px["mid"]); plt.title("Mid Price Path"); plt.tight_layout(); plt.savefig(outdir/"price_path.png"); plt.close()
    plt.figure(); plt.bar(res["strategy"], res["slippage"]); plt.title("Slippage vs Start Mid"); plt.tight_layout(); plt.savefig(outdir/"slippage_boxplot.png"); plt.close()
    plt.figure(); plt.plot(sch["twap"], label="TWAP"); plt.plot(sch["vwap"], label="VWAP"); plt.plot(sch["pov"], label="POV"); plt.title("Execution Schedules"); plt.legend(); plt.tight_layout(); plt.savefig(outdir/"execution_schedule.png"); plt.close()
if __name__=="__main__":
    p=argparse.ArgumentParser(); p.add_argument("--artifacts", type=str, default="artifacts"); p.add_argument("--outdir", type=str, default="figures"); a=p.parse_args(); main(a.artifacts,a.outdir)
