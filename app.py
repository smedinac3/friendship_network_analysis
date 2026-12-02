import streamlit as st
import networkx as nx
import matplotlib.pyplot as plt
import pandas as pd

from matplotlib.patches import Patch
from networkx.algorithms.community import (
    greedy_modularity_communities,
    modularity
)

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

st.subheader("Student Friendship Directory")
friendship_df = pd.DataFrame({
    "Student": list(G.nodes()),
    "Friends": [
        ", ".join(sorted(G.neighbors(node)))
        for node in G.nodes()
    ],
    "Total Friends": [
        G.degree(node)
        for node in G.nodes()
    ]
})

st.dataframe(
    friendship_df,
    hide_index = True,
    use_container_width = True
)

# ===================================
# Network Visualization
# ===================================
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

node_size = 2000

fig, ax = plt.subplots(figsize = (10, 7))
nx.draw(
    G,
    pos,
    ax = ax,
    with_labels = show_labels,
    node_color = "lightblue",
    node_size = node_size,
    edge_color = "gray",
    font_size = 10,
    font_weight = "bold",
    width = 1.5
)

ax.set_title("College Class Friendship Network")
st.pyplot(fig)
plt.close(fig)

# ===================================
# Degree Analysis
# ===================================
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

st.subheader("Most Connected Students in the Network")

degree_node_colors = [
    "orange" if degrees[node] == max_degree
    else "lightblue"
    for node in G.nodes()
]

