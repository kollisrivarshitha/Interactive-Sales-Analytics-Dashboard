
import pandas as pd
import plotly.express as px

from pathlib import Path

from dash import (
    Dash,
    dcc,
    html,
    Input,
    Output,
    State,
    dash_table
)

from utils.data_processing import load_data, clean_data


# ==========================================
# 1. LOAD AND PREPARE DATA
# ==========================================

BASE_DIR = Path(__file__).resolve().parent

ASSETS_DIR = BASE_DIR / "assets"

df = load_data()
df = clean_data(df)

df["Date"] = pd.to_datetime(df["Date"])

MIN_DATE = df["Date"].min().date()
MAX_DATE = df["Date"].max().date()


# ==========================================
# 2. INITIALIZE DASH APPLICATION
# ==========================================

app = Dash(
    __name__,
    assets_folder=str(ASSETS_DIR)
)

app.title = "Sales Analytics Dashboard"


# ==========================================
# 3. KPI CARD COMPONENT
# ==========================================

def create_kpi_card(title, value, description):

    return html.Div(
        [
            html.P(title, className="kpi-title"),

            html.H2(value, className="kpi-value"),

            html.P(description, className="kpi-description")
        ],
        className="kpi-card"
    )


# ==========================================
# 4. FILTER DATA FUNCTION
# ==========================================

def get_filtered_data(
    selected_region,
    selected_category,
    start_date,
    end_date
):

    filtered_df = df.copy()

    if selected_region:
        filtered_df = filtered_df[
            filtered_df["Region"] == selected_region
        ]

    if selected_category:
        filtered_df = filtered_df[
            filtered_df["Category"] == selected_category
        ]

    if start_date:
        filtered_df = filtered_df[
            filtered_df["Date"] >= pd.to_datetime(start_date)
        ]

    if end_date:
        filtered_df = filtered_df[
            filtered_df["Date"] <
            (
                pd.to_datetime(end_date)
                + pd.Timedelta(days=1)
            )
        ]

    return filtered_df


# ==========================================
# 5. EMPTY CHART FUNCTION
# ==========================================

def empty_chart(title):

    fig = px.scatter(
        title=title
    )

    fig.add_annotation(
        text="No data available for selected filters",
        x=0.5,
        y=0.5,
        xref="paper",
        yref="paper",
        showarrow=False,
        font=dict(size=16, color="#64748b")
    )

    fig.update_layout(
        template="plotly_white",
        xaxis=dict(visible=False),
        yaxis=dict(visible=False)
    )

    return fig


# ==========================================
# 6. DASHBOARD LAYOUT
# ==========================================

