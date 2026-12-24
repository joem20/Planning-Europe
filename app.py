import streamlit as st
import routing

st.set_page_config(page_title="Planning Europe My Way")
st.title("Planning Europe My Way")

@st.cache_resource
def load_graph():
    return routing.load_graph("routes_dataset_v1.csv")

G = load_graph()
cities = sorted(G.nodes())

origin = st.selectbox("Origin", cities)
destination = st.selectbox("Destination", cities)

lam = st.select_slider(
    "Value of time (£ per hour)",
    options=[0, 5, 10, 20, 30],
    value=10,
    format_func=lambda x: f"£{x}/hour"
)

st.caption("Available values: £0  |  £5  |  £10  |  £20  |  £30 per hour")
if st.button("Find route"):

        if origin == destination:
                st.warning("Please choose two different cities.")

        else:
            routing.set_generalised_costs(G, lam)

            try:
                cost, route_cities, links = routing.dijkstra_with_transfers(
                    G, origin, destination, lam
                )

                metrics = routing.evaluate_route(G, links)
                total_cost = routing.generalised_cost(metrics, lam)

                st.write("Route:", " → ".join(route_cities))
                leg_rows = []

                for i, link_id in enumerate(links):
                    city_a = route_cities[i]
                    city_b = route_cities[i + 1]

                    edge = G.get_edge_data(city_a, city_b, key=link_id)

                    leg_rows.append({
                        "From": city_a,
                        "To": city_b,
                        "Operator": edge["operator"],
                        "Mode": edge["mode"],
                        "Price (£)": f"£{edge['price_gbp']:.2f}",
                        "Time (hours)": f"{edge['time_hours']:.3f}",
                        "Link ID": link_id
                })

                st.table(leg_rows)
                st.write("Links:", ", ".join(links))
                st.write("Total price:", f"£{metrics['price_gbp']:.2f}")
                st.write("Travel time:", f"{metrics['time_hours']:.3f} hours")
                st.write("Changes:", f"{metrics['changes']}")
                st.write("Generalised cost:", f"£{total_cost:.2f}")

            except ValueError:
                st.error("No route found between these cities.")    