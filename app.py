import streamlit as st
import networkx as nx
import matplotlib.pyplot as plt
import pandas as pd

from matplotlib.patches import Patch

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

total_students = G.number_of_nodes()
total_friendships = G.number_of_edges()
average_degree = (
    sum(dict(G.degree()).values()) / total_students
)

st.header("Network Overview")
col1, col2, col3 = st.columns(3)
col1.metric("Total Students", total_students)
col2.metric("Total Friendships", total_friendships)
col3.metric("Average Degree", f"{average_degree:.1f}")
st.divider()

edges_df = pd.DataFrame(
    edges,
    columns=["Student 1", "Student 2"]
)

with st.expander("View Friendship Dataset"):
    st.dataframe(
        edges_df,
        hide_index = True
    )

# -----------------------------------
# Network Visualization
# -----------------------------------
st.header("Friendship Network Visualization")
st.write("""
Each node represents a student, while each edge
represents a friendship between two students.
""")

st.sidebar.header("Network Settings")
layout_option = st.sidebar.selectbox(
    "Select Graph Layout",
    [
        "Spring",
        "Circular",
    ]
)

if layout_option == "Spring":
    pos = nx.spring_layout(G, seed = 3)
elif layout_option == "Circular":
    pos = nx.circular_layout(G)
    
show_labels = st.sidebar.checkbox(
    "Show Student Names",
    value = True
)

fig, ax = plt.subplots(figsize = (10, 7))
nx.draw(
    G,
    pos,
    ax = ax,
    with_labels = show_labels,
    node_color = "lightblue",
    node_size = 2000,
    edge_color = "gray",
    font_size = 10,
    font_weight = "bold",
    width = 1.5
)

ax.set_title("College Class Friendship Network")
st.pyplot(fig)
plt.close(fig)

# -----------------------------------
# Degree Analysis
# -----------------------------------
st.header("Degree Analysis")
st.write("""
Degree analysis measures the number of direct
friendships each student has within the network.
""")

degrees = dict(G.degree())

max_degree = max(degrees.values())
min_degree = min(degrees.values())

most_connected = [
    node for node, degree in degrees.items()
    if degree == max_degree
]

least_connected = [
    node for node, degree in degrees.items()
    if degree == min_degree
]

col1, col2, col3 = st.columns(3)
col1.metric("Highest Degree", max_degree)
col2.metric("Lowest Degree", min_degree)
col3.metric("Most Connected Students", len(most_connected))
st.write(
    "**Most connected:**",
    ", ".join(most_connected)
)
st.write(
    "**Least connected:**",
    ", ".join(least_connected)
)

st.subheader("Most Connected Students in the Network")

degree_node_colors = [
    "orange" if degrees[node] == max_degree
    else "lightblue"
    for node in G.nodes()
]

degree_node_sizes = [
        2000 * (degrees[node] / average_degree)
        for node in G.nodes()
    ]

fig, ax = plt.subplots(figsize = (10, 7))
nx.draw(
    G,
    pos,
    ax = ax,
    with_labels = show_labels,
    node_color = degree_node_colors,
    node_size = degree_node_size,
    edge_color = "gray",
    font_size = 10,
    font_weight = "bold",
    width = 1.5
)

ax.set_title("Friendship Network by Degree")

legend_elements = [
    Patch(
        color = "orange",
        label = "Highest Degree"
    ),
    Patch(
        color = "lightblue",
        label = "Other Students"
    )
]
ax.legend(
    handles = legend_elements,
    loc = "upper right"
)
st.pyplot(fig)
plt.close(fig)

st.subheader("Degree Analysis Findings")
st.markdown("""
- Bob, Charlie, Diana, and Eve are the most
  connected students, each having four direct
  friendships.
  
- Frank and Hannah have the fewest direct
  friendships, with two connections each.
""")
st.divider()
