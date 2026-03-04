import networkx as nx
import matplotlib.pyplot as plt


def visualize_graph(graph):

    G = nx.DiGraph()

    # Add entity nodes
    for entity in graph["entities"]:
        node_id = entity["id"]
        node_type = entity["type"]

        G.add_node(node_id, type=node_type)

    # Add claim nodes + edges
    for claim in graph["claims"]:

        subject = claim["subject"]
        obj = claim["object"]
        relation = claim["type"]

        # Shorten long labels
        label_obj = obj[:40] + "..." if len(obj) > 40 else obj

        G.add_node(label_obj, type="claim")

        G.add_edge(subject, label_obj, label=relation)

    # Layout
    pos = nx.spring_layout(G, k=1.2, seed=42)

    # Node colors
    node_colors = []
    for node in G.nodes():
        node_type = G.nodes[node].get("type")

        if node_type == "Person":
            node_colors.append("#87CEEB")  # light blue
        elif node_type == "Email":
            node_colors.append("#FFA500")  # orange
        else:
            node_colors.append("#90EE90")  # light green

    # Draw graph
    plt.figure(figsize=(14, 10))

    nx.draw_networkx_nodes(
        G,
        pos,
        node_color=node_colors,
        node_size=1500,
        alpha=0.9
    )

    nx.draw_networkx_edges(
        G,
        pos,
        arrows=True,
        arrowstyle="-|>",
        width=1.5
    )

    nx.draw_networkx_labels(
        G,
        pos,
        font_size=9,
        font_weight="bold"
    )

    # Edge labels
    edge_labels = nx.get_edge_attributes(G, "label")

    nx.draw_networkx_edge_labels(
        G,
        pos,
        edge_labels=edge_labels,
        font_size=8
    )

    plt.title("Memory Graph Visualization", fontsize=16)
    plt.axis("off")
    plt.tight_layout()

    plt.show()