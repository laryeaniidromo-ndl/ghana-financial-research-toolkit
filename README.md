# Ghana Financial Research Toolkit

A small, open-source starter project for transparent financial analysis and research workflows. It currently includes reusable Python functions for common financial ratios, discounted cash flow (DCF) valuation, and a simple Streamlit interface.

## Why this project?

Financial analysis often involves repeating calculations across company reports and spreadsheets. This toolkit aims to make a few foundational calculations easier to reproduce, inspect, and explain. It is an educational prototype, not investment advice and not a source of verified Ghanaian market data.

## Current features

- Calculate selected profitability, liquidity, and leverage ratios.
- Estimate enterprise value using a basic discounted cash flow model.
- Explore assumptions through a simple Streamlit interface.
- Run automated tests for core calculations.

## Quick start

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
streamlit run app.py
```

## Project structure

```text
ghana-financial-research-toolkit/
├── app.py
├── src/
│   └── finance.py
├── tests/
│   └── test_finance.py
├── requirements.txt
└── README.md
```

## Example

```python
from src.finance import dcf_enterprise_value

value = dcf_enterprise_value(
    free_cash_flows=[100, 110, 120, 130, 140],
    discount_rate=0.12,
    terminal_growth_rate=0.04,
)
print(round(value, 2))
```

## Roadmap

- Add CSV upload and data validation.
- Add clearly sourced Ghana macroeconomic and listed-company datasets.
- Add sensitivity tables for DCF assumptions.
- Add explainable AI-assisted summaries with source references.
- Improve tests, documentation, and error handling.

## Data and limitations

The project does not currently download live market data or connect to an AI model. Users must supply their own figures. Outputs depend on input quality and assumptions. This prototype is for learning and research support only.

## Contributing

Issues, suggestions, and pull requests are welcome. Please include sources for any added financial or market datasets.
