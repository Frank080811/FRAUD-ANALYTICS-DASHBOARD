from dash import html, dcc
import dash_bootstrap_components as dbc

# Import reusable components
from components.kpi_cards import generate_kpis
from components.fraud_profiles import fraud_profiles
from charts.fraud_charts import glass_card


def layout(
        transactions,
        risk_scores,
        devices,
        merged,
        trend_chart,
        risk_dist,
        payment_chart,
        device_chart,
        risk_scatter,
        network_graph,
        geo_heatmap,
        fraud_alerts
):

    # Generate components
    kpi_cards = generate_kpis(transactions, risk_scores, devices)
    profile_panel = fraud_profiles(merged)

    return html.Div(

        [

            # =========================
            # KPI CARDS
            # =========================

            kpi_cards,

            html.Br(),

            # =========================
            # TRANSACTION TREND
            # =========================

            dbc.Row(

                [

                    dbc.Col(

                        html.Div(
                            dcc.Graph(figure=trend_chart),
                            style=glass_card
                        ),

                        width=12

                    )

                ]

            ),

            html.Br(),

            # =========================
            # RISK ANALYTICS
            # =========================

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
                            dcc.Graph(figure=payment_chart),
                            style=glass_card
                        ),
                        width=4
                    ),

                    dbc.Col(
                        html.Div(
                            dcc.Graph(figure=device_chart),
                            style=glass_card
                        ),
                        width=4
                    )

                ]

            ),

            html.Br(),

            # =========================
            # FRAUD RISK + TOP USERS
            # =========================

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

                        profile_panel,

                        width=4

                    )

                ]

            ),

            html.Br(),

            # =========================
            # FRAUD INTELLIGENCE
            # =========================

            dbc.Row(

                [

                    dbc.Col(
                        html.Div(
                            dcc.Graph(figure=geo_heatmap),
                            style=glass_card
                        ),
                        width=6
                    ),

                    dbc.Col(
                        html.Div(
                            dcc.Graph(figure=network_graph),
                            style=glass_card
                        ),
                        width=6
                    )

                ]

            ),

            html.Br(),

            # =========================
            # LIVE FRAUD ALERTS
            # =========================

            dbc.Row(

                [

                    dbc.Col(
                        fraud_alerts,
                        width=12
                    )

                ]

            )

        ]

    )