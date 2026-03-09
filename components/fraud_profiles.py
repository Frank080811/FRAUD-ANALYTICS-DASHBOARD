from dash import html
from dash_iconify import DashIconify


def fraud_profiles(merged):

    top_users = merged.sort_values(
        "risk_score",
        ascending=False
    ).head(5)

    profiles = []

    for _, row in top_users.iterrows():

        profiles.append(

            html.Div(

                [

                    DashIconify(
                        icon="mdi:account-circle",
                        width=40,
                        color="#ff4ecd"
                    ),

                    html.Div(

                        [

                            html.B(f"User {row['user_id']}"),

                            html.Div(
                                f"Risk Score: {round(row['risk_score'],2)}"
                            )

                        ]

                    )

                ],

                style={
                    "display":"flex",
                    "gap":"10px",
                    "marginBottom":"10px",
                    "alignItems":"center"
                }

            )

        )


    return html.Div(

        [

            html.H5("Top Suspected Customers"),

            html.Br(),

            *profiles

        ],

        style={

            "background":"rgba(255,255,255,0.04)",
            "border":"1px solid rgba(255,255,255,0.08)",
            "padding":"20px",
            "borderRadius":"15px"

        }

    )