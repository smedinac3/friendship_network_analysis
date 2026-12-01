import streamlit as st
import networkx as nx
import matplotlib.pyplot as plt
import pandas as pd

st.set_page_config(
    page_title="Friendship Network Analysis",
    layout="wide"
)

st.title("College Class Friendship Network")
st.markdown("""
This dashboard explores the friendship relationships
between 10 college students using graph visualization
and social network analysis.
""")
st.divider()

st.header("Project Objectives")
st.markdown("""
- Visualize the friendship network.
- Identify the most connected individuals.
- Calculate centrality measures.
- Detect friendship communities.
- Identify influential individuals.
""")

# -----------------------------------
# Dataset Preparation
# -----------------------------------
nodes = [
    "Alice", "Bob", "Charlie", "Diana", "Eve",
    "Frank", "Grace", "Hannah", "Ian", "Jack"
]

edges = [
    ("Alice", "Bob"),
    ("Alice", "Charlie"),
    ("Bob", "Charlie"),
    ("Charlie", "Diana"),
    ("Diana", "Eve"),
    ("Bob", "Diana"),
    ("Frank", "Eve"),
    ("Eve", "Ian"),
    ("Diana", "Ian"),
    ("Ian", "Grace"),
    ("Grace", "Hannah"),
    ("Hannah", "Jack"),
    ("Grace", "Jack"),
    ("Charlie", "Frank"),
    ("Alice", "Eve"),
    ("Bob", "Jack")
]

G = nx.Graph()

G.add_nodes_from(nodes)
G.add_edges_from(edges)
