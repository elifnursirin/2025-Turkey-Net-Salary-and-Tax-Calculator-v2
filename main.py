import streamlit as st
import pandas as pd
import plotly.express as px


# 1. Comprehensive 2025 Calculation Engine
def calculate_payroll_details(gross):
    """Calculates all payroll components based on 2025 regulations."""
    ss_deduction = gross * 0.14
    unemployment_deduction = gross * 0.01
    taxable_base = gross - (ss_deduction + unemployment_deduction)

    # 2025 Brackets (Full 5-tier logic)
    annual_base = taxable_base * 12
    if annual_base <= 158000:
        annual_tax = annual_base * 0.15
    elif annual_base <= 330000:
        annual_tax = 23700 + (annual_base - 158000) * 0.20
    elif annual_base <= 800000:
        annual_tax = 58100 + (annual_base - 330000) * 0.27
    elif annual_base <= 4300000:
        annual_tax = 185000 + (annual_base - 800000) * 0.35
    else:
        annual_tax = 1410000 + (annual_base - 4300000) * 0.40

    monthly_income_tax = annual_tax / 12
    stamp_tax = gross * 0.00759

    # Exemptions
    gv_exemption = 2550.32
    dv_exemption = 151.82

    total_deductions = ss_deduction + unemployment_deduction + monthly_income_tax + stamp_tax
    net_salary = gross - total_deductions + gv_exemption + dv_exemption

    return {
        "Gross Salary": gross,
        "SS Deduction (14%)": ss_deduction,
        "Unemployment (1%)": unemployment_deduction,
        "Income Tax": monthly_income_tax,
        "Stamp Tax": stamp_tax,
        "Exemptions Total": gv_exemption + dv_exemption,
        "Net Salary": net_salary,
        "Total Deductions": total_deductions,
        "Company Cost": gross * 1.225
    }


# 2. Page Configuration
st.set_page_config(page_title="2025 Payroll Insights", layout="wide")
st.title("📊 2025 Payroll Intelligence Dashboard")

# 3. Sidebar - Enhanced Input (Slider + Number Box)
st.sidebar.header("Salary Settings")
input_gross = st.sidebar.number_input("Enter Monthly Gross Salary (TL)", min_value=20000, max_value=500000, value=50000,
                                      step=500)
st.sidebar.caption("Or use the slider below:")
monthly_gross = st.sidebar.slider("", 20000, 500000, int(input_gross))

# Calculate Data
data = calculate_payroll_details(monthly_gross)

# 4. Top Metrics
m1, m2, m3, m4 = st.columns(4)
m1.metric("Net Salary", f"{data['Net Salary']:,.2f} TL")
m2.metric("Total Deductions", f"{data['Total Deductions']:,.2f} TL", delta_color="inverse")
m3.metric("Company Cost", f"{data['Company Cost']:,.2f} TL")
m4.metric("Tax Efficiency", f"{round((data['Net Salary'] / data['Gross Salary']) * 100, 1)}%")

st.markdown("---")

# 5. Middle Section: Chart and Quick Reference Table
col_left, col_right = st.columns([2, 1])

with col_left:
    st.subheader("Salary Breakdown Analysis")
    plot_df = pd.DataFrame({
        "Component": ["Net Salary", "Social Security", "Income Tax", "Stamp Tax"],
        "Amount": [data["Net Salary"], data["SS Deduction (14%)"] + data["Unemployment (1%)"], data["Income Tax"],
                   data["Stamp Tax"]]
    })
    fig = px.bar(plot_df, x="Component", y="Amount", color="Component", text_auto='.2s')
    st.plotly_chart(fig, use_container_width=True)

with col_right:
    st.subheader("Quick Benchmarks")
    benchmarks = [40000, 60000, 80000, 100000, 150000]
    bench_list = []
    for b in benchmarks:
        res = calculate_payroll_details(b)
        bench_list.append({"Gross": b, "Net": res["Net Salary"]})
    st.table(pd.DataFrame(bench_list))

# 6. Bottom Section: Detailed Payroll Table
st.subheader("📋 Detailed Monthly Payroll Report")
payroll_df = pd.DataFrame({
    "Description": data.keys(),
    "Amount (TL)": [f"{v:,.2f}" for v in data.values()]
})
st.dataframe(payroll_df, use_container_width=True)

st.info("💡 Note: Calculations are based on 2025 projected tax brackets and social security laws in Turkey.")
