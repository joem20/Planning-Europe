import heapq
import networkx as nx
import pandas as pd
from itertools import count as make_counter


# Shared interchange allowance (hours per service change)
INTERCHANGE_HOURS = 0.5


def load_graph(csv_path):
    """Load a CSV dataset and return a NetworkX MultiGraph."""

    # Load the dataset
    df = pd.read_csv(csv_path)

    # Create the graph
    G = nx.MultiGraph()

    # Add unique cities as nodes
    cities = set(df["from_city"]).union(set(df["to_city"]))
    G.add_nodes_from(cities)

    # Add transport connections as edges
    for _, row in df.iterrows():
        G.add_edge(
            row["from_city"],
            row["to_city"],
            key=row["link_id"],
            mode=row["mode"],
            operator=row["operator"],
            price_gbp=row["price_gbp"],
            time_hours=row["time_hours"],
            duration_min=row["duration_min"]
        )

    return G