app.layout = html.Div(

    [

        # HEADER
        html.Div(
            [

                html.Div(
                    [

                        html.H1(
                            "Sales Analytics Dashboard",
                            className="main-title"
                        ),

                        html.P(
                            "Monitor sales, revenue and business performance",
                            className="subtitle"
                        )

                    ]
                ),

                html.Div(
                    "BUSINESS INTELLIGENCE",
                    className="header-tag"
                )

            ],
            className="header"
        ),


        # FILTER SECTION
        html.Div(
            [

                html.Div(
                    [

                        html.Label("Select Region"),

                        dcc.Dropdown(
                            id="region-filter",

                            options=[
                                {
                                    "label": region,
                                    "value": region
                                }
                                for region in sorted(
                                    df["Region"].unique()
                                )
                            ],

                            value=None,
                            placeholder="All Regions",
                            clearable=True

                        )

                    ],
                    className="filter-item"
                ),


                html.Div(
                    [

                        html.Label("Select Category"),

                        dcc.Dropdown(
                            id="category-filter",

                            options=[
                                {
                                    "label": category,
                                    "value": category
                                }
                                for category in sorted(
                                    df["Category"].unique()
                                )
                            ],

                            value=None,
                            placeholder="All Categories",
                            clearable=True

                        )

                    ],
                    className="filter-item"
                ),


                html.Div(
                    [

                        html.Label("Select Date Range"),

                        dcc.DatePickerRange(

                            id="date-filter",

                            start_date=MIN_DATE,

                            end_date=MAX_DATE,

                            min_date_allowed=MIN_DATE,

                            max_date_allowed=MAX_DATE,

                            display_format="DD MMM YYYY"

                        )

                    ],
                    className="filter-item date-filter"
                )

            ],
            className="filter-container"
        ),


        # KPI CARDS
        html.Div(
            id="kpi-container",
            className="kpi-container"
        ),


        # FIRST CHART ROW
        html.Div(
            [

                html.Div(
                    [
                        dcc.Graph(
                            id="monthly-chart"
                        )
                    ],
                    className="chart-card"
                ),

                html.Div(
                    [
                        dcc.Graph(
                            id="category-chart"
                        )
                    ],
                    className="chart-card"
                )

            ],
            className="chart-row"
        ),


        # SECOND CHART ROW
        html.Div(
            [

                html.Div(
                    [
                        dcc.Graph(
                            id="region-chart"
                        )
                    ],
                    className="chart-card"
                )

            ],
            className="chart-row"
        ),


        # TOP PRODUCTS TABLE
        html.Div(
            [

                html.H3(
                    "Top 10 Products by Revenue",
                    className="section-title"
                ),

                dash_table.DataTable(

                    id="product-table",

                    columns=[

                        {
                            "name": "Product",
                            "id": "Product"
                        },

                        {
                            "name": "Revenue (₹)",
                            "id": "Revenue",
                            "type": "numeric",
                            "format": dash_table.Format.Format(
                                precision=2,
                                scheme=dash_table.Format.Scheme.fixed
                            )
                        },

                        {
                            "name": "Quantity Sold",
                            "id": "Quantity_Sold"
                        },

                        {
                            "name": "Profit (₹)",
                            "id": "Profit",
                            "type": "numeric",
                            "format": dash_table.Format.Format(
                                precision=2,
                                scheme=dash_table.Format.Scheme.fixed
                            )
                        }

                    ],

                    data=[],

                    page_size=10,

                    style_table={
                        "overflowX": "auto"
                    },

                    style_header={
                        "backgroundColor": "#eaf1fb",
                        "fontWeight": "bold",
                        "color": "#172554",
                        "padding": "14px"
                    },

                    style_cell={
                        "textAlign": "left",
                        "padding": "12px",
                        "fontFamily": "Arial",
                        "fontSize": "14px",
                        "whiteSpace": "normal"
                    },

                    style_data={
                        "backgroundColor": "#ffffff",
                        "color": "#334155"
                    },

                    style_data_conditional=[
                        {
                            "if": {
                                "row_index": "odd"
                            },
                            "backgroundColor": "#f8fafc"
                        }
                    ]

                )

            ],
            className="table-card"
        ),


        # DOWNLOAD SECTION
        html.Div(
            [

                html.Button(
                    "Download Filtered Sales CSV",
                    id="download-button",
                    className="download-button"
                ),

                dcc.Download(
                    id="download-sales"
                )

            ],
            className="download-container"
        ),


        # FOOTER
        html.Div(
            "Interactive Sales Analytics Dashboard | Built with Python, Pandas and Plotly Dash",
            className="footer"
        )

    ],

    className="dashboard-container"

)


# ==========================================
# 7. DASHBOARD UPDATE CALLBACK
# ==========================================

@app.callback(

    [

        Output("kpi-container", "children"),

        Output("monthly-chart", "figure"),

        Output("category-chart", "figure"),

        Output("region-chart", "figure"),

        Output("product-table", "data")

    ],

    [

        Input("region-filter", "value"),

        Input("category-filter", "value"),

        Input("date-filter", "start_date"),

        Input("date-filter", "end_date")

    ]

)


