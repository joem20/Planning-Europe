import streamlit as st
import routing

st.set_page_config(page_title="Planning Europe My Way")
st.title("Planning Europe My Way")
st.caption(
    "Indicative fares for Thu 3 Dec 2026, one adult, direct services only. "
    "Fares collected 5–6 Nov 2026."
)

@st.cache_resource
def load_graph():
    return routing.load_graph("routes_dataset_v1.csv")

try:
    G = load_graph()
except Exception:
    st.error("Route data could not be loaded. Please contact the developer.")
    st.stop()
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

            except ValueError:
                st.error("No route found between these cities.")

            else:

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
                total_minutes = round(metrics["time_hours"] * 60)
                hours = total_minutes // 60
                minutes = total_minutes % 60
                travel_time_display = f"{hours} h {minutes:02d} min"

                col1, col2, col3, col4 = st.columns(4)
                col1.metric("Total price", f"£{metrics['price_gbp']:.2f}")
                col2.metric("Travel time", travel_time_display)
                col3.metric("Changes", metrics["changes"])
                col4.metric("Generalised cost", f"£{total_cost:.2f}")

                with st.expander("How was this calculated?", expanded=False):
                    st.write(
                        "Generalised cost = price + λ × "
                        f"(travel time + {routing.INTERCHANGE_HOURS} × changes)"
                    )

                    st.write(
                        f"£{metrics['price_gbp']:.2f} + "
                        f"£{lam} × "
                        f"({metrics['time_hours']:.3f} + "
                        f"{routing.INTERCHANGE_HOURS} × {metrics['changes']}) "
                        f"= £{total_cost:.2f}"
                    )

                    st.caption(
                        "Travel time excludes waiting at changes, which is covered "
                        f"by the {routing.INTERCHANGE_HOURS} hour allowance per change."
                    )

            