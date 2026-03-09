from dash import html
import dash_bootstrap_components as dbc
from dash_iconify import DashIconify


def kpi_card(title, value, icon):

    return html.Div(

        [

            DashIconify(icon=icon, width=30, color="#00f5ff"),

            html.H4(title),

            html.H2(value)

        ],

        style={

            "background":"rgba(255,255,255,0.04)",
            "border":"1px solid rgba(255,255,255,0.08)",
            "padding":"25px",
            "borderRadius":"18px",
            "textAlign":"center"

        }

    )


def generate_kpis(transactions, risk_scores, devices):

    total_tx = len(transactions)

    high_risk = risk_scores[risk_scores["risk_level"]=="HIGH"]["user_id"].nunique()

    avg_risk = round(risk_scores["risk_score"].mean(),2)

    devices_count = devices["device_id"].nunique()


    return dbc.Row(

        [

            dbc.Col(kpi_card("Transactions", total_tx, "mdi:swap-horizontal")),

            dbc.Col(kpi_card("High Risk", high_risk, "mdi:alert")),

            dbc.Col(kpi_card("Avg Risk", avg_risk, "mdi:speedometer")),

            dbc.Col(kpi_card("Devices", devices_count, "mdi:laptop"))

        ],

        className="g-4"

    )