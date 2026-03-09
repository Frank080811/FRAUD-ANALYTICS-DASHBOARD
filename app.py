import dash
from dash import html, dcc
from dash.dependencies import Input, Output
import dash_bootstrap_components as dbc
import pandas as pd

# -------------------------
# Import modules
# -------------------------

from data.load_data import load_data

from charts.fraud_charts import (
    transaction_trend,
    risk_distribution,
    risk_level_donut,
    payment_methods,
    device_chart,
    fraud_scatter
)

from charts.fraud_network import fraud_network_graph
from charts.fraud_heatmap import fraud_geo_heatmap

from components.sidebar import sidebar
from components.calendar_filters import calendar_panel
from components.kpi_cards import generate_kpis
from components.fraud_alerts import fraud_alerts_panel

from pages.dashboard import layout as dashboard_layout
from pages.analytics import layout as analytics_layout
from pages.transactions import layout as transactions_layout

from simulation.fraud_stream import generate_transaction


# -------------------------
# Load Data
# -------------------------

transactions, risk_scores, devices, merged = load_data()

# Live simulation storage
live_transactions = transactions.copy()
live_merged = merged.copy()

transaction_counter = 100000


# -------------------------
# Initialize App
# -------------------------

app = dash.Dash(
    __name__,
    external_stylesheets=[
        dbc.themes.DARKLY,
        "https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css"
    ],
    suppress_callback_exceptions=True
)


# -------------------------
# Layout
# -------------------------

app.layout = html.Div(

    [

        dcc.Location(id="url"),

        # Auto refresh every 30 seconds
        dcc.Interval(
            id="dashboard-refresh",
            interval=30 * 1000,
            n_intervals=0
        ),

        # Sidebar (calendar_panel must be CALLED)
        sidebar(calendar_panel()),

        html.Div(
            id="page-content",
            style={
                "margin-left": "420px",
                "padding": "40px",
                "background": "#050515",
                "minHeight": "100vh"
            }
        )

    ]

)


# -------------------------
# Page Router + Live Data
# -------------------------

@app.callback(
    Output("page-content", "children"),
    [
        Input("url", "pathname"),
        Input("dashboard-refresh", "n_intervals")
    ]
)

def render_page(pathname, n):

    global live_transactions, live_merged, transaction_counter

    # -------------------------
    # Simulate Incoming Transaction
    # -------------------------

    new_tx = generate_transaction(transaction_counter)

    transaction_counter += 1

    live_transactions = pd.concat(
        [live_transactions, new_tx],
        ignore_index=True
    )

    live_merged = pd.concat(
        [live_merged, new_tx],
        ignore_index=True
    )


    # -------------------------
    # Rebuild Charts
    # -------------------------

    trend_chart = transaction_trend(live_transactions)

    risk_dist = risk_distribution(live_merged)

    payment_chart = payment_methods(live_transactions)

    device_chart_fig = device_chart(devices)

    risk_scatter_chart = fraud_scatter(live_merged)

    network_graph = fraud_network_graph(live_merged)

    geo_heatmap = fraud_geo_heatmap(live_transactions)

    fraud_alerts = fraud_alerts_panel(live_merged)

    kpi_cards = generate_kpis(live_transactions, risk_scores, devices)


    # -------------------------
    # Page Routing
    # -------------------------

    if pathname == "/analytics":

        return analytics_layout(
            risk_scatter_chart,
            risk_dist,
            risk_level_donut(risk_scores)
        )

    elif pathname == "/transactions":

        return transactions_layout(
            live_transactions,
            live_merged
        )

    else:

        return dashboard_layout(
            live_transactions,
            risk_scores,
            devices,
            live_merged,
            trend_chart,
            risk_dist,
            payment_chart,
            device_chart_fig,
            risk_scatter_chart,
            network_graph,
            geo_heatmap,
            fraud_alerts
        )


# -------------------------
# Run Server
# -------------------------

if __name__ == "__main__":
    app.run(debug=True)