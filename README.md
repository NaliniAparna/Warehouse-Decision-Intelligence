# Warehouse Decision Intelligence (WDI) Framework

### An AI-Powered, Data-Aware and Human-in-the-Loop Framework for Intelligent Warehouse Planning

## 1. Project Overview

Modern retail warehouses operate under persistent tension between stockout risk, excess holding costs, intermittent product demand and imperfect inventory records. Existing analytical solutions frequently treat demand forecasting, inventory risk assessment and replenishment planning as disconnected tasks, or rely on opaque models that cannot be adequately examined by human planners.

This capstone project designs, implements and evaluates a modular, data-aware **Warehouse Decision Intelligence (WDI) framework** that integrates Machine Learning, optimization, Retrieval-Augmented Generation (RAG) and Agentic AI with Human-in-the-Loop decision-making.

The proposed framework connects historical sales and inventory analysis, weekly demand forecasting, inventory risk classification, constrained replenishment optimization and warehouse Standard Operating Procedure (SOP) retrieval within a coordinated decision-support workflow.

Unlike a fully automated warehouse ordering system, the proposed framework retains human planners as an essential part of the decision-making process. AI-generated forecasts, risk classifications and replenishment recommendations are presented for human examination, validation and approval before any operational action.

The framework aims to improve the consistency, transparency, traceability and usability of warehouse planning decisions while accounting for data limitations and uncertainty.

## 2. Problem Statement

Warehouse planning involves several interconnected challenges:

- Stockouts caused by insufficient inventory availability.
- Excess inventory leading to increased holding costs.
- Intermittent and irregular product demand.
- Incomplete, inconsistent or imperfect inventory records.
- Difficulty connecting forecasting results with replenishment decisions.
- Limited transparency and explainability in automated recommendations.
- Dependence on human planners to validate operational decisions.

The proposed WDI framework addresses these challenges by integrating predictive analytics, optimization, document intelligence and human oversight into a unified decision-support architecture.

## 3. Project Objectives

- Analyze historical sales and inventory data to understand warehouse operations.
- Develop weekly product-level demand forecasting models.
- Identify inventory risks using forecast demand and available stock information.
- Generate constrained replenishment recommendations using mathematical optimization.
- Retrieve relevant warehouse SOP information using Retrieval-Augmented Generation.
- Coordinate analytical tasks through Agentic AI and LangGraph.
- Incorporate Human-in-the-Loop validation into replenishment decision-making.
- Provide transparent and interpretable outputs through an interactive dashboard.

## 4. Proposed WDI Framework and Architecture

The framework consists of seven interconnected components.

### 4.1 Data Ingestion and Preprocessing

- Load historical retail sales and inventory datasets.
- Perform data validation, cleaning and preprocessing.
- Examine missing values, duplicate records and inventory date intervals.
- Construct weekly product-level demand records.
- Generate model-ready forecasting features.

**Purpose:** Establish a consistent analytical foundation while identifying data-quality limitations.

### 4.2 Demand Forecasting – Machine Learning

The forecasting component develops weekly product-level demand predictions.

Models evaluated include:

- Lag-1 Baseline
- Random Forest
- LightGBM
- XGBoost
- Hybrid Random Forest + Lag-1

Performance is evaluated using:

- Mean Absolute Error (MAE)
- Root Mean Squared Error (RMSE)
- Coefficient of Determination (R²)
- Weighted Absolute Percentage Error (WAPE)

**Purpose:** Generate demand estimates that can support inventory planning and replenishment decisions.

### 4.3 Inventory Risk Assessment

The inventory risk component combines available inventory information with forecast demand.

It examines:

- Net stock availability.
- Forecast demand.
- Inventory coverage.
- Lead-time information.
- Estimated shortage quantities.
- Data-quality exceptions.

Products are classified into risk categories, including Critical, High, Medium, Low and other exception categories where applicable.

**Purpose:** Identify products requiring attention and distinguish inventory risks from data-quality issues.

### 4.4 Replenishment Optimization

Google OR-Tools is used to formulate a constrained replenishment optimization problem.

