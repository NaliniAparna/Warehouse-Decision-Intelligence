# Warehouse Decision Intelligence System

An AI-powered Warehouse Decision Intelligence System integrating Machine Learning (ML), Generative AI, Large Language Models (LLMs), Retrieval-Augmented Generation (RAG), and Agentic AI using LangGraph.

The system provides demand forecasting, inventory risk assessment, replenishment optimization, intelligent warehouse SOP retrieval, and an interactive Streamlit dashboard.

**Technology Stack:** Python, Pandas, Scikit-learn, LightGBM, XGBoost, Sentence Transformers, ChromaDB, LangGraph, OR-Tools, and Streamlit.

---

## Dataset Description and Source

This project uses two real-world retail datasets obtained from the Mendeley Data repository. Due to their large file sizes, the original CSV files are maintained separately in Google Drive rather than being uploaded directly to this GitHub repository.

### Dataset A – Sales

- **File:** `retail_sales_ml_apl.csv`
- **Size:** Approximately 37.3 MB
- **Records:** 125,751 rows and 17 columns
- **Date range:** 1 June 2025 – 24 April 2026
- **Description:** Contains product, store and supplier identifiers, sales type, returns, quantity sold, sales amount, cost of goods sold (COGS), and transaction count.

### Dataset B – Inventory

- **File:** `retail_inventory_ml_apl.csv`
- **Size:** Approximately 95.4 MB
- **Records:** 284,755 rows and 18 columns
- **Date range:** 1 June 2025 onward, including open-ended sentinel dates
- **Description:** Contains product, store and supplier identifiers, inventory start and end dates, stock status, quantity on hand, and stock value/cost fields.

### Dataset Access

The original CSV files are available through the following Google Drive folder:

- [Access Sales Dataset](https://drive.google.com/drive/folders/1Co9ZuBdVrnRiPceRKaetKmAuy3pkkLJw)
- [Access Inventory Dataset](https://drive.google.com/drive/folders/1Co9ZuBdVrnRiPceRKaetKmAuy3pkkLJw)
- **Original Dataset Source:** [Mendeley Data](https://data.mendeley.com/)

*Note: Both datasets are maintained in the same Google Drive folder because of their large file sizes.*

---

## Working Definitions

### Observed Demand

Positive sales quantities are treated as the observed-sales signal. They are not necessarily equivalent to unconstrained customer demand because stock availability may affect recorded sales.

### Inventory Coverage

An inventory record is considered to cover a sale when the sale date falls within its recorded inventory interval. This represents date-level alignment and does not establish proof of stock availability at the exact transaction time.

---

## Data Usage

The original datasets are used for:

- Data exploration and preprocessing.
- Weekly demand construction.
- Demand forecasting.
- Inventory risk assessment.
- Replenishment optimization.

Processed datasets and model outputs are maintained separately in the project repository.

---

## Project Scope

The system demonstrates how Machine Learning, RAG, and Agentic AI can support warehouse planning and inventory decision-making through an integrated decision-support workflow.

