"""Mochila 0/1 (Knapsack) aplicada ao carregamento do veículo de entrega."""

import math
from typing import Any, Dict, List, Optional

VEHICLE_CAPACITY_KG = {
    "walk": 3.0,
    "bike": 8.0,
    "moto": 20.0,
    "car": 150.0,
}

# Pesos inteiros em unidades de 100 g
UNITS_PER_KG = 10

# A tabela cresce com W (pseudo-polinomial)
MAX_CAPACITY_KG = 1000.0


def kg_to_units(weight_kg: float) -> int:
    return int(round(weight_kg * UNITS_PER_KG))


def to_number(raw: Any, field: str) -> float:
    if raw is None:
        return 0.0
    try:
        number = float(raw)
    except (TypeError, ValueError):
        raise ValueError(f"O {field} deve ser um número.") from None
    if not math.isfinite(number):
        raise ValueError(f"O {field} deve ser um número finito.")
    return number


def prepare_items(orders: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    items = []
    for position, order in enumerate(orders, start=1):
        if order.get("id") is None:
            raise ValueError(f"O pedido na posição {position} não possui ID.")
        weight_kg = to_number(order.get("weightKg"), f"peso do pedido #{order['id']}")
        value = to_number(order.get("totalPrice"), f"valor do pedido #{order['id']}")
        items.append({
            "id": order["id"],
            "weight": kg_to_units(weight_kg),
            "value": value,
        })
    return items


def build_knapsack_table(items: List[Dict[str, Any]], capacity: int) -> List[List[float]]:
    """OPT(i, w) = max(OPT(i-1, w), v_i + OPT(i-1, w - w_i)). O(n * W)."""
    n = len(items)
    opt = [[0.0] * (capacity + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        weight = items[i - 1]["weight"]
        value = items[i - 1]["value"]
        for w in range(capacity + 1):
            if weight > w:
                opt[i][w] = opt[i - 1][w]
            else:
                opt[i][w] = max(opt[i - 1][w], value + opt[i - 1][w - weight])

    return opt


def find_selected_items(
    items: List[Dict[str, Any]],
    opt: List[List[float]],
    capacity: int
) -> List[Dict[str, Any]]:
    """Traceback: o pedido i entrou se OPT(i, w) != OPT(i-1, w). O(n)."""
    selected = []
    w = capacity
    for i in range(len(items), 0, -1):
        if opt[i][w] != opt[i - 1][w]:
            selected.append(items[i - 1])
            w -= items[i - 1]["weight"]
    selected.reverse()
    return selected


def print_knapsack_log(
    items: List[Dict[str, Any]],
    opt: List[List[float]],
    capacity: int,
    selected: List[Dict[str, Any]],
    transport: Optional[str],
    max_columns: int = 8
) -> None:
    print("\n------ MOCHILA 0/1 - CARREGAMENTO DO VEICULO (PROGRAMACAO DINAMICA) ------")
    print(f"Transporte: {transport} | Capacidade: {capacity / UNITS_PER_KG:.1f} kg ({capacity} unidades de 100 g)")
    print(f"Pedidos analisados: {len(items)} | Tabela OPT: {len(items) + 1} x {capacity + 1}")
    for item in items:
        print(f"  Pedido #{item['id']}: peso = {item['weight'] / UNITS_PER_KG:.1f} kg | valor = R$ {item['value']:.2f}")

    # Amostra de colunas igualmente espaçadas, de w = 0 até w = W
    intervals = max(1, max_columns - 1)
    columns = sorted({round(k * capacity / intervals) for k in range(intervals + 1)})
    print("--------------------------------------------------------------------------")
    print("Tabela OPT(i, w) [amostra de colunas, w em kg]:")
    print("i \\ w     " + "".join(f"{w / UNITS_PER_KG:>10.1f}" for w in columns))
    for i in range(len(items) + 1):
        label = "vazio" if i == 0 else f"#{items[i - 1]['id']}"
        print(f"{i:<2} {label:<7}" + "".join(f"{opt[i][w]:>10.2f}" for w in columns))

    print("--------------------------------------------------------------------------")
    print("Traceback (de OPT(n, W) ate OPT(0, w)):")
    selected_ids = {item["id"] for item in selected}
    w = capacity
    for i in range(len(items), 0, -1):
        item = items[i - 1]
        if item["id"] in selected_ids:
            print(f"  [ESCOLHIDO] Pedido #{item['id']}: OPT({i}, {w}) = {opt[i][w]:.2f} != OPT({i - 1}, {w}) -> w = {w - item['weight']}")
            w -= item["weight"]
        else:
            print(f"  [DESCARTADO] Pedido #{item['id']}: OPT({i}, {w}) = OPT({i - 1}, {w}) = {opt[i][w]:.2f}")

    used = sum(item["weight"] for item in selected)
    loaded_labels = ", ".join(f"#{item['id']}" for item in selected) or "nenhum"
    print("--------------------------------------------------------------------------")
    print(f"Pedidos carregados: {loaded_labels}")
    print(f"Peso utilizado: {used / UNITS_PER_KG:.1f} kg de {capacity / UNITS_PER_KG:.1f} kg")
    print(f"Valor total: R$ {opt[len(items)][capacity]:.2f}")
    print("--------------------------------------------------------------------------\n")


def run_knapsack(
    orders: List[Dict[str, Any]],
    transport: Optional[str] = None,
    capacity_kg: Optional[float] = None,
    verbose: bool = True
) -> Dict[str, Any]:
    if capacity_kg is None:
        if transport not in VEHICLE_CAPACITY_KG:
            raise ValueError("Tipo de transporte inválido. Use 'walk', 'bike', 'moto' ou 'car'.")
        capacity_kg = VEHICLE_CAPACITY_KG[transport]

    if capacity_kg <= 0:
        raise ValueError("A capacidade do veículo deve ser maior que zero.")
    if capacity_kg > MAX_CAPACITY_KG:
        raise ValueError(f"A capacidade máxima aceita é de {MAX_CAPACITY_KG:.0f} kg.")

    items = prepare_items(orders)
    order_ids = [item["id"] for item in items]
    if len(set(order_ids)) != len(order_ids):
        raise ValueError("O lote contém IDs de pedidos duplicados.")

    for item in items:
        if item["weight"] < 0 or item["value"] < 0:
            raise ValueError(f"O pedido #{item['id']} possui peso ou valor negativo.")

    capacity = kg_to_units(capacity_kg)
    if capacity == 0:
        raise ValueError("A capacidade mínima do veículo é de 0,1 kg.")
    opt = build_knapsack_table(items, capacity)
    selected = find_selected_items(items, opt, capacity)
    if verbose:
        print_knapsack_log(items, opt, capacity, selected, transport)

    selected_ids = [item["id"] for item in selected]
    used_units = sum(item["weight"] for item in selected)
    oversized_ids = [item["id"] for item in items if item["weight"] > capacity]
    left_out_ids = [
        item["id"] for item in items
        if item["id"] not in selected_ids and item["id"] not in oversized_ids
    ]

    return {
        "transport": transport,
        "capacityKg": capacity_kg,
        "selectedOrderIds": selected_ids,
        "leftOutOrderIds": left_out_ids,
        "oversizedOrderIds": oversized_ids,
        "totalValue": round(opt[len(items)][capacity], 2),
        "totalWeightKg": round(used_units / UNITS_PER_KG, 1),
        "usedCapacityPercent": round(100 * used_units / capacity, 1),
        "tableSize": {"rows": len(items) + 1, "columns": capacity + 1},
    }
