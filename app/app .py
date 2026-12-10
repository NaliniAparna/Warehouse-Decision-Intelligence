
# ============================================================
# WAREHOUSE DECISION INTELLIGENCE SYSTEM
# Streamlit Dashboard - Main Application
# ============================================================

# Import required libraries
import streamlit as st
import pandas as pd
import plotly.express as px
import os
from pathlib import Path

# ------------------------------------------------------------
# 1. PAGE CONFIGURATION
# ------------------------------------------------------------

st.set_page_config(
    page_title="Warehouse Decision Intelligence",
    page_icon="🏭",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ------------------------------------------------------------
# 2. PROJECT PATH CONFIGURATION
# ------------------------------------------------------------

# Identify the project root relative to this app.py file.
# app.py is inside the "app" folder, so parents[1] is the project root.
PROJECT_DIR = str(Path(__file__).resolve().parents[1])

# Define the outputs folder inside the project.
OUTPUT_DIR = os.path.join(PROJECT_DIR, "outputs")

# ------------------------------------------------------------
# 3. LOAD SAVED DATASETS
# ------------------------------------------------------------

@st.cache_data
def load_data():

    # Load previously generated forecasting results
    forecast = pd.read_csv(
        os.path.join(
            OUTPUT_DIR,
            "hybrid_next_week_product_demand_forecast.csv"
        )
    )

    # Load inventory risk assessment results
    inventory = pd.read_csv(
        os.path.join(
            OUTPUT_DIR,
            "day2_inventory_risk_assessment.csv"
        )
    )

    # Load replenishment candidate records
    replenishment = pd.read_csv(
        os.path.join(
            OUTPUT_DIR,
            "day2_replenishment_candidates.csv"
        )
    )

    # Load optimized replenishment recommendations
    optimized = pd.read_csv(
        os.path.join(
            OUTPUT_DIR,
            "day2_optimized_replenishment.csv"
        )
    )

    # Load forecast evaluation metrics
    metrics = pd.read_csv(
        os.path.join(
            OUTPUT_DIR,
            "forecast_metrics.csv"
        )
    )

    return forecast, inventory, replenishment, optimized, metrics


# Load all datasets
try:
    forecast_df, inventory_df, replenishment_df, optimized_df, metrics_df = load_data()
except Exception as error:
    st.error(f"Unable to load project datasets: {error}")
    st.stop()

# ------------------------------------------------------------
# 4. SIDEBAR NAVIGATION
# ------------------------------------------------------------

st.sidebar.title("🏭 Warehouse AI")
st.sidebar.caption("Decision Intelligence Control Tower")

page = st.sidebar.radio(
    "Navigation",
    [
        "Executive Overview",
        "Demand Forecast",
        "Inventory Risk",
        "Replenishment Optimization",
        "SOP Assistant",
        "Human Review & Approval"
    ]
)

st.sidebar.divider()
st.sidebar.info(
    "AI-powered warehouse decision support "
    "with demand forecasting, inventory risk "
    "and replenishment optimization."
)

# ------------------------------------------------------------
# 5. EXECUTIVE OVERVIEW
# ------------------------------------------------------------

if page == "Executive Overview":

    st.title("🏭 Warehouse Decision Intelligence")
    st.subheader("Executive Overview")

    st.write(
        "A centralized dashboard for monitoring demand, "
        "inventory risk and replenishment recommendations."
    )

    # Calculate key warehouse performance indicators
    total_products = forecast_df["Product No"].nunique()

    total_forecast = forecast_df["Forecast Units"].sum()

    critical_count = (
        inventory_df["Risk_Level"] == "CRITICAL"
    ).sum()

    high_count = (
        inventory_df["Risk_Level"] == "HIGH"
    ).sum()

    selected_count = (
        optimized_df["Selected"] == 1
    ).sum()

    order_units = optimized_df[
        "Optimized_Order_Units"
    ].sum()

    order_cost = optimized_df[
        "Estimated_Order_Cost"
    ].sum()

    # Display the first row of KPI cards
    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Products", f"{total_products:,}")
    col2.metric("Forecast Demand", f"{total_forecast:,.0f} Units")
    col3.metric("Critical Products", f"{critical_count}")
    col4.metric("High Risk Products", f"{high_count}")

    st.divider()

    # Display replenishment KPIs
    col5, col6, col7 = st.columns(3)

    col5.metric("Selected Products", f"{selected_count}")
    col6.metric("Optimized Order Units", f"{order_units:,.0f}")
    col7.metric("Estimated Order Cost", f"{order_cost:,.2f}")

    st.divider()

    # Inventory risk distribution
    st.subheader("Inventory Risk Distribution")

    risk_summary = (
        inventory_df["Risk_Level"]
        .value_counts()
        .reset_index()
    )

    risk_summary.columns = ["Risk Level", "Product Count"]

    fig = px.bar(
        risk_summary,
        x="Risk Level",
        y="Product Count",
        color="Risk Level",
        title="Products by Inventory Risk Category",
        text="Product Count"
    )

    st.plotly_chart(fig, use_container_width=True)

    # Display top forecasted products
    st.subheader("Top Forecasted Products")

    top_forecast = forecast_df.nlargest(
        10, "Forecast Units"
    )[
        ["Product No", "Week", "Forecast Units"]
    ]

    st.dataframe(
        top_forecast,
        use_container_width=True,
        hide_index=True
    )

    # Display important project limitations
    st.warning(
        "Decision-support prototype: Forecasts refer to the "
        "historical planning week in the dataset, supplier and "
        "planning assumptions are synthetic, and recommendations "
        "require human review. No purchase orders are created."
    )

# ------------------------------------------------------------
# 6. OTHER DASHBOARD PAGES - TO BE DEVELOPED
# ------------------------------------------------------------

elif page == "Demand Forecast":

    st.title("📈 Demand Forecast Analytics")

    st.write(
        "Analyze predicted product demand and identify "
        "products requiring warehouse planning attention."
    )

    # Calculate total demand and product counts
    total_demand = forecast_df["Forecast Units"].sum()

    positive_products = (
        forecast_df["Forecast Units"] > 0
    ).sum()

    zero_products = (
        forecast_df["Forecast Units"] == 0
    ).sum()

    # Display forecast KPIs
    col1, col2, col3 = st.columns(3)

    col1.metric("Total Forecast Demand", f"{total_demand:,.0f} Units")
    col2.metric("Products with Demand", f"{positive_products:,}")
    col3.metric("Products with Zero Demand", f"{zero_products:,}")

    st.divider()

    # Show forecast planning week
    st.subheader("Forecast Planning Period")

    forecast_week = forecast_df["Week"].iloc[0]

    st.info(
        f"Forecast planning week: {forecast_week}. "
        "This is a historical demonstration forecast, "
        "not a live prediction."
    )

    # Create the top 10 product forecast chart
    st.subheader("Top 10 Products by Forecast Demand")

    top_products = forecast_df.nlargest(
        10, "Forecast Units"
    )

    fig = px.bar(
        top_products,
        x="Product No",
        y="Forecast Units",
        title="Top 10 Products - Predicted Weekly Demand",
        text="Forecast Units"
    )

    fig.update_layout(
        xaxis_title="Product",
        yaxis_title="Forecast Units",
        xaxis_tickangle=-45
    )

    st.plotly_chart(fig, use_container_width=True)

    # Display forecast demand distribution
    st.subheader("Forecast Demand Distribution")

    fig2 = px.histogram(
        forecast_df,
        x="Forecast Units",
        nbins=30,
        title="Distribution of Predicted Demand Across Products"
    )

    st.plotly_chart(fig2, use_container_width=True)

    # Display product-level forecast records
    st.subheader("Product-Level Forecast Details")

    st.dataframe(
        forecast_df[
            ["Product No", "Week", "Forecast Units"]
        ].sort_values(
            "Forecast Units", ascending=False
        ),
        use_container_width=True,
        hide_index=True
    )

    # Explain model performance limitations
    st.warning(
        "Forecast limitation: The historical model comparison "
        "reported a WAPE of approximately 89.12% for the Hybrid "
        "RF + Lag-1 model. Forecasts should be treated as planning "
        "estimates and reviewed before operational decisions."
    )

elif page == "Inventory Risk":

    st.title("⚠️ Inventory Risk Analysis")

    st.write(
        "Monitor warehouse inventory health, identify stockout "
        "risks and prioritize products requiring attention."
    )

    # Calculate inventory risk category counts
    risk_counts = inventory_df["Risk_Level"].value_counts()

    critical = risk_counts.get("CRITICAL", 0)
    high = risk_counts.get("HIGH", 0)
    medium = risk_counts.get("MEDIUM", 0)
    low = risk_counts.get("LOW", 0)

    # Display risk KPIs
    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Critical Risk", critical)
    col2.metric("High Risk", high)
    col3.metric("Medium Risk", medium)
    col4.metric("Low Risk", low)

    st.divider()

    # Create inventory risk distribution chart
    st.subheader("Inventory Risk Distribution")

    risk_summary = (
        inventory_df["Risk_Level"]
        .value_counts()
        .rename_axis("Risk Level")
        .reset_index(name="Product Count")
    )

    fig = px.pie(
        risk_summary,
        names="Risk Level",
        values="Product Count",
        title="Warehouse Products by Risk Category",
        hole=0.4
    )

    st.plotly_chart(fig, use_container_width=True)

    # Allow users to filter products by risk category
    st.subheader("Product-Level Risk Assessment")

    available_risks = sorted(
        inventory_df["Risk_Level"].dropna().unique().tolist()
    )

    selected_risks = st.multiselect(
        "Select Risk Categories",
        options=available_risks,
        default=[
            risk for risk in ["CRITICAL", "HIGH"]
            if risk in available_risks
        ]
    )

    filtered_inventory = inventory_df[
        inventory_df["Risk_Level"].isin(selected_risks)
    ].copy()

    # Select useful columns for the warehouse manager
    display_columns = [
        "Product No",
        "Risk_Level",
        "Net_Stock",
        "Forecast Units",
        "Lead_Time_Days",
        "Stock_Coverage_Days",
        "Estimated_Shortage_Units",
        "Supplier"
    ]

    # Display the filtered inventory records
    st.write(
        f"Products displayed: {len(filtered_inventory)}"
    )

    st.dataframe(
        filtered_inventory[display_columns].sort_values(
            "Estimated_Shortage_Units",
            ascending=False
        ),
        use_container_width=True,
        hide_index=True
    )

    # Highlight data-quality and forecasting limitations
    st.warning(
        "Inventory risk classifications are based on the "
        "available inventory and forecast data. Some supplier "
        "and planning inputs are synthetic. Unknown stock and "
        "data-quality exceptions should be reviewed separately."
    )

elif page == "Replenishment Optimization":

    st.title("📦 Replenishment Optimization")

    st.write(
        "Review optimized replenishment recommendations based on "
        "inventory risk, forecast demand and supplier constraints."
    )

    # Filter products selected by the optimization model
    selected_orders = optimized_df[
        optimized_df["Selected"] == 1
    ].copy()

    # Calculate optimization KPIs
    total_products = len(selected_orders)
    total_units = selected_orders["Optimized_Order_Units"].sum()
    total_cost = selected_orders["Estimated_Order_Cost"].sum()

    # Display key performance indicators
    col1, col2, col3 = st.columns(3)

    col1.metric("Selected Products", f"{total_products:,}")
    col2.metric("Total Order Units", f"{total_units:,.0f}")
    col3.metric("Estimated Order Cost", f"{total_cost:,.2f}")

    st.divider()

    # Plot recommended order quantities
    st.subheader("Recommended Order Quantity by Product")

    fig = px.bar(
        selected_orders.sort_values(
            "Optimized_Order_Units",
            ascending=False
        ),
        x="Product No",
        y="Optimized_Order_Units",
        title="Optimized Replenishment Quantities"
    )

    st.plotly_chart(fig, use_container_width=True)

    # Prepare detailed results table
    st.subheader("Optimization Results")

    display_columns = [
        "Product No",
        "Optimized_Order_Units",
        "Estimated_Order_Cost"
    ]

    # Add optional columns only when they exist
    for column in ["Supplier", "Risk_Level"]:
        if column in selected_orders.columns:
            display_columns.append(column)

    st.dataframe(
        selected_orders[display_columns],
        use_container_width=True,
        hide_index=True
    )

    # Explain the decision-support nature of the results
    st.info(
        "The optimization model recommends order quantities "
        "subject to configured budget and supply constraints."
    )

    st.warning(
        "Supplier and planning assumptions include synthetic data. "
        "Validate recommendations against actual supplier information. "
        "No purchase order is created or submitted by this dashboard."
    )

elif page == "SOP Assistant":

    st.title("🤖 Warehouse SOP Assistant")

    st.write(
        "Ask questions about warehouse operations and retrieve "
        "relevant procedures from the warehouse SOP knowledge base."
    )

    st.warning(
        "The SOP documents in this prototype are synthetic draft "
        "documents created for academic research and testing. "
        "They are not approved company policies."
    )

    # Cache the embedding model and database connection.
    # This avoids repeatedly loading them during Streamlit reruns.
    @st.cache_resource
    def load_sop_resources():

        from sentence_transformers import SentenceTransformer
        import chromadb

        # Load the existing sentence embedding model.
        model = SentenceTransformer(
            "sentence-transformers/all-MiniLM-L6-v2"
        )

        # Connect to the existing persistent SOP database.
        db_path = os.path.join(
            PROJECT_DIR,
            "vector_db",
            "warehouse_sop_db"
        )

        client = chromadb.PersistentClient(path=db_path)

        # Retrieve the existing SOP collection.
        collection = client.get_collection(
            name="warehouse_sop_collection"
        )

        return model, client, collection

    # Input box for warehouse-related questions.
    user_question = st.text_area(
        "Enter your warehouse-related question",
        placeholder="Example: What should we do when a supplier delays delivery?"
    )

    # Search the SOP knowledge base when requested.
    if st.button("Search Warehouse SOPs"):

        if user_question.strip():

            try:
                # Load cached resources.
                embedding_model, client, collection = load_sop_resources()

                # Convert the question into a numerical embedding.
                question_embedding = embedding_model.encode(
                    user_question
                ).tolist()

                # Retrieve the three closest SOP passages.
                results = collection.query(
                    query_embeddings=[question_embedding],
                    n_results=3,
                    include=["documents", "metadatas", "distances"]
                )

                documents = results.get("documents", [[]])[0]
                metadatas = results.get("metadatas", [[]])[0]
                distances = results.get("distances", [[]])[0]

                st.subheader("Retrieved SOP Evidence")

                if documents:

                    # Display each retrieved SOP passage.
                    for i, (document, metadata, distance) in enumerate(
                        zip(documents, metadatas, distances), start=1
                    ):

                        with st.expander(
                            f"Result {i} | "
                            f"{metadata.get('sop_id', 'SOP ID unavailable')}"
                        ):

                            st.write("**Source:**")
                            st.write(
                                metadata.get(
                                    "source",
                                    metadata.get("source_file", "Not available")
                                )
                            )

                            st.write("**Retrieved passage:**")
                            st.write(document)

                            st.write(
                                f"**ChromaDB distance:** {distance:.4f}"
                            )

                    st.success(
                        "SOP retrieval completed successfully. "
                        "Review the retrieved evidence before making a decision."
                    )

                else:
                    st.info("No matching SOP passages were retrieved.")

            except Exception as error:
                st.error("SOP retrieval failed.")
                st.exception(error)

        else:
            st.warning("Please enter a warehouse-related question.")

    else:
        st.info("Enter a question and click Search Warehouse SOPs.")

elif page == "Human Review & Approval":

    st.title("✅ Human Review & Approval")

    st.write(
        "Review AI-generated replenishment recommendations "
        "before making a warehouse purchasing decision."
    )

    st.warning(
        "This is an academic decision-support prototype. "
        "Approval decisions are simulated within the dashboard. "
        "No purchase order or external transaction will be created."
    )

    # Retrieve only products selected by the optimization model
    review_orders = optimized_df[
        optimized_df["Selected"] == 1
    ].copy()

    # Let the warehouse manager select a product
    product_list = review_orders["Product No"].astype(str).tolist()

    selected_product = st.selectbox(
        "Select a product for review",
        options=product_list
    )

    # Get the selected product's recommendation
    selected_record = review_orders[
        review_orders["Product No"].astype(str) == selected_product
    ].iloc[0]

    st.subheader("Recommendation Details")

    col1, col2 = st.columns(2)

    col1.metric(
        "Recommended Order Units",
        f"{selected_record['Optimized_Order_Units']:,.0f}"
    )

    col2.metric(
        "Estimated Order Cost",
        f"{selected_record['Estimated_Order_Cost']:,.2f}"
    )

    # Display the full recommendation details
    st.dataframe(
        selected_record.to_frame("Value"),
        use_container_width=True
    )

    st.divider()

    # Capture the manager's decision
    st.subheader("Manager Decision")

    decision = st.radio(
        "Choose your decision",
        ["Pending Review", "Approved", "Rejected"],
        horizontal=True
    )

    # Capture comments explaining the decision
    review_comments = st.text_area(
        "Review Comments",
        placeholder="Enter the reason for approval or rejection..."
    )

    # Save the decision in the current Streamlit session
    if st.button("Save Review Decision"):

        if "approval_records" not in st.session_state:
            st.session_state["approval_records"] = []

        review_entry = {
            "Product No": selected_product,
            "Recommended Units": selected_record["Optimized_Order_Units"],
            "Estimated Cost": selected_record["Estimated_Order_Cost"],
            "Decision": decision,
            "Comments": review_comments
        }

        # Add the review entry to session history
        st.session_state["approval_records"].append(review_entry)

        st.success(
            f"Review decision saved for product {selected_product}."
        )

    # Display all review decisions recorded in this session
    st.subheader("Review History")

    if (
        "approval_records" in st.session_state
        and st.session_state["approval_records"]
    ):

        approval_df = pd.DataFrame(
            st.session_state["approval_records"]
        )

        st.dataframe(
            approval_df,
            use_container_width=True,
            hide_index=True
        )

    else:
        st.info("No review decisions have been recorded in this session.")

    st.info(
        "This prototype demonstrates human-in-the-loop governance. "
        "Review records are held in the current Streamlit session "
        "and are not stored in a permanent audit database."
    )

# ------------------------------------------------------------
# END OF STREAMLIT APPLICATION
# ------------------------------------------------------------
