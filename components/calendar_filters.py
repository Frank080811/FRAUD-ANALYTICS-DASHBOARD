from dash import html, dcc
import calendar
from datetime import datetime


def calendar_panel():

    today = datetime.today()

    year = today.year
    month = today.month
    current_day = today.day

    cal = calendar.monthcalendar(year, month)

    calendar_rows = []

    header = html.Tr(
        [html.Th(day) for day in ["Mon","Tue","Wed","Thu","Fri","Sat","Sun"]]
    )

    calendar_rows.append(header)

    for week in cal:

        row = []

        for day in week:

            if day == 0:

                row.append(html.Td(""))

            elif day == current_day:

                row.append(

                    html.Td(

                        str(day),

                        style={
                            "background":"#ff4ecd",
                            "color":"white",
                            "textAlign":"center",
                            "padding":"6px"
                        }

                    )

                )

            else:

                row.append(

                    html.Td(
                        str(day),
                        style={
                            "textAlign":"center",
                            "padding":"6px"
                        }
                    )

                )

        calendar_rows.append(html.Tr(row))


    calendar_widget = html.Table(

        calendar_rows,

        style={
            "width":"100%",
            "color":"white",
            "fontSize":"14px",
            "borderCollapse":"collapse"
        }

    )


    return html.Div(

        [

            html.H5("Calendar"),

            html.Div(

                calendar_widget,

                style={
                    "background":"rgba(255,255,255,0.04)",
                    "border":"1px solid rgba(255,255,255,0.08)",
                    "borderRadius":"12px",
                    "padding":"15px",
                    "marginBottom":"15px"
                }

            ),

            dcc.Dropdown(
                options=[
                    {"label":"LOW","value":"LOW"},
                    {"label":"MEDIUM","value":"MEDIUM"},
                    {"label":"HIGH","value":"HIGH"}
                ],
                placeholder="Risk Level"
            ),

            html.Br(),

            dcc.Dropdown(
                options=[
                    {"label":"Credit Card","value":"credit_card"},
                    {"label":"Debit Card","value":"debit_card"},
                    {"label":"PayPal","value":"paypal"},
                    {"label":"Crypto","value":"crypto"}
                ],
                placeholder="Payment Method"
            ),

            html.Br(),

            dcc.Dropdown(
                options=[
                    {"label":"Mobile","value":"mobile"},
                    {"label":"Desktop","value":"desktop"},
                    {"label":"Tablet","value":"tablet"}
                ],
                placeholder="Device Type"
            )

        ],

        style={
            "background":"rgba(255,255,255,0.04)",
            "border":"1px solid rgba(255,255,255,0.08)",
            "padding":"20px",
            "borderRadius":"15px"
        }

    )