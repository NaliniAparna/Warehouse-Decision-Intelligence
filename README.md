# 🏭 Warehouse Decision Intelligence System

### AI-Powered Warehouse Management using Machine Learning, Generative AI, RAG and Agentic AI

## 1. Project Overview

The **Warehouse Decision Intelligence System (WDIS)** is an AI-powered decision-support solution designed to improve warehouse planning, inventory management and replenishment decisions.

The project integrates Machine Learning (ML), Generative AI, Large Language Models (LLMs), Retrieval-Augmented Generation (RAG), and Agentic AI to create an intelligent workflow for warehouse operations.

The system analyzes historical sales and inventory data, forecasts product demand, identifies inventory risks, generates replenishment recommendations, and retrieves relevant warehouse Standard Operating Procedures (SOPs).

An interactive Streamlit dashboard brings these capabilities together, allowing users to monitor warehouse performance, explore recommendations, retrieve SOP information and review AI-generated decisions.

## 2. Project Objectives

- Analyze historical retail sales and inventory data.
- Forecast weekly product demand using Machine Learning.
- Identify critical, high-risk and low-stock inventory conditions.
- Optimize replenishment quantities subject to budget and supply constraints.
- Implement a RAG-based warehouse SOP knowledge assistant.
- Use Agentic AI and LangGraph to coordinate multiple decision-support tasks.
- Develop an interactive dashboard for warehouse monitoring and human review.

## 3. System Architecture and Workflow

The system follows an integrated workflow consisting of the following components:

**1. Data Ingestion and Preprocessing**
- Load sales and inventory datasets.
- Perform data cleaning, validation and transformation.
- Construct weekly product-level demand records.
- Generate model-ready features.

**2. Demand Forecasting – Machine Learning**
- Develop a baseline demand forecasting model.
- Train and evaluate Random Forest, LightGBM and XGBoost models.
- Experiment with a Hybrid Random Forest and Lag-1 forecasting approach.
- Evaluate performance using MAE, RMSE, R² and WAPE.
- Generate weekly product demand forecasts.

**3. Inventory Risk Assessment**
- Analyze stock availability and forecast demand.
- Calculate inventory coverage and estimated shortages.
- Classify inventory records according to risk levels.
- Identify products requiring replenishment attention.

**4. Replenishment Optimization**
- Use Google OR-Tools to formulate a constrained replenishment optimization problem.
- Consider budget, capacity and order-line constraints.
- Generate recommended replenishment quantities.
- Evaluate optimization results.

**5. RAG-Based Warehouse SOP Assistant**
- Process 10 warehouse SOP documents.
- Split documents into smaller text chunks.
- Generate embeddings using Sentence Transformers.
- Store and retrieve document embeddings using ChromaDB.
- Retrieve relevant SOP passages based on user questions.

**6. Agentic AI using LangGraph**
- Coordinate warehouse decision-support tasks through a sequential agent workflow.
- Integrate forecasting, inventory analysis, optimization and SOP retrieval.
- Generate a consolidated decision summary.

**7. Streamlit Dashboard and Human Review**
- Present warehouse KPIs and forecasting results.
- Visualize inventory risk and replenishment recommendations.
- Provide an interactive SOP assistant.
- Support human review and simulated approval of recommendations.

## 4. Technology Stack and Tools Used

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Data Processing | Pandas, NumPy |
| Data Visualization | Matplotlib, Plotly |
| Machine Learning | Scikit-learn, Random Forest, LightGBM, XGBoost |
| Forecast Evaluation | MAE, RMSE, R², WAPE |
| Optimization | Google OR-Tools |
| Generative AI | LLM-based application concepts |
| Embedding Model | Sentence Transformers |
| Vector Database | ChromaDB |
| Retrieval-Augmented Generation | RAG |
| Agentic AI | LangGraph |
| Dashboard | Streamlit |
| Model Storage | Joblib |
| Development Environment | Google Colab |
| Version Control | Git and GitHub |

## 5. Dataset Description

The project uses two real-world retail datasets obtained from the Mendeley Data repository.

Due to their large file sizes, the original datasets are maintained in Google Drive rather than being directly uploaded to GitHub.

### Dataset A – Sales

- **File:** `retail_sales_ml_apl.csv`
- **Size:** Approximately 37.3 MB
- **Records:** 125,751 rows and 17 columns
- **Date range:** 1 June 2025 – 24 April 2026
- **Description:** Product, store and supplier identifiers, sales type, returns, quantity sold, sales amount, cost of goods sold (COGS), and transaction count.

### Dataset B – Inventory

- **File:** `retail_inventory_ml_apl.csv`
- **Size:** Approximately 95.4 MB
- **Records:** 284,755 rows and 18 columns
- **Date range:** 1 June 2025 onward, including open-ended sentinel dates
- **Description:** Product, store and supplier identifiers, inventory start and end dates, stock status, quantity on hand, and stock value/cost fields.

### Dataset Access

