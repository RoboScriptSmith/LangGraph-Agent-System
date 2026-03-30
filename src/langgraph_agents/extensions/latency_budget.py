def within_latency_slo(ms: float, slo: float = 2000.0) -> bool:
    return float(ms) <= float(slo)
