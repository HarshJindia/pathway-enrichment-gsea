"""Deterministic gene ranking for gene-set enrichment."""

import numpy as np


def rank_genes(de, *, gene="gene", effect="log2fc", p="p_value", method="effect"):
    """Create a deterministic complete ranked list for preranked enrichment.

    effect: signed log fold change; signed_logp: effect sign times magnitude
    times negative log10 p-value. No significance filter is applied.
    """
    t = de[[gene, effect, p]].dropna().copy()
    t = t.loc[np.isfinite(t[effect]) & np.isfinite(t[p])]
    if t[gene].duplicated().any() or t[gene].astype(str).str.strip().eq("").any():
        raise ValueError("Gene identifiers must be unique and nonempty")
    if not t[p].between(0, 1).all():
        raise ValueError("P-values must be in [0, 1]")
    if method == "effect":
        t["score"] = t[effect]
    elif method == "signed_logp":
        t["score"] = t[effect] * -np.log10(t[p].clip(lower=np.finfo(float).tiny))
    else:
        raise ValueError("Unknown ranking method")
    return t.sort_values(["score", gene], ascending=[False, True], kind="stable")[[gene, "score"]]
