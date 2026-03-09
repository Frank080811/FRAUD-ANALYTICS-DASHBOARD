import networkx as nx
import plotly.graph_objects as go


def fraud_network_graph(merged):

    G = nx.Graph()

    # Safety check
    required_cols = ["user_id", "transaction_id"]

    for col in required_cols:
        if col not in merged.columns:
            raise ValueError(f"{col} column missing in merged dataframe")

    for _, row in merged.head(200).iterrows():

        user = f"User {row['user_id']}"
        tx = f"TX {row['transaction_id']}"

        device = f"Device {row['device_id']}" if "device_id" in merged.columns else "Unknown Device"
        merchant = f"Merchant {row['merchant']}" if "merchant" in merged.columns else "Unknown Merchant"

        # Add nodes
        G.add_node(user, type="user")
        G.add_node(device, type="device")
        G.add_node(tx, type="transaction")
        G.add_node(merchant, type="merchant")

        # Add edges
        G.add_edge(user, device)
        G.add_edge(device, tx)
        G.add_edge(tx, merchant)

    pos = nx.spring_layout(G, k=0.45)

    edge_x = []
    edge_y = []

    for edge in G.edges():

        x0, y0 = pos[edge[0]]
        x1, y1 = pos[edge[1]]

        edge_x.extend([x0, x1, None])
        edge_y.extend([y0, y1, None])

    edge_trace = go.Scatter(

        x=edge_x,
        y=edge_y,

        mode="lines",

        line=dict(width=1, color="#888"),

        hoverinfo="none"

    )

    node_x = []
    node_y = []
    text = []

    for node in G.nodes():

        x, y = pos[node]

        node_x.append(x)
        node_y.append(y)

        text.append(node)

    node_trace = go.Scatter(

        x=node_x,
        y=node_y,

        mode="markers+text",

        text=text,

        textposition="top center",

        marker=dict(
            size=12,
            color="#ff4ecd"
        )

    )

    fig = go.Figure(data=[edge_trace, node_trace])

    fig.update_layout(

        title="Fraud Network Graph (Fraud Ring Detection)",

        template="plotly_dark",

        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",

        margin=dict(l=10, r=10, t=40, b=10),

        xaxis=dict(showgrid=False, zeroline=False, visible=False),
        yaxis=dict(showgrid=False, zeroline=False, visible=False)

    )

    return fig