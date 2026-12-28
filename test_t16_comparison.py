import routing
import pandas as pd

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

# Read the T13 comparison CSV
df = pd.read_csv("results/t13_comparison.csv")

# Check the number of comparison rows
row_count = len(df)

print(f"\nT13 comparison rows: {row_count}")

if row_count != 40:
    raise SystemExit(
        "CSV CHECK FAILED: Expected 40 comparison rows."
    )

print("CSV CHECK PASS: 40 comparison rows loaded.")

# Store the comparison results
results = []

# Loop through all 40 comparison rows
for index, row in df.iterrows():

    city_pair = row["City pair"]

    origin, destination = [
        city.strip() for city in city_pair.split(" -> ")
    ]

    lam = int(row["Lambda"])

    # Run the lambda-aware lexicographic search
    total_key, route_cities, links, total_time = (
        routing.dijkstra_lexicographic_lambda(
            G, origin, destination, lam
        )
    )

    # Convert the route links to the T13 format
    route = " -> ".join(links)

    # Evaluate the selected route
    metrics = routing.evaluate_route(G, links)

    price = metrics["price_gbp"]
    time = metrics["time_hours"]
    changes = metrics["changes"]

    # Compare the route with T07 and T12
    equals_t07 = route == row["T07 links (lambda-based)"]
    equals_t12 = route == row["T12 links (lexicographic)"]

    # Store the results
    results.append({
        "City pair": city_pair,
        "Lambda": lam,
        "Route": route,
        "Price (£)": price,
        "Time (hours)": time,
        "Changes": changes,
        "Equals T07": equals_t07,
        "Equals T12": equals_t12
    })

    # Print the row result
    print(
        f"Row {index + 1}: {city_pair}, λ = {lam}, "
        f"Route: {route}, Price: £{price:.2f}, "
        f"Time: {time:.3f} h, Changes: {changes}, "
        f"Equals T07: {equals_t07}, "
        f"Equals T12: {equals_t12}"
    )
    # Convert results to a DataFrame
results_df = pd.DataFrame(results)

# Round price and time using pandas
results_df["Price (£)"] = results_df["Price (£)"].round(2)
results_df["Time (hours)"] = results_df["Time (hours)"].round(3)

# Save the T16 comparison results
results_df.to_csv("results/t16_comparison.csv", index=False)

# Dictionary of the 11 predicted DIFFERS rows
predictions = {
    ("Lyon -> Zurich", 20): ("L06 -> L14", 96.74, 6.000, 1),
    ("Lyon -> Zurich", 30): ("L06 -> L14", 96.74, 6.000, 1),
    ("Berlin -> Cologne", 30): ("L21", 9.99, 6.400, 0),
    ("Amsterdam -> Paris", 0): ("L05", 35.50, 3.483, 0),
    ("Lyon -> Cologne", 0): ("L06 -> L18 -> L09", 60.19, 7.816, 2),
    ("Lyon -> Cologne", 20): ("L06 -> L04 -> L09", 90.20, 5.216, 2),
    ("Lyon -> Cologne", 30): ("L06 -> L04 -> L09", 90.20, 5.216, 2),
    ("London -> Paris", 5): ("L01", 58.00, 2.333, 0),
    ("London -> Paris", 10): ("L01", 58.00, 2.333, 0),
    ("London -> Paris", 20): ("L01", 58.00, 2.333, 0),
    ("London -> Paris", 30): ("L01", 58.00, 2.333, 0),
}

passed = 0
failed = 0

# P1: lambda = 0 matches T12
zero_rows = results_df[results_df["Lambda"] == 0]
p1_count = int(zero_rows["Equals T12"].sum())
p1_pass = len(zero_rows) == 8 and p1_count == 8

print(
    f"P1: lambda=0 matches T12: "
    f"{p1_count}/{len(zero_rows)} "
    f"{'PASS' if p1_pass else 'FAIL'}"
)

passed += int(p1_pass)
failed += int(not p1_pass)

# P2: SAME rows match T07
same_rows = df[
    df["T07 links (lambda-based)"]
    == df["T12 links (lexicographic)"]
]

same_count = 0

for _, row in same_rows.iterrows():
    key = (row["City pair"], int(row["Lambda"]))
    actual = results_df[
        (results_df["City pair"] == key[0])
        & (results_df["Lambda"] == key[1])
    ]

    if not actual.empty and bool(actual.iloc[0]["Equals T07"]):
        same_count += 1

p2_pass = len(same_rows) == 29 and same_count == 29

print(
    f"P2: SAME rows match T07: "
    f"{same_count}/{len(same_rows)} "
    f"{'PASS' if p2_pass else 'FAIL'}"
)

passed += int(p2_pass)
failed += int(not p2_pass)

# P3: check all 11 predicted DIFFERS rows
p3_count = 0

for key, expected in predictions.items():
    route_expected, price_expected, time_expected, changes_expected = expected

    actual = results_df[
        (results_df["City pair"] == key[0])
        & (results_df["Lambda"] == key[1])
    ]

    match = False

    if len(actual) == 1:
        actual_row = actual.iloc[0]

        match = (
            actual_row["Route"] == route_expected
            and abs(actual_row["Price (£)"] - price_expected) <= 0.005 + 1e-9
            and abs(actual_row["Time (hours)"] - time_expected) <= 0.0005 + 1e-9
            and actual_row["Changes"] == changes_expected
        )

    if match:
        p3_count += 1

    print(
        f"P3: {key[0]}, lambda={key[1]}: "
        f"{'PASS' if match else 'FAIL'}"
    )

p3_pass = p3_count == 11
print(f"P3 total: {p3_count}/11 {'PASS' if p3_pass else 'FAIL'}")

passed += int(p3_pass)
failed += int(not p3_pass)

# P4: count matches with T07 and T12
t07_count = int(results_df["Equals T07"].sum())
t12_count = int(results_df["Equals T12"].sum())

p4_t07_pass = t07_count == 37
p4_t12_pass = t12_count == 32

print(
    f"P4: matches T07: {t07_count}/40 "
    f"{'PASS' if p4_t07_pass else 'FAIL'}"
)
print(
    f"P4: matches T12: {t12_count}/40 "
    f"{'PASS' if p4_t12_pass else 'FAIL'}"
)

passed += int(p4_t07_pass) + int(p4_t12_pass)
failed += int(not p4_t07_pass) + int(not p4_t12_pass)

# Final result
print(f"\nT16 RESULT: {passed} / 5 checks PASS, {failed} FAIL")

if failed > 0:
    raise SystemExit("T16 FAILED")