import streamlit as st
from src.finance import dcf_enterprise_value, financial_ratios

st.set_page_config(page_title="Ghana Financial Research Toolkit", page_icon="📊")
st.title("Ghana Financial Research Toolkit")
st.caption("An educational prototype for transparent financial analysis.")

st.info("Enter your own figures. This tool does not provide live market data or investment advice.")

tab1, tab2 = st.tabs(["Financial ratios", "DCF valuation"])

with tab1:
    st.subheader("Selected financial ratios")
    revenue = st.number_input("Revenue", min_value=0.0, value=1000.0)
    gross_profit = st.number_input("Gross profit", min_value=0.0, value=400.0)
    current_assets = st.number_input("Current assets", min_value=0.0, value=500.0)
    current_liabilities = st.number_input("Current liabilities", min_value=0.0, value=250.0)
    total_debt = st.number_input("Total debt", min_value=0.0, value=300.0)
    total_equity = st.number_input("Total equity", min_value=0.0, value=700.0)
    if st.button("Calculate ratios"):
        ratios = financial_ratios(
            revenue=revenue,
            gross_profit=gross_profit,
            current_assets=current_assets,
            current_liabilities=current_liabilities,
            total_debt=total_debt,
            total_equity=total_equity,
        )
        for name, value in ratios.items():
            st.write(f"**{name}:** {value:.2%}" if name.endswith("margin") else f"**{name}:** {value:.2f}")

with tab2:
    st.subheader("Discounted cash flow")
    st.write("Enter five annual free cash flow estimates.")
    flows = [
        st.number_input(f"Year {i} free cash flow", value=float(100 + 10 * (i - 1)))
        for i in range(1, 6)
    ]
    discount = st.number_input("Discount rate", min_value=0.001, max_value=1.0, value=0.12, step=0.01)
    growth = st.number_input("Terminal growth rate", min_value=0.0, max_value=0.99, value=0.04, step=0.01)
    if st.button("Estimate enterprise value"):
        try:
            result = dcf_enterprise_value(flows, discount, growth)
            st.metric("Estimated enterprise value", f"{result:,.2f}")
        except ValueError as exc:
            st.error(str(exc))