The optimization considers:

- Recommended order quantities.
- Available budget.
- Supply or capacity constraints.
- Maximum order-line constraints.
- Estimated replenishment costs.

The solver generates replenishment recommendations that satisfy the encoded mathematical constraints.

**Purpose:** Support more structured replenishment planning rather than relying exclusively on manual quantity selection.

### 4.5 RAG-Based Warehouse SOP Assistant

A document retrieval component provides access to relevant warehouse operating procedures.

Implementation includes:

- Ten synthetic warehouse SOP documents.
- Document preprocessing and text chunking.
- Sentence Transformers for embedding generation.
- ChromaDB for vector storage.
- Semantic similarity-based retrieval.
- Retrieval of relevant SOP passages in response to user questions.

**Purpose:** Provide warehouse planners with supporting procedural information when reviewing inventory and replenishment decisions.

### 4.6 Agentic AI Orchestration using LangGraph

LangGraph coordinates the analytical workflow through sequential decision-support agents:

1. Forecast Agent
2. Inventory Agent
3. Optimization Agent
4. SOP Agent
5. Decision Summary Agent

The workflow combines outputs from forecasting, inventory assessment, optimization and SOP retrieval into a consolidated decision-support summary.

**Purpose:** Connect individual analytical components into a coordinated warehouse decision workflow.

### 4.7 Human-in-the-Loop Decision and Approval

Human oversight is a central component of the proposed WDI framework.

The system does not treat AI-generated recommendations as automatically executable decisions.

Instead, warehouse planners can:

- Examine demand forecasts.
- Review inventory risk classifications.
- Inspect recommended replenishment quantities.
- Examine estimated replenishment costs.
- Consult relevant SOP passages.
- Approve, reject or retain recommendations as pending.
- Record review comments explaining their decisions.

The Streamlit dashboard demonstrates this process through a Human Review and Approval interface.

**Purpose:** Retain human accountability, support validation of AI recommendations and reduce dependence on unverified automated decisions.

The current implementation stores approval records within the active Streamlit session and does not maintain a permanent audit database.

## 5. Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Data Processing | Pandas, NumPy |
| Data Visualization | Matplotlib, Plotly |
| Machine Learning | Scikit-learn, Random Forest, LightGBM, XGBoost |
| Forecast Evaluation | MAE, RMSE, R², WAPE |
| Optimization | Google OR-Tools |
| Embedding Model | Sentence Transformers |
| Vector Database | ChromaDB |
| Retrieval Architecture | Retrieval-Augmented Generation (RAG) |
| Agentic AI | LangGraph |
| Dashboard | Streamlit |
| Model Serialization | Joblib |
| Development Environment | Google Colab |
| Version Control | Git and GitHub |

## 6. Dataset Description and Source

The project uses two real-world retail datasets obtained from the Mendeley Data repository. Due to their large file sizes, the original CSV files are maintained separately in Google Drive.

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

