# charts/fraud_charts.py

import plotly.graph_objects as go
import plotly.express as px
import pandas as pd


# -------------------------
# Chart Theme
# -------------------------

def neon_layout(fig, title):

    fig.update_layout(
        template="plotly_dark",
        title=dict(text=title, x=0.02, font=dict(size=18)),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        legend=dict(bgcolor="rgba(0,0,0,0)"),
        font=dict(color="white"),
        margin=dict(l=20, r=20, t=50, b=20),
        xaxis=dict(showgrid=False, zeroline=False),
        yaxis=dict(showgrid=False, zeroline=False)
    )

    fig.update_layout(polar=dict(bgcolor="rgba(0,0,0,0)"))

    return fig


# -------------------------
# Transaction Trend
# -------------------------

def transaction_trend(transactions):

    trend = transactions.groupby("date").size().reset_index(name="count")

    fig = go.Figure()

    fig.add_trace(

        go.Scatter(
            x=trend["date"],
            y=trend["count"],
            mode="lines",
            line=dict(width=3, color="#00f5ff"),
            fill="tozeroy",
            fillcolor="rgba(0,245,255,0.25)"
        )

    )

    return neon_layout(fig, "Transaction Trend")


# -------------------------
# Risk Score Distribution
# -------------------------

def risk_distribution(risk_scores):

    risk_bins = (
        risk_scores["risk_score"]
        .value_counts(bins=7)
        .sort_index()
        .reset_index()
    )

    risk_bins.columns = ["range", "count"]
    risk_bins["range"] = risk_bins["range"].astype(str)

    colors = [
        "#2b2b45","#2b2b45",
        "#ff4ecd","#ff4ecd","#ff4ecd",
        "#2b2b45","#2b2b45"
    ]

    fig = go.Figure()

    fig.add_trace(

        go.Bar(
            x=risk_bins["range"],
            y=risk_bins["count"],
            marker=dict(color=colors),
            width=0.55
        )

    )

    return neon_layout(fig, "Risk Score Distribution")


# -------------------------
# Risk Level Donut
# -------------------------

def risk_level_donut(risk_scores):

    risk_counts = risk_scores["risk_level"].value_counts()

    fig = go.Figure(

        data=[

            go.Pie(
                labels=risk_counts.index,
                values=risk_counts.values,
                hole=.65,
                marker=dict(colors=["#00f5ff","#ff2edc","#ffd400"])
            )

        ]

    )

    return neon_layout(fig, "Risk Level Distribution")


# -------------------------
# Payment Method Half Donut
# -------------------------

def payment_methods(transactions):

    payment_counts = transactions["payment_method"].value_counts().reset_index()
    payment_counts.columns = ["method","count"]

    labels = payment_counts["method"].tolist()
    values = payment_counts["count"].tolist()

    labels_half = labels + ["hidden"]
    values_half = values + [sum(values)]

    colors = ["#9D4EDD","#4895EF","#4CC9F0","#F9C74F"]
    colors_half = colors + ["rgba(0,0,0,0)"]

    fig = go.Figure()

    fig.add_trace(

        go.Pie(
            labels=labels_half,
            values=values_half,
            hole=0.70,
            rotation=180,
            marker=dict(colors=colors_half),
            textinfo="percent"
        )

    )

    fig.update_layout(

        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        title="Payment Methods",

        annotations=[

            dict(
                text=str(len(transactions)),
                x=0.5,
                y=0.35,
                showarrow=False,
                font=dict(size=28,color="white")
            )

        ]

    )

    return fig


# -------------------------
# Device Chart
# -------------------------

def device_chart(devices):

    device_counts = devices["device_type"].value_counts().reset_index()
    device_counts.columns=["device","count"]

    fig = px.pie(

        device_counts,
        values="count",
        names="device",
        hole=0.6,
        color_discrete_sequence=["#7b2cff","#00f5ff","#ff2edc","#ffd400"]

    )

    return neon_layout(fig, "Device Types")


# -------------------------
# Fraud Bubble Chart
# -------------------------

def fraud_scatter(merged):

    merged = merged.sort_values("transaction_timestamp")

    fig = px.scatter(

        merged,
        x="amount",
        y="risk_score",
        animation_frame="date",
        size="amount",
        size_max=40,
        color="risk_level",

        color_discrete_map={
            "LOW":"#00f5ff",
            "MEDIUM":"#ffd400",
            "HIGH":"#ff2edc"
        },

        hover_data=["user_id","transaction_id","risk_score"],
        title="Fraud Risk Movement"

    )

    return neon_layout(fig,"Fraud Risk Movement")


# -------------------------
# Glass Card Style
# -------------------------

glass_card = {

"background":"rgba(255,255,255,0.04)",
"border":"1px solid rgba(255,255,255,0.08)",
"backdropFilter":"blur(10px)",
"borderRadius":"16px",
"padding":"10px"

}