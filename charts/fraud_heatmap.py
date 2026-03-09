import plotly.express as px


def fraud_geo_heatmap(transactions):

    # Ensure country column exists
    if "country" not in transactions.columns:

        # fallback (for demo)
        transactions["country"] = "United States"

    country_risk = (

        transactions
        .groupby("country")
        .size()
        .reset_index(name="transactions")

    )

    fig = px.choropleth(

        country_risk,

        locations="country",
        locationmode="country names",

        color="transactions",

        color_continuous_scale="Reds",

        title="Global Fraud Risk Map"

    )

    fig.update_layout(

        template="plotly_dark",

        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",

        geo=dict(
            showframe=False,
            showcoastlines=False,
            bgcolor="rgba(0,0,0,0)"
        )

    )

    return fig