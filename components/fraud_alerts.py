from dash import html


def fraud_alerts_panel(merged):

    alerts = merged.sort_values("risk_score",ascending=False).head(10)

    rows = []

    for _, row in alerts.iterrows():

        rows.append(

            html.Div(

                [

                    html.B(f"User {row['user_id']}"),

                    html.Div(f"Amount: ${row['amount']}"),

                    html.Div(f"Risk Score: {round(row['risk_score'],2)}")

                ],

                style={
                    "borderBottom":"1px solid rgba(255,255,255,0.08)",
                    "padding":"10px"
                }

            )

        )

    return html.Div(

        [

            html.H5("🚨 Live Fraud Alerts"),

            html.Div(rows)

        ],

        style={
            "background":"rgba(255,255,255,0.04)",
            "border":"1px solid rgba(255,255,255,0.08)",
            "padding":"20px",
            "borderRadius":"15px"
        }

    )