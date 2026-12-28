import routing

G = routing.load_graph("routes_dataset_v1.csv")

tests = [
    ("Berlin to Cologne, lambda=30", "Berlin", "Cologne", 30),
    ("London to Paris, lambda=10", "London", "Paris", 10),
]

for label, origin, destination, lam in tests:
    result = routing.dijkstra_lexicographic_lambda(
        G, origin, destination, lam
    )

    print(f"\n{label}")
    print(f"Key: {result[0]}")
    print(f"Cities: {result[1]}")
    print(f"Links: {result[2]}")
    print(f"Total time (hours): {result[3]}")