def update_dashboard(
    selected_region,
    selected_category,
    start_date,
    end_date
):

    filtered_df = get_filtered_data(
        selected_region,
        selected_category,
        start_date,
        end_date
    )


    # ======================================
    # KPI CALCULATIONS
    # ======================================

    total_revenue = filtered_df["Sales"].sum()

    total_profit = filtered_df["Profit"].sum()

    total_orders = filtered_df["Order_ID"].nunique()

    total_customers = filtered_df["Customer_ID"].nunique()

    profit_margin = (
        (total_profit / total_revenue) * 100
        if total_revenue > 0 else 0
    )


    kpi_cards = [

        create_kpi_card(
            "Total Revenue",
            f"₹{total_revenue:,.0f}",
            "Revenue after discounts"
        ),

        create_kpi_card(
            "Total Profit",
            f"₹{total_profit:,.0f}",
            "Revenue minus cost"
        ),

        create_kpi_card(
            "Total Orders",
            f"{total_orders:,}",
            "Number of transactions"
        ),

        create_kpi_card(
            "Total Customers",
            f"{total_customers:,}",
            "Unique customers"
        ),

        create_kpi_card(
            "Profit Margin",
            f"{profit_margin:.2f}%",
            "Profit as a percentage of revenue"
        )

    ]


    # ======================================
    # MONTHLY REVENUE CHART
    # ======================================

    if filtered_df.empty:

        monthly_fig = empty_chart(
            "Monthly Revenue Trend"
        )

    else:

        monthly_data = filtered_df.copy()

        monthly_data["Month"] = (
            monthly_data["Date"]
            .dt.to_period("M")
            .astype(str)
        )

        monthly_data = monthly_data.groupby(
            "Month"
        )["Sales"].sum().reset_index()

        monthly_fig = px.line(

            monthly_data,

            x="Month",

            y="Sales",

            markers=True,

            title="Monthly Revenue Trend",

            labels={
                "Month": "Month",
                "Sales": "Revenue (₹)"
            }

        )

        monthly_fig.update_traces(
            line=dict(
                color="#4f46e5",
                width=3
            ),
            marker=dict(size=8)
        )

        monthly_fig.update_layout(
            template="plotly_white",
            hovermode="x unified",
            margin=dict(
                l=35,
                r=25,
                t=65,
                b=35
            )
        )


    # ======================================
    # CATEGORY REVENUE CHART
    # ======================================

    if filtered_df.empty:

        category_fig = empty_chart(
            "Revenue by Product Category"
        )

    else:

        category_data = filtered_df.groupby(
            "Category"
        )["Sales"].sum().reset_index()

        category_data = category_data.sort_values(
            "Sales",
            ascending=False
        )

        category_fig = px.bar(

            category_data,

            x="Category",

            y="Sales",

            color="Category",

            title="Revenue by Product Category",

            labels={
                "Sales": "Revenue (₹)"
            }

        )

        category_fig.update_layout(
            template="plotly_white",
            showlegend=False,
            margin=dict(
                l=35,
                r=25,
                t=65,
                b=35
            )
        )


    # ======================================
    # REGIONAL SALES CHART
    # ======================================

    if filtered_df.empty:

        region_fig = empty_chart(
            "Regional Sales Distribution"
        )

    else:

        region_data = filtered_df.groupby(
            "Region"
        )["Sales"].sum().reset_index()

        region_fig = px.pie(

            region_data,

            names="Region",

            values="Sales",

            hole=0.45,

            title="Regional Sales Distribution"

        )

        region_fig.update_traces(
            textposition="inside",
            textinfo="percent"
        )

        region_fig.update_layout(
            template="plotly_white",
            margin=dict(
                l=35,
                r=25,
                t=65,
                b=35
            )
        )


    # ======================================
    # TOP 10 PRODUCTS TABLE
    # ======================================

    product_data = filtered_df.groupby(
        "Product"
    ).agg(

        Revenue=("Sales", "sum"),

        Quantity_Sold=("Quantity", "sum"),

        Profit=("Profit", "sum")

    ).reset_index()

    product_data = product_data.sort_values(
        "Revenue",
        ascending=False
    ).head(10)

    product_data = product_data.round(2)

    table_records = product_data.to_dict(
        "records"
    )


    return (

        kpi_cards,

        monthly_fig,

        category_fig,

        region_fig,

        table_records

    )


# ==========================================
# 8. DOWNLOAD FILTERED SALES DATA
# ==========================================

@app.callback(

    Output(
        "download-sales",
        "data"
    ),

    Input(
        "download-button",
        "n_clicks"
    ),

    [

        State("region-filter", "value"),

        State("category-filter", "value"),

        State("date-filter", "start_date"),

        State("date-filter", "end_date")

    ],

    prevent_initial_call=True

)


def download_filtered_sales(
    n_clicks,
    selected_region,
    selected_category,
    start_date,
    end_date
):

    filtered_df = get_filtered_data(

        selected_region,

        selected_category,

        start_date,

        end_date

    )

    return dcc.send_data_frame(

        filtered_df.to_csv,

        "filtered_sales_data.csv",

        index=False

    )


# ==========================================
# 9. RUN APPLICATION
# ==========================================

if __name__ == "__main__":

    print("Starting Advanced Sales Analytics Dashboard...")

    print(f"Assets folder: {ASSETS_DIR}")

    print(f"CSS file exists: {(ASSETS_DIR / 'style.css').exists()}")

    app.run(
        debug=True,
        port=8050
    )
