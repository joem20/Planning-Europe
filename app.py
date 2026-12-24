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
            st.write("Links:", links)
            st.write("Total price:", f"£{metrics['price_gbp']:.2f}")
            st.write("Travel time:", f"{metrics['time_hours']:.3f} hours")
            st.write("Changes:", metrics["changes"])
            st.write("Generalised cost:", f"£{total_cost:.2f}")

        except ValueError:
            st.error("No route found between these cities.")