- [Access Original Sales and Inventory Datasets – Google Drive](https://drive.google.com/drive/folders/1Co9ZuBdVrnRiPceRKaetKmAuy3pkkLJw)
- [Mendeley Data – Original Dataset Repository](https://data.mendeley.com/)

### Working Definitions

**Observed Demand:** Positive sales quantities are treated as the observed-sales signal. They are not necessarily equivalent to unconstrained customer demand because stock availability may affect recorded sales.

**Inventory Coverage:** An inventory record is considered to cover a sale when the sale date falls within its recorded inventory interval. This represents date-level alignment and does not establish proof of stock availability at the exact transaction time.

## 6. Model Performance and Results

The project evaluates multiple Machine Learning approaches for weekly demand forecasting.

| Model | MAE | RMSE | R² | WAPE |
|---|---:|---:|---:|---:|
| Lag-1 Baseline | 0.8631 | 1.7551 | 0.4390 | 94.16% |
| Random Forest | 0.9755 | 1.6301 | 0.5161 | 106.43% |
| LightGBM | 0.9858 | 1.6300 | 0.5162 | 107.55% |
| XGBoost | 1.0058 | 1.6770 | 0.4878 | 109.73% |
| Hybrid RF + Lag-1 | 0.8169 | 1.6252 | 0.5190 | 89.12% |

The Hybrid Random Forest and Lag-1 experiment achieved the lowest MAE and WAPE among the evaluated approaches. Forecast performance remains limited and the predictions should be interpreted as planning estimates.

### Replenishment Optimization

The optimization component demonstrates constrained replenishment planning using Google OR-Tools.

An example constrained scenario produced:
- Solver status: OPTIMAL
- Selected product lines: 8
- Recommended replenishment units: 100
- Estimated cost units: 4,912.18
- Budget constraint: 5,000
- Capacity constraint: 100 units

The solver status applies to the mathematical formulation and constraints used in the experiment.

### RAG Evaluation

- 10 synthetic warehouse SOP documents.
- 30 text chunks.
- Sentence Transformers embedding model: `all-MiniLM-L6-v2`.
- Embedding dimension: 384.
- ChromaDB collection: `warehouse_sop_collection`.
- Preliminary retrieval evaluation: expected SOP appeared in the top three results for all five manually prepared test questions.

This is a preliminary evaluation on a small test set, not a general performance guarantee.

## 7. Agentic AI Workflow

The project uses LangGraph to coordinate a sequential workflow involving the following agents:

1. Forecast Agent
2. Inventory Agent
3. Optimization Agent
4. SOP Agent
5. Decision Summary Agent

The workflow combines demand forecasting, inventory risk analysis, replenishment recommendations and SOP evidence retrieval into a consolidated warehouse decision-support process.

## 8. Streamlit Dashboard

The interactive dashboard provides six major sections:

- Executive Overview
- Demand Forecast
- Inventory Risk
- Replenishment Optimization
- SOP Assistant
- Human Review & Approval

The dashboard demonstrates how warehouse managers can explore AI-generated insights and review recommendations before operational decisions.

## 9. Repository Structure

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
│       └── 10 warehouse SOP documents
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

## 10. Installation and Execution

### Prerequisites

- Python 3.x
- Git
- Required project dependencies
- Project datasets and supporting files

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

### Step 3: Configure project data

Download the original datasets from the Google Drive link provided above and place them in the expected data locations.

Ensure that the processed datasets, model files, output CSV files and ChromaDB database are available in their expected project directories.

### Step 4: Run the Streamlit application

```bash
streamlit run app/app.py
```

The dashboard will open in a browser at the local Streamlit address.

**Note:** The application expects the five output CSV files under the `outputs/` directory and the existing SOP vector database under `vector_db/warehouse_sop_db/`.

## 11. Limitations and Future Enhancements

### Current Limitations

- Demand forecasts are planning estimates and have limited predictive accuracy.
- Historical sales may be affected by stock availability.
- Supplier and planning parameters include synthetic assumptions.
- SOP documents are synthetic academic drafts and are not approved company policies.
- RAG evaluation uses a small manually prepared question set.
- Human review decisions are stored only within the current Streamlit session.
- The prototype does not create or submit actual purchase orders.
- The Streamlit application is a prototype and requires a separate hosting setup for permanent deployment.

### Future Enhancements

- Improve demand forecasting through additional features and model evaluation.
- Expand RAG evaluation with a larger question-answer test set.
- Integrate verified supplier and warehouse information.
- Implement persistent human approval and audit logging.
- Deploy the application using a production hosting environment.
- Explore more advanced Agentic AI workflows.

## 12. Project Significance

This project demonstrates the integration of traditional Machine Learning, Generative AI, Retrieval-Augmented Generation, Agentic AI and optimization techniques in a practical warehouse decision-support application.

It provides an end-to-end academic prototype covering data processing, predictive modelling, optimization, intelligent document retrieval, agent orchestration and dashboard development.

---

**Project Domain:** Artificial Intelligence | Data Science | Supply Chain Analytics | Warehouse Management

**Developed as part of:** M.Tech Data Science Capstone Project
