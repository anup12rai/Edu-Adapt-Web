
"""Adaptive subject-wise study time allocation."""

import datetime as dt
from collections import OrderedDict


def difficulty_score(value):
    """Convert difficulty to a score between 1 and 5."""

    if isinstance(value, (int, float)):
        return max(1.0, min(5.0, float(value)))

    levels = {
        "easy": 1,
        "medium": 3,
        "hard": 5
    }

    return float(levels.get(str(value).strip().lower(), 3))


def priority_score(value):
    """Convert priority to a score between 1 and 5."""

    if isinstance(value, (int, float)):
        return max(1.0, min(5.0, float(value)))

    levels = {
        "low": 1,
        "medium": 3,
        "high": 5
    }

    return float(levels.get(str(value).strip().lower(), 3))


def topic_weight(topic):
    """Calculate scheduling weight for a topic."""

    priority = priority_score(
        topic.get("_planner_priority", topic.get("priority", 3))
    )

    difficulty = difficulty_score(
        topic.get("_planner_difficulty", topic.get("difficulty", "medium"))
    )

    return priority * 0.4 + difficulty * 0.6


def allocate(ranked, daily, start, days):
    """
    Distribute daily study time across all subjects.

    1. Group topics by subject.
    2. Calculate each subject's average topic weight.
    3. Allocate minutes proportionally.
    4. Distribute each subject's minutes among its topics.
    5. Never exceed the daily limit.
    """

    result = []

    daily = int(daily)
    days = int(days)

    if daily <= 0 or days <= 0:
        return result

    groups = OrderedDict()

    # Group ranked topics by subject.
    for topic, left in ranked:

        left = max(0, int(left))

        if left <= 0:
            continue

        subject_id = topic.get("subject_id")

        if subject_id is None:
            subject_id = topic["id"]

        if subject_id not in groups:
            groups[subject_id] = {
                "topics": [],
                "remaining": 0,
                "weighted_total": 0
            }

        weight = topic_weight(topic)

        groups[subject_id]["topics"].append({
            "topic": topic,
            "remaining": left
        })

        groups[subject_id]["remaining"] += left
        groups[subject_id]["weighted_total"] += weight * left

    # Calculate average subject weights based on unfinished work.
    for group in groups.values():

        group["weight"] = (
            group["weighted_total"] / group["remaining"]
            if group["remaining"] > 0
            else 1
        )

        group["index"] = 0

    def distribute_quotas(active, budget):
        """Calculate proportional allocations with capacity limits."""

        quotas = {id(group): 0 for group in active}
        remaining_budget = budget

        while remaining_budget > 0:

            available = [
                group for group in active
                if group["remaining"] > quotas[id(group)]
            ]

            if not available:
                break

            total_weight = sum(
                group["weight"]
                for group in available
            )

            if total_weight <= 0:
                break

            shares = []

            for group in available:

                ideal = (
                    remaining_budget
                    * group["weight"]
                    / total_weight
                )

                capacity = (
                    group["remaining"] - quotas[id(group)]
                )

                amount = min(int(ideal), capacity)

                shares.append({
                    "group": group,
                    "amount": amount,
                    "fraction": ideal - int(ideal)
                })

            allocated = 0

            for item in shares:
                quotas[id(item["group"])] += item["amount"]
                allocated += item["amount"]

            remaining_budget -= allocated

            if remaining_budget <= 0:
                break

            # Give leftover minutes to the largest fractional shares.
            shares.sort(
                key=lambda item: (
                    -item["fraction"],
                    -item["group"]["weight"]
                )
            )

            extra_allocated = 0

            for item in shares:

                if remaining_budget <= 0:
                    break

                group = item["group"]

                if quotas[id(group)] >= group["remaining"]:
                    continue

                quotas[id(group)] += 1
                remaining_budget -= 1
                extra_allocated += 1

            if allocated == 0 and extra_allocated == 0:
                break

        return quotas

    def add_topic_blocks(group, budget, current_day):
        """Create study blocks for one subject."""

        used = 0

        while (
            budget > 0
            and group["index"] < len(group["topics"])
        ):

            item = group["topics"][group["index"]]
            topic = item["topic"]

            amount = min(
                item["remaining"],
                budget,
                60
            )

            if amount <= 0:
                group["index"] += 1
                continue

            result.append({
                "topic_id": topic["id"],
                "subject": topic.get(
                    "subject",
                    topic.get("subject_name", "Subject")
                ),
                "topic": topic["name"],
                "date": current_day.isoformat(),
                "minutes": amount,
                "done": 0,
                "projected": True
            })

            item["remaining"] -= amount
            group["remaining"] -= amount

            budget -= amount
            used += amount

            if item["remaining"] <= 0:
                group["index"] += 1

        return used

    # Build the plan day by day.
    current_day = start
    end_day = start + dt.timedelta(days=days)

    while current_day < end_day:

        active = [
            group for group in groups.values()
            if group["remaining"] > 0
        ]

        if not active:
            break

        # Allocate the daily budget across subjects.
        quotas = distribute_quotas(active, daily)

        used_today = 0

        # Allocate each subject's share to its topics.
        for group in active:

            budget = quotas[id(group)]

            used_today += add_topic_blocks(
                group,
                budget,
                current_day
            )

        # If a subject has less remaining work than its quota,
        # redistribute unused minutes among the other subjects.
        extra_capacity = daily - used_today

        while extra_capacity > 0:

            active_again = [
                group for group in active
                if group["remaining"] > 0
            ]

            if not active_again:
                break

            extra_quotas = distribute_quotas(
                active_again,
                extra_capacity
            )

            extra_used = 0

            for group in active_again:

                extra_used += add_topic_blocks(
                    group,
                    extra_quotas[id(group)],
                    current_day
                )

            if extra_used == 0:
                break

            extra_capacity -= extra_used

        current_day += dt.timedelta(days=1)

    return result
