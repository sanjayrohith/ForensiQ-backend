def aggregate_results(meta, visual, linguistic):
    weights = {
        "metadata": 0.3,
        "visual": 0.3,
        "linguistic": 0.4
    }

    final_score = (
        meta["risk_score"] * weights["metadata"] +
        visual["risk_score"] * weights["visual"] +
        linguistic["risk_score"] * weights["linguistic"]
    )

    verdict = "Document appears consistent"
    if final_score > 0.6:
        verdict = "Flagged for manual review"

    return {
        "risk_score": round(final_score * 100, 2),
        "verdict": verdict,
        "modules": [meta, visual, linguistic]
    }
