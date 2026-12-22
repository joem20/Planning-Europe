import routing
import pandas as pd
import math

# Load Dataset v1
G = routing.load_graph("routes_dataset_v1.csv")

# Check graph size
city_count = G.number_of_nodes()
link_count = G.number_of_edges()

print(f"Cities: {city_count}")
print(f"Links: {link_count}")

if city_count != 10 or link_count != 27:
    raise SystemExit(
        "SETUP FAILED: Expected 10 cities and 27 links."
    )

print("SETUP PASS: Dataset v1 loaded correctly.")

# Read the T13 comparison CSV (read-only)
df = pd.read_csv("results/t13_comparison.csv")

# Check the number of comparison rows
row_count = len(df)

print(f"\nT13 comparison rows: {row_count}")

if row_count != 40:
    raise SystemExit(
        "CSV CHECK FAILED: Expected 40 comparison rows."
    )

print("CSV CHECK PASS: 40 comparison rows loaded.")

# Display exact column names for the regression checks
#print("\nCSV column names:")
#for column in df.columns:
   # print(column)

passed = 0
failed = 0

for index, row in df.iterrows():
    origin, destination = [
        city.strip() for city in row["City pair"].split("->")
    ]

    lam = int(row["Lambda"])

    # Update edge costs before the lambda-based search
    routing.set_generalised_costs(G, lam)

    # Run lambda-based Dijkstra
    lambda_cost, lambda_cities, lambda_links = (
        routing.dijkstra_with_transfers(
            G, origin, destination, lam
        )
    )

    # Run lexicographic Dijkstra
    lex_key, lex_cities, lex_links, lex_time = (
        routing.dijkstra_lexicographic(
            G, origin, destination
        )
    )


     # Evaluate the lambda-based route
    metrics = routing.evaluate_route(G, lambda_links)
    cost = routing.generalised_cost(metrics, lam)

    # Evaluate the lexicographic route
    lex_metrics = routing.evaluate_route(G, lex_links)
    lex_cost = routing.generalised_cost(lex_metrics, lam)

    checks = [
                ("T07 links", " -> ".join(lambda_links), row["T07 links (lambda-based)"]),
                ("T07 price", metrics["price_gbp"], row["T07 price (£)"]),
                ("T07 time", metrics["time_hours"], row["T07 time (hours)"]),
                ("T07 changes", metrics["changes"], row["T07 changes"]),
                ("T07 cost", cost, row["T07 generalised cost (£)"]),

                ("T12 links", " -> ".join(lex_links), row["T12 links (lexicographic)"]),
                ("T12 price", lex_metrics["price_gbp"], row["T12 price (£)"]),
                ("T12 time", lex_metrics["time_hours"], row["T12 time (hours)"]),
                ("T12 changes", lex_metrics["changes"], row["T12 changes"]),
                ("T12 cost", lex_cost, row["T12 generalised cost (£)"]),
    ]

    failures = []
    for name, mine, csv_value in checks:
        if name.endswith("links"):
            match = mine == csv_value
        elif name.endswith("changes"):
            match = mine == csv_value
        elif name.endswith("time"):
            match = abs(mine - float(csv_value)) <= 0.0005 + 1e-9
        else:
            match = abs(mine - float(csv_value)) <= 0.005 + 1e-9

        if not match:
            failures.append(
                f"{name}: mine={mine}, CSV={csv_value}"
            )

    if failures:
            failed += 1
            print(f"Row {index + 1}: {origin} -> {destination}, λ = {lam}: FAIL")
            for failure in failures:
                print(f"  {failure}")
    else:
            passed += 1
            print(f"Row {index + 1}: {origin} -> {destination}, λ = {lam}: PASS")

print(f"\nT14 RESULT: {passed} / {len(df)} PASS, {failed} FAIL")

if failed > 0:
    raise SystemExit("T14 FAILED")


   