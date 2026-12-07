"""Align a planned delivery sequence with the route actually performed."""

from typing import Any, Dict, List, Optional


def align_sequences(
    planned_order_ids: List[int],
    actual_order_ids: List[int],
    gap_cost: int = 1,
    swap_cost: int = 1,
) -> Dict[str, Any]:
    """Align two sequences in O(m*n) time and return the cost table and traceback."""
    if gap_cost < 1 or swap_cost < 1:
        raise ValueError("Os custos de lacuna e troca devem ser inteiros positivos.")

    planned_count = len(planned_order_ids)
    actual_count = len(actual_order_ids)
    costs = [[0] * (actual_count + 1) for _ in range(planned_count + 1)]

    for planned_index in range(1, planned_count + 1):
        costs[planned_index][0] = planned_index * gap_cost
    for actual_index in range(1, actual_count + 1):
        costs[0][actual_index] = actual_index * gap_cost

    for planned_index in range(1, planned_count + 1):
        for actual_index in range(1, actual_count + 1):
            substitution_cost = (
                0
                if planned_order_ids[planned_index - 1] == actual_order_ids[actual_index - 1]
                else swap_cost
            )
            costs[planned_index][actual_index] = min(
                costs[planned_index - 1][actual_index - 1] + substitution_cost,
                costs[planned_index - 1][actual_index] + gap_cost,
                costs[planned_index][actual_index - 1] + gap_cost,
            )

    alignment: List[Dict[str, Optional[int]]] = []
    planned_index = planned_count
    actual_index = actual_count

    while planned_index or actual_index:
        if (
            planned_index
            and actual_index
            and planned_order_ids[planned_index - 1] == actual_order_ids[actual_index - 1]
            and costs[planned_index][actual_index] == costs[planned_index - 1][actual_index - 1]
        ):
            alignment.append({
                "status": "match",
                "plannedOrderId": planned_order_ids[planned_index - 1],
                "actualOrderId": actual_order_ids[actual_index - 1],
            })
            planned_index -= 1
            actual_index -= 1
        elif (
            planned_index
            and actual_index
            and costs[planned_index][actual_index]
            == costs[planned_index - 1][actual_index - 1] + swap_cost
        ):
            alignment.append({
                "status": "swapped",
                "plannedOrderId": planned_order_ids[planned_index - 1],
                "actualOrderId": actual_order_ids[actual_index - 1],
            })
            planned_index -= 1
            actual_index -= 1
        elif (
            actual_index
            and costs[planned_index][actual_index]
            == costs[planned_index][actual_index - 1] + gap_cost
        ):
            alignment.append({
                "status": "extra",
                "plannedOrderId": None,
                "actualOrderId": actual_order_ids[actual_index - 1],
            })
            actual_index -= 1
        else:
            alignment.append({
                "status": "skipped",
                "plannedOrderId": planned_order_ids[planned_index - 1],
                "actualOrderId": None,
            })
            planned_index -= 1

    alignment.reverse()
    skipped_count = sum(item["status"] == "skipped" for item in alignment)
    extra_count = sum(item["status"] == "extra" for item in alignment)
    swapped_count = sum(item["status"] == "swapped" for item in alignment)
    edit_cost = costs[planned_count][actual_count]
    max_edit_cost = (
        abs(planned_count - actual_count) * gap_cost
        + min(planned_count, actual_count) * min(swap_cost, 2 * gap_cost)
    )
    fidelity_score = (
        round(100 * (1 - edit_cost / max_edit_cost), 1)
        if max_edit_cost
        else 100.0
    )

    return {
        "plannedOrderIds": planned_order_ids,
        "actualOrderIds": actual_order_ids,
        "costMatrix": costs,
        "alignment": alignment,
        "editCost": edit_cost,
        "maxEditCost": max_edit_cost,
        "fidelityScore": fidelity_score,
        "skippedCount": skipped_count,
        "extraCount": extra_count,
        "swappedCount": swapped_count,
        "gapCost": gap_cost,
        "swapCost": swap_cost,
    }
