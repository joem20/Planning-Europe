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

def set_generalised_costs(G, lam):
    """Update every edge with its generalised cost and return G."""

    # Check that lambda is valid
    if lam < 0:
        raise ValueError("lambda must be non-negative")

    for _, _, _, data in G.edges(keys=True, data=True):

        price = data["price_gbp"]
        time = data["time_hours"]

        data["generalised_cost"] = price + lam * time

    return G

def dijkstra_with_transfers(G, start, destination, lam):
    """
    Find the lowest generalised-cost route, including transfer penalties.

    Returns:
        total_cost, route_cities, route_links

    Raises:
        ValueError for negative lambda or unreachable destination.
    """

    # Check that lambda is non-negative
    if lam < 0:
        raise ValueError("lambda must be non-negative")

    # Starting state: source city with no incoming link
    start_state = (start, None)

    # Lowest known cost to reach each state
    distances = {start_state: 0}

    # Store the previous state and link used
    previous = {}

    # Priority queue: (cost, counter, state)
    counter = make_counter()
    priority_queue = [(0, next(counter), start_state)]

    # Process states in order of lowest cost
    while priority_queue:

        # Get the cheapest state
        current_cost, _, current_state = heapq.heappop(priority_queue)

        # Skip outdated queue entries
        if current_cost > distances[current_state]:
            continue

        # Get the current city and incoming link
        current_city, incoming_link_id = current_state

        # Examine each outgoing link
        for neighbour in G.neighbors(current_city):

            for link_id, data in G[current_city][neighbour].items():

                # Calculate the link's generalised cost
                link_cost = data["generalised_cost"]

                # Apply transfer penalty when changing services
                transfer_penalty = 0

                if incoming_link_id is not None and incoming_link_id != link_id:
                    transfer_penalty = lam * INTERCHANGE_HOURS

                # Calculate total cost of this move
                new_cost = current_cost + link_cost + transfer_penalty

                # Define the next state
                next_state = (neighbour, link_id)

                # Update if this state is new or a cheaper route is found
                if next_state not in distances or new_cost < distances[next_state]:

                    distances[next_state] = new_cost
                    previous[next_state] = (current_state, link_id)

                    heapq.heappush(
                        priority_queue,
                        (new_cost, next(counter), next_state)
                    )

    # Find all states that reach the destination
    destination_states = [
        state for state in distances
        if state[0] == destination
    ]

    # Check that the destination is reachable
    if not destination_states:
        raise ValueError("Destination is unreachable")

    # Select the destination state with the lowest cost
    best_state = min(
        destination_states,
        key=lambda state: distances[state]
    )

    total_cost = distances[best_state]

    # Reconstruct the route
    current_state = best_state
    route_cities = [destination]
    route_links = []

    while current_state != start_state:

        previous_state, link_id = previous[current_state]

        route_links.append(link_id)
        current_state = previous_state
        route_cities.append(current_state[0])

    route_cities.reverse()
    route_links.reverse()

    return total_cost, route_cities, route_links

def evaluate_route(G, links):
    """
    Evaluate a route using its link IDs.

    Returns a dictionary containing price_pence, price_gbp,
    time_hours and changes.
    """

    total_price_pence = 0
    total_time = 0

    # Calculate price and journey time for every route link
    for link_id in links:

        matching_edges = [
            data
            for u, v, key, data in G.edges(keys=True, data=True)
            if key == link_id
        ]

        # Each link ID must identify exactly one graph edge
        if len(matching_edges) != 1:
            raise ValueError(
                f"Expected one matching edge for {link_id}, "
                f"found {len(matching_edges)}"
            )

        data = matching_edges[0]

        # Accumulate price in whole pence
        total_price_pence += round(data["price_gbp"] * 100)

        # Accumulate scheduled journey time
        total_time += data["time_hours"]

    # Count changes between consecutive services
    total_changes = sum(
        links[i] != links[i - 1]
        for i in range(1, len(links))
    )

    return {
        "price_pence": total_price_pence,
        "price_gbp": total_price_pence / 100,
        "time_hours": total_time,
        "changes": total_changes
    }


def generalised_cost(metrics, lam):
    """
    Calculate generalised cost from route metrics.

    Returns the generalised cost in GBP.
    """

    return (
        metrics["price_gbp"]
        + lam * (
            metrics["time_hours"]
            + INTERCHANGE_HOURS * metrics["changes"]
        )
    )

