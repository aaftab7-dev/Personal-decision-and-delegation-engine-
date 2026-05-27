"""
PDDE Decision Engine
====================
Computes a Delegation Score for each team member against a given task.

Score Formula:
--------------
Delegation Score = (Skill × W_skill) + (Reliability × W_rel) + (Availability × W_avail) + (Urgency Fit × W_urg)

Where:
  Availability    = 10 - current_workload        (inverse of workload)
  Urgency Fit     = if urgency >= 7, weight reliability more heavily
  W_skill         = 0.35
  W_rel           = 0.30
  W_avail         = 0.25
  W_urg           = 0.10 (bonus for urgency alignment)

Risk Modifier:
  If risk_level >= 7 (high-risk task), skill weight increases by 0.10 and avail decreases by 0.10
  If importance >= 8 (critical task), reliability weight increases by 0.10 and skill by 0.05

Final score is normalized to 0–100.
"""

from typing import List, Dict, Tuple


WEIGHTS_BASE = {
    "skill": 0.35,
    "reliability": 0.30,
    "availability": 0.25,
    "urgency_bonus": 0.10,
}


def compute_weights(task: Dict) -> Dict[str, float]:
    """Dynamically adjust weights based on task parameters."""
    w = dict(WEIGHTS_BASE)

    risk = task.get("risk_level", 5)
    importance = task.get("importance", 5)
    urgency = task.get("urgency", 5)

    # High-risk: skill matters more
    if risk >= 7:
        w["skill"] += 0.10
        w["availability"] -= 0.10

    # Critical importance: reliability matters more
    if importance >= 8:
        w["reliability"] += 0.10
        w["skill"] += 0.05
        w["availability"] -= 0.15

    # High urgency: availability matters more (need someone free NOW)
    if urgency >= 8:
        w["availability"] += 0.05
        w["urgency_bonus"] += 0.05
        w["skill"] -= 0.10

    # Normalize so weights always sum to 1.0
    total = sum(w.values())
    w = {k: v / total for k, v in w.items()}

    return w


def compute_urgency_bonus(member: Dict, task: Dict) -> float:
    """
    Bonus score component: how well the member's profile fits the task urgency.
    High urgency requires high availability + reliability combo.
    """
    urgency = task.get("urgency", 5)
    availability = 10 - member.get("current_workload", 5)
    reliability = member.get("reliability", 5)

    if urgency >= 7:
        return (availability + reliability) / 2
    return reliability  # For non-urgent tasks, reliability is the bonus


def score_member(member: Dict, task: Dict) -> Tuple[float, str]:
    """
    Compute the delegation score for a single member against a task.
    Returns (score: float 0–100, rationale: str)
    """
    weights = compute_weights(task)

    skill = member.get("skill_level", 5)
    reliability = member.get("reliability", 5)
    availability = 10 - member.get("current_workload", 5)  # invert workload
    urgency_bonus = compute_urgency_bonus(member, task)

    raw_score = (
        skill * weights["skill"]
        + reliability * weights["reliability"]
        + availability * weights["availability"]
        + urgency_bonus * weights["urgency_bonus"]
    )

    # Normalize to 0–100 (max possible raw score is 10)
    score = (raw_score / 10) * 100

    # Build rationale
    risk_note = " High-risk task — skill heavily weighted." if task.get("risk_level", 0) >= 7 else ""
    imp_note = " Critical importance — reliability heavily weighted." if task.get("importance", 0) >= 8 else ""
    urg_note = " Urgent task — availability factored in." if task.get("urgency", 0) >= 8 else ""

    rationale = (
        f"Skill({skill}/10)×{weights['skill']:.2f} + "
        f"Reliability({reliability}/10)×{weights['reliability']:.2f} + "
        f"Availability({availability}/10)×{weights['availability']:.2f} + "
        f"UrgencyFit({urgency_bonus:.1f}/10)×{weights['urgency_bonus']:.2f}"
        f"{risk_note}{imp_note}{urg_note}"
    )

    return round(score, 2), rationale


def rank_members(members: List[Dict], task: Dict) -> List[Dict]:
    """
    Rank all members by their delegation score for the given task.
    Returns a sorted list (highest score first) with scores and rationales included.
    """
    if not members:
        return []

    results = []
    for member in members:
        score, rationale = score_member(member, task)
        results.append({
            **member,
            "delegation_score": score,
            "rationale": rationale,
            "recommendation_label": _label(score),
        })

    results.sort(key=lambda x: x["delegation_score"], reverse=True)
    return results


def _label(score: float) -> str:
    if score >= 80:
        return "Excellent Match"
    elif score >= 65:
        return "Good Match"
    elif score >= 50:
        return "Fair Match"
    else:
        return "Poor Match"


def get_top_recommendation(members: List[Dict], task: Dict) -> Dict:
    """Return the single best member for the task with full breakdown."""
    ranked = rank_members(members, task)
    if not ranked:
        return {}
    return ranked[0]
