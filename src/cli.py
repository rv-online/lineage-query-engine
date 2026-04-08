
from __future__ import annotations

import json

from .engine import LineageGraph
from .models import Edge


def main() -> None:
    graph = LineageGraph(
        [
            Edge("raw_orders", "stg_orders"),
            Edge("stg_orders", "fact_orders"),
            Edge("fact_orders", "daily_revenue"),
            Edge("dim_customers", "customer_health"),
            Edge("fact_orders", "customer_health"),
        ]
    )
    print(json.dumps(graph.blast_radius("stg_orders"), indent=2))


if __name__ == "__main__":
    main()
