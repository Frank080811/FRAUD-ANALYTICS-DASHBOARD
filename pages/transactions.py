from dash import html, dcc, dash_table
import dash_bootstrap_components as dbc
import plotly.express as px


glass_card = {
    "background": "rgba(255,255,255,0.04)",
    "border": "1px solid rgba(255,255,255,0.08)",
    "borderRadius": "16px",
    "padding": "10px"
}


def layout(transactions, merged):

    # -------------------------
    # Fraud Timeline
    # -------------------------

    trend = transactions.groupby("date").size().reset_index(name="count")

    timeline = px.line(
        trend,
        x="date",
        y="count",
        title="Transaction Volume Timeline"
    )

    timeline.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)"
    )

    # -------------------------
    # Transaction Table
    # -------------------------

    table = dash_table.DataTable(

        data=merged.head(100).to_dict("records"),

        columns=[
            {"name": i, "id": i} for i in merged.columns
        ],

        page_size=12,

        style_table={
            "overflowX": "auto"
        },

        style_header={
            "backgroundColor": "#111134",
            "color": "white",
            "border": "none"
        },

        style_cell={
            "backgroundColor": "#0e0e2c",
            "color": "white",
            "border": "none",
            "textAlign": "left"
        },

        style_data_conditional=[

            {
                "if": {"filter_query": "{risk_level} = HIGH"},
                "backgroundColor": "#3a0d2e",
                "color": "#ff4ecd"
            }

        ]

    )

    return html.Div(

        [

            html.H3("Transaction Monitoring"),

            html.Br(),

            # -------------------------
            # Search + Filters
            # -------------------------

            dbc.Row(

                [

                    dbc.Col(
                        dcc.Input(
                            placeholder="Search User / Transaction",
                            style={
                                "width": "100%",
                                "background": "#111134",
                                "border": "none",
                                "color": "white",
                                "padding": "10px"
                            }
                        ),
                        width=6
                    ),

                    dbc.Col(
                        dcc.Dropdown(
                            options=[
                                {"label": "LOW", "value": "LOW"},
                                {"label": "MEDIUM", "value": "MEDIUM"},
                                {"label": "HIGH", "value": "HIGH"}
                            ],
                            placeholder="Filter Risk Level",
                            style={
                                "background": "#111134"
                            }
                        ),
                        width=6
                    )

                ]

            ),

            html.Br(),

            # -------------------------
            # Timeline Chart
            # -------------------------

            dbc.Row(

                [

                    dbc.Col(

                        html.Div(
                            dcc.Graph(figure=timeline),
                            style=glass_card
                        ),

                        width=12

                    )

                ]

            ),

            html.Br(),

            # -------------------------
            # Transaction Table
            # -------------------------

            html.Div(
                table,
                style=glass_card
            )

        ]

    )