- [Access Original Sales and Inventory Datasets – Google Drive](https://drive.google.com/drive/folders/1Co9ZuBdVrnRiPceRKaetKmAuy3pkkLJw)
- [Mendeley Data – Original Dataset Repository](https://data.mendeley.com/)

### Working Definitions

**Observed Demand:** Positive sales quantities are treated as the observed-sales signal. They are not necessarily equivalent to unconstrained customer demand because stock availability may affect recorded sales.

**Inventory Coverage:** An inventory record is considered to cover a sale when the sale date falls within its recorded inventory interval. This represents date-level alignment and does not establish proof of stock availability at the exact transaction time.

## 7. Experimental Results

### 7.1 Demand Forecasting Performance

| Model | MAE | RMSE | R² | WAPE |
|---|---:|---:|---:|---:|
| Lag-1 Baseline | 0.8631 | 1.7551 | 0.4390 | 94.16% |
| Random Forest | 0.9755 | 1.6301 | 0.5161 | 106.43% |
| LightGBM | 0.9858 | 1.6300 | 0.5162 | 107.55% |
| XGBoost | 1.0058 | 1.6770 | 0.4878 | 109.73% |
| Hybrid RF + Lag-1 | 0.8169 | 1.6252 | 0.5190 | 89.12% |

The Hybrid RF + Lag-1 experiment achieved the lowest MAE and WAPE among the evaluated approaches. However, the forecasting results indicate that predictive performance remains limited, and forecasts should be interpreted as planning estimates rather than guaranteed demand.

### 7.2 Replenishment Optimization

An example constrained optimization scenario produced:

- Solver status: OPTIMAL.
- Selected product lines: 8.
- Recommended replenishment units: 100.
- Estimated cost units: 4,912.18.
- Budget constraint: 5,000.
- Capacity constraint: 100 units.

The solver's OPTIMAL status applies to the mathematical formulation and constraints used in the experiment.

### 7.3 RAG Retrieval Evaluation

- SOP documents: 10.
- Text chunks: 30.
- Embedding model: `all-MiniLM-L6-v2`.
- Embedding dimension: 384.
- ChromaDB collection: `warehouse_sop_collection`.
- Preliminary evaluation: The expected SOP appeared in the top three retrieved results for all five manually prepared test questions.

This is a preliminary evaluation based on a small test set and does not establish general retrieval accuracy.

## 8. Human-in-the-Loop Decision Support

Human involvement is incorporated into the final decision stage of the framework.

The system follows this general decision cycle:

**Data Analysis → AI Prediction → Risk Assessment → Optimization → SOP Evidence Retrieval → Human Review → Decision**

The AI components provide analytical recommendations and supporting information. The human planner examines these outputs and determines whether the recommendations are suitable for operational use.

This approach emphasizes:

- Human accountability.
- Recommendation transparency.
- Reviewability of analytical outputs.
- Procedural evidence through SOP retrieval.
- Human validation before operational action.

The framework is designed as a decision-support system rather than a fully autonomous purchasing system.

## 9. Streamlit Dashboard

The dashboard provides six major sections:

1. Executive Overview
2. Demand Forecast
3. Inventory Risk
4. Replenishment Optimization
5. SOP Assistant
6. Human Review & Approval

It provides a common interface for examining warehouse indicators, forecasts, inventory risks, optimization results and SOP evidence.

The Human Review and Approval module demonstrates how a warehouse planner can examine AI recommendations and record an approval, rejection or pending decision.

## 10. Repository Structure

```text
warehouse-decision-intelligence/
│
├── app/
│   └── app.py
│
├── notebooks/
│   ├── 01_Warehouse_Data_Exploration_and_Preprocessing.ipynb
│   ├── 02_Inventory_Risk_and_Replenishment_Optimization.ipynb
│   ├── 03_RAG_and_Agentic_AI_Implementation.ipynb
│   └── 04_Warehouse_Streamlit_Dashboard.ipynb
│
├── data/
│   ├── raw/
│   ├── processed/
│   ├── synthetic/
│   └── sop/
│
├── outputs/
│   ├── hybrid_next_week_product_demand_forecast.csv
│   ├── day2_inventory_risk_assessment.csv
│   ├── day2_replenishment_candidates.csv
│   ├── day2_optimized_replenishment.csv
│   └── forecast_metrics.csv
│
├── models/
│   ├── hybrid_forecast_config.json
│   ├── product_code_mapping.json
│   ├── random_forest_weekly_demand_model.joblib
│   └── xgboost_weekly_demand_model.joblib
│
├── vector_db/
│   └── warehouse_sop_db/
│
├── requirements.txt
└── README.md
```

## 11. Installation and Execution

### Prerequisites

- Python 3.x
- Git
- Project dependencies
- Required datasets, model files, outputs and vector database

### Step 1: Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/warehouse-decision-intelligence.git

cd warehouse-decision-intelligence
```

Replace `YOUR_USERNAME` with your GitHub username.

### Step 2: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 3: Configure project files

Download the original sales and inventory datasets from the Google Drive link provided in the
<img width="892" height="597" alt="image" src="https://github.com/user-attachments/assets/be2d22da-2c0f-424a-a2dd-bf0f606f546a" />

