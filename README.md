# 🌱 EcoAI

EcoAI is a resource-efficiency analysis application designed to help households, schools, and small businesses understand and reduce their consumption of water, electricity, and heating resources.

The application compares current and previous resource consumption, calculates costs, detects significant increases, estimates potential savings, and provides AI-assisted recommendations.

## 🎯 Project Goal

The goal of EcoAI is to make resource consumption easier to understand and help users identify possible inefficiencies.

Instead of looking only at utility numbers, EcoAI combines consumption data, cost calculations, comparison with previous consumption, and AI-assisted analysis in one interface.

## ✨ Features

- 👤 User type selection:
  - Household
  - School
  - Small business

- 📍 Location selection:
  - City
  - Region

- 💧 Water consumption analysis
- ⚡ Electricity consumption analysis
- 🔥 Heating consumption analysis
- 💰 Resource cost calculation
- 📈 Comparison with previous month
- 🚦 Consumption status detection
- 💸 Cost distribution visualization
- 🎯 Monthly and yearly saving estimation
- 🚨 Detection of significant consumption increases
- 🤖 AI-assisted analysis and recommendations
- 📊 Historical consumption data
- 📥 CSV data export

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Streamlit | Web application interface |
| Pandas | Data processing and tabular data |
| python-dotenv | Secure environment variable loading |
| OpenAI Python SDK | API-compatible AI client |
| OpenRouter | AI API provider |
| Git / GitHub | Version control and project hosting |

## 🏗️ Architecture

EcoAI uses a simple data-processing and analysis pipeline:

```text
User
  │
  ▼
Streamlit Interface
  │
  ▼
Resource Consumption Data
  │
  ├── Water
  ├── Electricity
  └── Heating
  │
  ▼
Calculation Layer
  │
  ├── Resource costs
  ├── Consumption changes
  ├── Total expenses
  └── Potential savings
  │
  ▼
Analysis Layer
  │
  ├── Consumption status
  ├── Anomaly detection
  └── Rule-based recommendations
  │
  ▼
AI Analysis
  │
  └── OpenRouter API
  │
  ▼
Recommendations
  │
  ▼
Streamlit Interface