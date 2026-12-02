import matplotlib
matplotlib.use("Agg")


def save(fig, out):
    import matplotlib.pyplot as plt
    plt.rcParams["svg.fonttype"] = "none"
    plt.rcParams["svg.hashsalt"] = "portfolio"
    fig.savefig(out / "overview.svg", metadata={"Date": None})
    plt.close(fig)

from ranking import rank_genes
import numpy as np
import pandas as pd
from pathlib import Path
import matplotlib.pyplot as plt
rng=np.random.default_rng(42)
table=pd.DataFrame({"gene":[f"feature_{i:03d}" for i in range(100)],"log2fc":rng.normal(0,1,100),"p_value":rng.uniform(.001,1,100)})
r=rank_genes(table,method="effect")
out=Path("examples/output"); out.mkdir(parents=True,exist_ok=True)
table.to_csv(out/"synthetic_de.csv",index=False); r.to_csv(out/"ranked_features.csv",index=False)
sets=pd.DataFrame({"pathway":np.repeat(["Example set A","Example set B"],20),"gene":table.gene.iloc[:40].to_numpy()})
sets.to_csv(out/"gene_sets.csv",index=False)
fig,ax=plt.subplots(figsize=(8,4.2),layout="constrained"); ax.plot(np.arange(1,len(r)+1),r.score,color="#216b8e",lw=2); ax.axhline(0,color="#555",lw=.8);ax.set(title="Complete synthetic feature ranking",xlabel="Rank",ylabel="Signed log2 fold change")
save(fig,out)