degree_node_size = [
        node_size * (degrees[node] / average_degree)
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

# ===================================
# Centrality Measures
# ===================================
st.header("Centrality Measures")
st.write("""
Centrality meassures identifies and analysis students who
occupy important positions within the network,
including those who connect different groups
and those who can efficiently reach others.
""")

betweenness_centrality = nx.betweenness_centrality(G)
closeness_centrality = nx.closeness_centrality(G)

centrality_df = pd.DataFrame({
    "Student": list(G.nodes()),
    "Degree": [
        degrees[node] for node in G.nodes()
    ],
    "Betweenness Centrality": [
        betweenness_centrality[node] for node in G.nodes()
    ],
    "Closeness Centrality": [
        closeness_centrality[node] for node in G.nodes()
    ]
})

st.subheader("Student Centrality Measurements")
st.dataframe(
    centrality_df.round(4),
    hide_index = True
)

highest_betweenness = max(
    betweenness_centrality,
    key = betweenness_centrality.get
)

highest_closeness = max(
    closeness_centrality,
    key = closeness_centrality.get
)

col1, col2 = st.columns(2)
col1.metric(
    "Highest Betweenness Centrality",
    highest_betweenness
)
col1.caption(
    f"Score: {betweenness_centrality[highest_betweenness]:.4f}"
)

col2.metric(
    "Highest Closeness Centrality",
    highest_closeness
)
col2.caption(
    f"Score: {closeness_centrality[highest_closeness]:.4f}"
)

st.subheader("Interactive Centrality Network")
centrality_option = st.selectbox(
    "Select Centrality Measurement",
    [
        "Betweenness Centrality",
        "Closeness Centrality"
    ]
)

if centrality_option == "Betweenness Centrality":
    selected_centrality = betweenness_centrality
elif centrality_option == "Closeness Centrality":
    selected_centrality = closeness_centrality

node_values = [
    selected_centrality[node]
    for node in G.nodes()
]

fig, ax = plt.subplots(figsize = (10, 7))
nx.draw_networkx_edges(
    G,
    pos,
    ax=ax,
    edge_color="gray",
    width=1.5
)

node_plot = nx.draw_networkx_nodes(
    G,
    pos,
    ax = ax,
    node_color = node_values,
    node_size = degree_node_size,
    cmap = plt.cm.YlOrRd,
    vmin = 0,
    vmax = max(node_values)
)

nx.draw_networkx_labels(
        G,
        pos,
        ax = ax,
        font_size = 10,
        font_weight = "bold"
    )

fig.colorbar(
    node_plot,
    ax = ax,
    label = centrality_option,
    shrink = 0.75
)

ax.set_title(
    f"Friendship Network by {centrality_option}"
)
ax.set_axis_off()

plt.tight_layout()
st.pyplot(fig)
plt.close(fig)

st.subheader("Centrality Analysis Findings")
st.markdown("""
- Bob has the highest betweenness centrality
  of 0.25, indicating that he frequently
  appears along shortest paths between
  other students.

- Bob also has the highest closeness centrality
  of 0.6429, indicating that he can efficiently
  reach other students within the network.

- Ian has the second-highest betweenness
  centrality of 0.1759 despite having only
  three direct friendships.

- Diana and Ian share the second-highest
  closeness centrality of 0.6.

- Hannah has the lowest betweenness and
  closeness centrality scores.
""")
st.divider()

# ===================================
# Community Detection
# ===================================
st.header("Community Detection")

st.write("""
In community detection we identify groups of students
who are more strongly connected to one another
within the friendship network.
""")

communities = list(greedy_modularity_communities(G))

col1, col2, col3 = st.columns(3)
col1.metric(
    "Detected Friendship Groups",
    len(communities)
)
col2.metric(
    "Largest Friendship Group",
    max(len(c) for c in communities)
)

node_to_comm = {}
for i, community in enumerate(communities, 1):
    for node in community:
        node_to_comm[node] = i

st.subheader("Friendship Network")

palette = [
    "steelblue",
    "seagreen",
    "orange"
]

community_colors = [
    palette[node_to_comm[node] - 1]
    for node in G.nodes()
]

community_option = st.selectbox(
    "Highlight Community",
    ["All Friendships Groups"] + [
        f"Group {i + 1}"
        for i in range(len(communities))
    ]
)

if community_option == "All Friendships Groups":
    community_colors = [
        palette[node_to_comm[node] - 1]
        for node in G.nodes()
    ]
else:
    selected_community = int(
        community_option.split()[-1]
    )
    community_colors = [
        palette[node_to_comm[node] - 1]
        if node_to_comm[node] == selected_community
        else "lightgray"
        for node in G.nodes()
    ]

fig, ax = plt.subplots(figsize = (10, 7))
nx.draw(
    G,
    pos,
    ax = ax,
    with_labels = show_labels,
    node_color = community_colors,
    node_size = degree_node_size,
    edge_color = "gray",
    font_size = 10,
    font_weight = "bold",
    width = 1.5
)

ax.set_title("Detected Friendship Communities")
legend_elements = [
    Patch(
        color = palette[i],
        label = f"Friendship Group {i + 1}"
    )
    for i in range(len(communities))
]

ax.legend(
    handles = legend_elements,
    loc = "upper right"
)

plt.tight_layout()
st.pyplot(fig)
plt.close(fig)

st.subheader("Community Detection Findings")
st.markdown("""
- The greedy modularity algorithm identified
  three friendship communities.

- Group 1 contains four students, while
  Groups 2 and 3 contain three students each.
""")
st.divider()

# ===================================
# Influence
# ===================================
st.header("Influence")
st.write("""
In influence we identify students who
are best positioned to spread information
throughout the friendship network.
""")

most_influential = max(
    closeness_centrality,
    key = closeness_centrality.get
)

col1, col2, col3, col4 = st.columns(4)
col1.metric(
    "Most Influential Student",
    most_influential
)
col2.metric(
    "Direct Friendships",
    degrees[most_influential]
)
col3.metric(
    "Betweenness Centrality",
    f"{betweenness_centrality[most_influential]:.4f}"
)
col4.metric(
    "Closeness Centrality",
    f"{closeness_centrality[most_influential]:.4f}"
)

influence_colors = [
    "red" if node == most_influential
    else "lightblue"
    for node in G.nodes()
]

influence_sizes = [
    node_size * 1.5 if node == most_influential
    else node_size
    for node in G.nodes()
]

influence_edge_colors = [
    "red" if most_influential in edge
    else "lightgray"
    for edge in G.edges()
]

influence_edge_widths = [
    2.5 if most_influential in edge
    else 1.5
    for edge in G.edges()
]

st.subheader("Most Influential Student in the Network")
fig, ax = plt.subplots(figsize=(10, 7))
nx.draw(
    G,
    pos,
    ax = ax,
    with_labels = show_labels,
    node_color = influence_colors,
    node_size = influence_sizes,
    edge_color = influence_edge_colors,
    width = influence_edge_widths,
    font_size = 10,
    font_weight = "bold"
)

ax.set_title(
    f"Most Influential Student: {most_influential}"
)

legend_elements = [
    Patch(color = "red", label = "Most Influential Student"),
    Patch(color = "lightblue", label = "Other Students")
]

ax.legend(
    handles = legend_elements,
    loc = "upper right"
)

plt.tight_layout()
st.pyplot(fig)
plt.close(fig)

st.subheader("Why is Bob the Most Influential?")
st.markdown("""
Bob is identified as the strongest candidate
for spreading information because:

- He shares the highest degree of four
  direct friendships.

- He has the highest betweenness centrality
  of 0.25.

- He has the highest closeness centrality
  of 0.6429.

- He has direct friendships with students
  across all three communities.

- He can reach every student in the network
  within two friendship connections.
""")

st.subheader("Information Spread from Bob")
st.write("""
Use the slider to explore how information
could spread from Bob to the remaining
students in the network.
""")

spread_distances = nx.shortest_path_length(
    G,
    source = most_influential
)

max_rounds = max(spread_distances.values())

spread_round = st.slider(
    "Information-Spreading Round",
    min_value = 0,
    max_value = max_rounds,
    value = 0
)

informed_students = [
    node for node, distance in spread_distances.items()
    if distance <= spread_round
]

informed_count = len(informed_students)
reach_percentage = informed_count / total_students

col1, col2, col3 = st.columns(3)
col1.metric(
    "Students Informed",
    f"{informed_count}/{total_students}"
)
col2.metric(
    "Network Reach",
    f"{reach_percentage:.0%}"
)
col3.metric(
    "Rounds Remaining",
    max_rounds - spread_round
)
st.progress(reach_percentage)

spread_colors = []
for node in G.nodes():
    if node == most_influential:
        spread_colors.append("red")
    elif node in informed_students:
        spread_colors.append("seagreen")
    else:
        spread_colors.append("lightgray")

fig, ax = plt.subplots(figsize=(10, 7))
nx.draw(
    G,
    pos,
    ax = ax,
    with_labels = show_labels,
    node_color = spread_colors,
    node_size = influence_sizes,
    edge_color = "gray",
    width = 1.5,
    font_size = 10,
    font_weight = "bold"
)

ax.set_title(
    f"Information Spread from {most_influential}"
)

legend_elements = [
    Patch(color = "red", label = "Information Source"),
    Patch(color = "seagreen", label = "Informed Students"),
    Patch(color = "lightgray", label = "Uninformed Students")
]

ax.legend(
    handles = legend_elements,
    loc = "upper right"
)

plt.tight_layout()
st.pyplot(fig)
plt.close(fig)

newly_informed = [
    node for node, distance in spread_distances.items()
    if distance == spread_round
]

st.write(
    "**Newly informed students:**",
    ", ".join(sorted(newly_informed))
)

st.subheader("Influence Analysis Findings")
st.markdown("""
Bob is identified as the strongest candidate
for spreading information throughout the
friendship network.

His high betweenness centrality demonstrates
his importance as an intermediary, while his
high closeness centrality indicates that he
can efficiently reach other students.

The information-spreading simulation shows
that Bob can reach 50% of the network after
one round and 100% after two rounds, assuming
that every informed student shares information
with their friends during each round.

These findings shows how a student's
position within a network can influence their
potential ability to distribute information.
""")
st.divider()
