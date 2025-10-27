# 💰 Financial Forecasting Tool

A comprehensive financial modeling and budgeting tool to analyze investment opportunities, calculate monthly cash flows, payback periods, break-even points, and earnings over time with interactive visualizations.

## 🎯 Purpose

This tool helps you make informed financial decisions by comparing different investment scenarios:
- **Car Purchase** - Finance a car with flexible down payment and loan terms
- **Beach House Investment** - Analyze rental property ROI with seasonal income
- **Combined Scenarios** - See how multiple investments interact
- **Baseline Comparison** - Compare against no investment scenario

## ✨ Features

- **Flexible Financing Options**
  - Adjustable down payments for car and beach house
  - Customizable loan terms and interest rates
  - Amortization schedules with early payoff capability
  - Interest minimization strategies

- **Comprehensive Financial Modeling**
  - Month-by-month cash flow projections (60 months)
  - Net worth trajectory tracking
  - Savings balance monitoring
  - Income variability modeling (salary + business income)
  - Variable expense tracking

- **Investment Analysis**
  - ROI calculations
  - Payback period analysis
  - Break-even point identification
  - Internal Rate of Return (IRR)
  - Sensitivity analysis (optimistic/pessimistic scenarios)

- **Interactive Visualizations**
  - Net worth comparison across scenarios
  - Cash flow trends
  - Loan amortization schedules
  - Income vs expense breakdowns
  - Beach house cumulative returns
  - Detailed comparison tables

## 🚀 Quick Start

### Installation

1. **Clone or navigate to the repository:**
```bash
cd proyectforcaster
```

2. **Install dependencies:**
```bash
pip install -r requirements.txt
```

### Running the Analysis

```bash
python main.py
```

The tool will:
1. Display your current configuration
2. Run financial projections for all scenarios
3. Generate a summary report in the console
4. Optionally run sensitivity analysis
5. Create an interactive HTML dashboard
6. Automatically open the dashboard in your browser

## ⚙️ Configuration

All assumptions are stored in `config.py`. Key settings include:

### Personal Finances
- **Savings**: `SAVINGS_USD` - Current savings in USD
- **Salary**: `MONTHLY_SALARY_PEN` - Fixed monthly salary in PEN
- **Business Income**: `BUSINESS_INCOME_MIN_PEN`, `BUSINESS_INCOME_MAX_PEN` - Variable business income range
- **Expenses**: `BASE_EXPENSES` - Monthly base expenses
- **Variable Expenses**: `VARIABLE_MONTHLY_EXPENSES` - Extra expenses in specific months

### Car Purchase Configuration
```python
CAR_CONFIG = {
    'purchase_price_usd': 13500,      # Total car price
    'down_payment_usd': 6000,         # Initial payment from savings
    'annual_interest_rate': 0.12,     # 12% annual interest
    'loan_term_years': 8,             # Loan duration
    'extra_monthly_payment_pen': 0,   # Extra payment to reduce interest
}
```

### Beach House Investment Configuration
```python
BEACH_HOUSE_CONFIG = {
    'total_cost_pen': 100000,              # Construction cost
    'down_payment_percentage': 0.30,       # 30% down payment
    'annual_interest_rate': 0.085,         # 8.5% annual interest
    'loan_term_years': 10,                 # Loan duration
    'rental_income_avg_pen': 17500,        # Average summer income
    'extra_monthly_payment_pen': 0,        # Extra payment to reduce interest
}
```

### Modifying Assumptions

1. Open `config.py` in any text editor
2. Adjust values as needed
3. Save and re-run `python main.py`

## 📊 Understanding the Output

### Console Report

The console displays:
- **Executive Summary**: Final net worth comparison across scenarios
- **Car Loan Analysis**: Total interest, payoff time
- **Beach House Analysis**: ROI, payback period, IRR
- **Cash Flow Analysis**: Average monthly surplus, minimum savings
- **Recommendations**: Best scenario and risk warnings

### Interactive Dashboard

