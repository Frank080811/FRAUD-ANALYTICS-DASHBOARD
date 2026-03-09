from dash import html, dcc
import dash_bootstrap_components as dbc
import plotly.express as px
import plotly.graph_objects as go


glass_card = {
    "background":"rgba(255,255,255,0.04)",
    "border":"1px solid rgba(255,255,255,0.08)",
    "borderRadius":"16px",
    "padding":"10px"
}


def layout(risk_scatter, risk_dist, risk_level_chart):

    # -------------------------
    # Fraud Risk Gauge
    # -------------------------

    fraud_gauge = go.Figure(

        go.Indicator(

            mode="gauge+number",

            value=0.62,

            title={"text":"AI Fraud Risk Index"},

            gauge={
                "axis":{"range":[0,1]},

                "bar":{"color":"#ff4ecd"},

                "steps":[
                    {"range":[0,0.4],"color":"green"},
                    {"range":[0.4,0.7],"color":"orange"},
                    {"range":[0.7,1],"color":"red"}
                ]
            }
        )
    )

    fraud_gauge.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)"
    )

    # -------------------------
    # Fraud Amount Histogram
    # -------------------------

    amount_hist = px.histogram(
        x=[100,200,300,450,600,800,1200],
        nbins=20,
        title="Fraud Transaction Amount Distribution"
    )

    amount_hist.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)"
    )

    return html.Div(

        [

        html.H3("Fraud Analytics"),

        html.Br(),

        dbc.Row(

            [

                dbc.Col(
                    html.Div(
                        dcc.Graph(figure=risk_scatter),
                        style=glass_card
                    ),
                    width=8
                ),

                dbc.Col(
                    html.Div(
                        dcc.Graph(figure=fraud_gauge),
                        style=glass_card
                    ),
                    width=4
                )

            ]

        ),

        html.Br(),

        dbc.Row(

            [

                dbc.Col(
                    html.Div(
                        dcc.Graph(figure=risk_dist),
                        style=glass_card
                    ),
                    width=4
                ),

                dbc.Col(
                    html.Div(
                        dcc.Graph(figure=risk_level_chart),
                        style=glass_card
                    ),
                    width=4
                ),

                dbc.Col(
                    html.Div(
                        dcc.Graph(figure=amount_hist),
                        style=glass_card
                    ),
                    width=4
                )

            ]

        )

        ]

    )