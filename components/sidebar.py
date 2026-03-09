from dash import html
import dash_bootstrap_components as dbc
from dash_iconify import DashIconify


def sidebar(calendar_panel):

    return html.Div(

        [

            html.H2("Fraud Monitor"),

            html.Hr(),

            dbc.Nav(

                [

                    dbc.NavLink(
                        [DashIconify(icon="mdi:view-dashboard"), " Dashboard"],
                        href="/",
                        active="exact"
                    ),

                    dbc.NavLink(
                        [DashIconify(icon="mdi:chart-box"), " Analytics"],
                        href="/analytics",
                        active="exact"
                    ),

                    dbc.NavLink(
                        [DashIconify(icon="mdi:credit-card"), " Transactions"],
                        href="/transactions",
                        active="exact"
                    ),

                    dbc.NavLink(
                        [DashIconify(icon="mdi:laptop"), " Devices"],
                        href="/devices",
                        active="exact"
                    ),

                    dbc.NavLink(
                        [DashIconify(icon="mdi:cog"), " Settings"],
                        href="/settings",
                        active="exact"
                    )

                ],

                vertical=True,
                pills=True

            ),

            html.Br(),

            calendar_panel

        ],

        style={

            "position": "fixed",
            "top": 0,
            "left": 0,
            "bottom": 0,
            "width": "400px",
            "padding": "30px",
            "background": "linear-gradient(180deg,#101030,#040414)",
            "overflowY": "auto"

        }

    )