The HTML dashboard includes:
- **Key Metrics Cards**: Quick overview of each scenario
- **Net Worth Trajectory**: Line chart comparing all scenarios
- **Cash Flow Comparison**: Monthly net cash flow trends
- **Savings Trajectory**: How your savings evolve over time
- **Income vs Expenses**: Stacked bar charts showing breakdowns
- **Loan Amortization**: Principal vs interest over time
- **Beach House ROI**: Cumulative returns and break-even analysis
- **Comparison Table**: Detailed side-by-side metrics

## 💡 Example Scenarios

### Scenario 1: Car Only
- Purchase car with partial financing
- Monitor impact on monthly cash flow
- Calculate total interest paid
- See payoff timeline

### Scenario 2: Beach House Only
- Invest in rental property
- Track seasonal income from summer rentals
- Calculate ROI and payback period
- Monitor loan balance reduction

### Scenario 3: Both Investments
- Combine car purchase and beach house
- Analyze cash flow with multiple obligations
- Identify potential liquidity risks
- Optimize for highest net worth

### Scenario 4: Baseline (No Investments)
- Keep money in savings
- Use as comparison baseline
- See opportunity cost of not investing

## 🔬 Sensitivity Analysis

The tool includes sensitivity analysis to test:
- **Optimistic Scenario**: High business income, maximum rental income
- **Average Scenario**: Expected typical performance
- **Pessimistic Scenario**: Low business income, minimum rental income

This shows the range of possible outcomes and helps assess risk.

## 📈 Key Financial Metrics Explained

- **Net Worth**: Total assets (savings + property value) minus liabilities (loan balances)
- **Cash Flow**: Income minus expenses for each month
- **ROI (Return on Investment)**: (Net Profit / Initial Investment) × 100
- **IRR (Internal Rate of Return)**: Annual return rate considering time value of money
- **Payback Period**: Time to recover initial investment from income
- **Amortization**: Loan repayment schedule showing principal vs interest

## 🛠️ Project Structure

```
proyectforcaster/
├── config.py              # All configuration and assumptions
├── financial_model.py     # Core calculation engine
├── visualizations.py      # Interactive chart generation
├── main.py               # Main execution script
├── requirements.txt      # Python dependencies
├── README.md            # This file
└── financial_dashboard.html  # Generated interactive dashboard
```

## 📝 Requirements

- Python 3.8 or higher
- numpy >= 1.24.0
- pandas >= 2.0.0
- plotly >= 5.14.0
- scipy >= 1.10.0
- python-dateutil >= 2.8.2

## 🎓 Tips for Best Results

1. **Start Conservative**: Use realistic or slightly pessimistic assumptions
2. **Emergency Fund**: Ensure you maintain adequate savings (at least 5000 PEN)
3. **Extra Payments**: Consider adding extra monthly payments to minimize interest
4. **Sensitivity Analysis**: Always run to understand range of outcomes
5. **Iterate**: Adjust assumptions and re-run to find optimal strategy
6. **Track Reality**: Compare projections with actual results over time

## ⚠️ Important Notes

- Exchange rates can fluctuate - run sensitivity analysis on USD/PEN rate
- Rental income is seasonal (Dec-Feb only) - plan cash flow accordingly
- Business income varies - ensure you can cover expenses in slow months
- Inflation is factored into property appreciation
- Interest rates are based on Peru market research (2024-2025)

## 🤝 Contributing

This tool is designed to be easily extensible. To add features:
1. Modify `config.py` for new parameters
2. Update `financial_model.py` for new calculations
3. Add visualizations in `visualizations.py`
4. Enhance reporting in `main.py`

## 📄 License

This project is for personal financial planning and educational purposes.

## 🆘 Support

If you encounter any issues:
1. Check that all dependencies are installed correctly
2. Verify `config.py` has valid numeric values
3. Ensure Python 3.8+ is being used
4. Check console output for specific error messages

---

**Built with ❤️ for informed financial decision-making**

