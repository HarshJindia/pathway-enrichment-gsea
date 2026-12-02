  rd <- de[is.finite(de$avg_log2FC) & !is.na(de$gene) & nzchar(de$gene),c("gene","avg_log2FC")]
  rd <- rd[order(-rd$avg_log2FC,rd$gene,method="radix"),,drop=FALSE]
  if(anyDuplicated(rd$gene)||nrow(rd)<MIN_PATHWAY_SIZE) fail("Invalid/insufficient ranked RNA genes.")
  ranks <- setNames(rd$avg_log2FC,rd$gene)
  write_csv(rd,file.path(out,"GSEA_ranked_genes_log2FC.csv"))
  counts <- table(ranks)
  ties <- sum(counts[counts>1L])/length(ranks)
  rq <- data.frame(Ranked_genes=length(ranks),Positive_stats=sum(ranks>0),Negative_stats=sum(ranks<0),
    Zero_stats=sum(ranks==0),Fraction_in_ties=ties,
    Ranking="RNA avg_log2FC; descending; alphabetical gene order within exact ties; no jitter")
  write_csv(rq,file.path(out,"Rank_QC.csv"))
