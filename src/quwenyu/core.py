"""趋稳域核心算子：稳态判定与趋稳动作。铭文：万流归海，趋稳成域。"""
from __future__ import annotations
from typing import Any, Dict, Tuple


def assess(metrics: Dict[str, float], band: Dict[str, Tuple[float, float]]) -> Dict[str, Any]:
    """逐指标判定：带内为稳，越带为漂。漂移量与建议动作一并输出。"""
    drift, actions = {}, {}
    for k, (lo, hi) in band.items():
        v = metrics.get(k)
        if v is None:
            drift[k] = "missing"; actions[k] = "observe"
        elif v < lo:
            drift[k] = round(v - lo, 9); actions[k] = "raise"
        elif v > hi:
            drift[k] = round(v - hi, 9); actions[k] = "lower"
    return {"stable": not drift, "drift": drift, "actions": actions}

DISPATCH = {"assess": assess}
TOOLS_META = {"assess": {"desc": "趋稳域稳态判定（band 用 [下限, 上限] 数组）", "schema": {"type": "object", "properties": {"metrics": {"type": "object"}, "band": {"type": "object"}}, "required": ["metrics", "band"]}}}
