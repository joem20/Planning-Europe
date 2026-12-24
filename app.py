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
    st.write("Origin:", origin)
    st.write("Destination:", destination)
    st.write("Value of time:", f"£{lam}/hour")