def dijkstra_lexicographic(G, start, destination):
    """
    Find a route prioritising the fewest service changes,
    then the lowest ticket price.

    Returns:
        total_key: (total_changes, total_price_pence)
        route_cities: ordered list of cities
        route_links: ordered list of link IDs
        total_time: total scheduled journey time in hours

    Raises:
        ValueError if the destination is unreachable.
    """

    # Starting state: source city with no incoming link
    start_state = (start, None)

    # Lowest known lexicographic key to reach each state
    distances = {start_state: (0, 0)}

    # Store the previous state and link used
    previous = {}

    # Priority queue: (key, counter, state)
    counter = make_counter()
    priority_queue = [((0, 0), next(counter), start_state)]

    # Process states in lexicographic order
    while priority_queue:

        # Get the state with the lowest key
        current_cost, _, current_state = heapq.heappop(priority_queue)

        # Skip outdated queue entries
        if current_cost > distances[current_state]:
            continue

        # Get the current city and incoming link
        current_city, incoming_link_id = current_state

        # Examine each outgoing link
        for neighbour in G.neighbors(current_city):

            for link_id, data in G[current_city][neighbour].items():

                # Convert ticket price from GBP to whole pence
                price_pence = round(data["price_gbp"] * 100)

                # Count a service change if the link ID changes
                changes = 0

                if incoming_link_id is not None and incoming_link_id != link_id:
                    changes = 1

                # Calculate the new lexicographic key
                new_cost = (
                    current_cost[0] + changes,
                    current_cost[1] + price_pence
                )

                # Define the next state
                next_state = (neighbour, link_id)

                # Update if this state is new or a better key is found
                if next_state not in distances or new_cost < distances[next_state]:

                    distances[next_state] = new_cost
                    previous[next_state] = (current_state, link_id)

                    heapq.heappush(
                        priority_queue,
                        (new_cost, next(counter), next_state)
                    )

    # Find all states that reach the destination
    destination_states = [
        state for state in distances
        if state[0] == destination
    ]

    # Check that the destination is reachable
    if not destination_states:
        raise ValueError("Destination is unreachable")

    # Select the destination state with the lowest lexicographic key
    best_state = min(
        destination_states,
        key=lambda state: distances[state]
    )

    total_key = distances[best_state]

    # Reconstruct the route
    current_state = best_state
    route_cities = [destination]
    route_links = []

    while current_state != start_state:

        previous_state, link_id = previous[current_state]

        route_links.append(link_id)
        current_state = previous_state
        route_cities.append(current_state[0])

    route_cities.reverse()
    route_links.reverse()

    # Recalculate total scheduled journey time from selected links
    total_time = 0

    for link_id in route_links:
        for u, v, key, data in G.edges(keys=True, data=True):
            if key == link_id:
                total_time += data["time_hours"]
                break

    return total_key, route_cities, route_links, total_time

def dijkstra_lexicographic_lambda(G, start, destination, lam):
    """
    Find a route prioritising the fewest service changes,
    then the lowest price-plus-time cost.

    Returns:
        total_key: (total_changes, scaled_generalised_cost)
        route_cities: ordered list of cities
        route_links: ordered list of link IDs
        total_time: total scheduled journey time in hours

    Raises:
        ValueError if lambda is negative or the destination is unreachable.
    """

    # Check that lambda is valid
    if lam < 0:
        raise ValueError("lambda must be non-negative")

    # Convert lambda to an integer rate once
    rate = round(lam * 100)

    # Starting state: source city with no incoming link
    start_state = (start, None)

    # Lowest known lexicographic key to reach each state
    distances = {start_state: (0, 0)}

    # Store the previous state and link used
    previous = {}

    # Priority queue: (key, counter, state)
    counter = make_counter()
    priority_queue = [((0, 0), next(counter), start_state)]

    # Process states in lexicographic order
    while priority_queue:

        current_cost, _, current_state = heapq.heappop(priority_queue)

        # Skip outdated queue entries
        if current_cost > distances[current_state]:
            continue

        current_city, incoming_link_id = current_state

        # Examine each outgoing link
        for neighbour in G.neighbors(current_city):

            for link_id, data in G[current_city][neighbour].items():

                # Convert ticket price to whole pence
                price_pence = round(data["price_gbp"] * 100)

                # Count a service change if the link ID changes
                changes = 0

                if incoming_link_id is not None and incoming_link_id != link_id:
                    changes = 1

                # Calculate integer-scaled by 60 so that price in pence and rate × minutes are both whole numbers
                edge_cost = (
                    60 * price_pence
                    + rate * data["duration_min"]
                )

                # Calculate the new lexicographic key
                new_cost = (
                    current_cost[0] + changes,
                    current_cost[1] + edge_cost
                )

                next_state = (neighbour, link_id)

                # Update if this state is new or a better key is found
                if next_state not in distances or new_cost < distances[next_state]:

                    distances[next_state] = new_cost
                    previous[next_state] = (current_state, link_id)

                    heapq.heappush(
                        priority_queue,
                        (new_cost, next(counter), next_state)
                    )

    # Find all states that reach the destination
    destination_states = [
        state for state in distances
        if state[0] == destination
    ]

    if not destination_states:
        raise ValueError("Destination is unreachable")

    # Select the destination state with the lowest lexicographic key
    best_state = min(
        destination_states,
        key=lambda state: distances[state]
    )

    total_key = distances[best_state]

    # Reconstruct the route
    current_state = best_state
    route_cities = [destination]
    route_links = []

    while current_state != start_state:

        previous_state, link_id = previous[current_state]

        route_links.append(link_id)
        current_state = previous_state
        route_cities.append(current_state[0])

    route_cities.reverse()
    route_links.reverse()

    # Recalculate total scheduled journey time
    total_duration_min = 0

    for link_id in route_links:
        for u, v, key, data in G.edges(keys=True, data=True):
            if key == link_id:
                total_duration_min += data["duration_min"]
                break

    total_time = total_duration_min / 60

    return total_key, route_cities, route_links, total_time
