# 🚀 Quick Start Guide

## Installation & First Run

### Step 1: Install Dependencies

Open a terminal/command prompt and navigate to the project directory:

```bash
cd proyectforcaster
```

Install required Python packages:

```bash
pip install -r requirements.txt
```

### Step 2: Review Your Configuration

Open `config.py` and verify/modify your assumptions:

**Key settings to review:**
- `SAVINGS_USD` - Your current savings (default: 35,000 USD)
- `MONTHLY_SALARY_PEN` - Your monthly salary (default: 2,700 PEN)
- `CAR_CONFIG` - Car purchase details
  - `purchase_price_usd` - Car price (default: 13,500 USD)
  - `down_payment_usd` - Down payment from savings (default: 6,000 USD)
  - `annual_interest_rate` - Loan interest rate (default: 12%)
  - `loan_term_years` - Loan duration (default: 8 years)
- `BEACH_HOUSE_CONFIG` - Beach house investment
  - `total_cost_pen` - Construction cost (default: 100,000 PEN)
  - `down_payment_percentage` - Down payment % (default: 30%)
  - `annual_interest_rate` - Mortgage rate (default: 8.5%)
  - `rental_income_avg_pen` - Expected summer income (default: 17,500 PEN)

### Step 3: Run the Analysis

```bash
python main.py
```

The tool will:
1. Display your configuration summary
2. Run projections for all 4 scenarios:
   - Baseline (no investments)
   - Car purchase only
   - Beach house investment only
   - Both investments
3. Show a detailed console report
4. Ask if you want sensitivity analysis (recommended: yes)
5. Generate an interactive HTML dashboard
6. Automatically open the dashboard in your browser

### Step 4: Explore the Dashboard

The interactive dashboard includes:
- **Key metrics cards** - Quick comparison of all scenarios
- **Net worth chart** - See how your wealth grows over 5 years
- **Cash flow analysis** - Monthly income vs expenses
- **Savings trajectory** - Monitor your liquidity
- **Loan amortization** - Understand debt payoff
- **Beach house ROI** - Track investment returns

**Tips:**
- Hover over charts for detailed information
- Use the legend to show/hide scenarios
- Zoom in on specific time periods
- Click and drag to explore data

## Understanding Your Results

### What to Look For

1. **Final Net Worth** - Which scenario gives you the highest wealth after 5 years?

2. **Minimum Savings** - Do you maintain adequate emergency funds?
   - ⚠️ If savings go below 5,000 PEN, consider:
     - Increasing down payments
     - Adding extra loan payments when cash flow allows
     - Reducing variable expenses

3. **Cash Flow** - Can you comfortably cover monthly obligations?
   - Negative months indicate you're drawing from savings
   - Check if this happens during expected slow business periods

4. **Interest Paid** - How much are loans costing you?
   - Car loan interest can be significant
   - Consider extra monthly payments to reduce total cost

5. **Beach House ROI** - Is the investment profitable?
   - Look at payback period
   - Check IRR (Internal Rate of Return)
   - Compare against alternative investments

## Common Scenarios to Test

### Minimize Car Loan Interest

In `config.py`, add extra monthly payment:

```python
CAR_CONFIG = {
    # ... other settings ...
    'extra_monthly_payment_pen': 750,  # Add 750 PEN/month
}
```

### Higher Beach House Down Payment

Reduce loan amount and interest:

```python
BEACH_HOUSE_CONFIG = {
    # ... other settings ...
    'down_payment_percentage': 0.50,  # 50% instead of 30%
}
```

### Plan for Trips

Add variable expenses for specific months:

```python
VARIABLE_MONTHLY_EXPENSES = {
    6: 2500,   # Month 6: 2500 PEN trip
    12: 3000,  # Month 12: 3000 PEN trip
    24: 2000,  # Month 24: 2000 PEN trip
}
```

### Different Interest Rates

Test various loan rates:

```python
CAR_CONFIG = {
    'annual_interest_rate': 0.10,  # Try 10% instead of 12%
}

BEACH_HOUSE_CONFIG = {
    'annual_interest_rate': 0.095,  # Try 9.5% instead of 8.5%
}
```

## Advanced Usage

### Run Example Scenarios

```bash
python example_customization.py
```

This demonstrates:
- Aggressive loan payoff strategies
- Higher down payment analysis
- Variable expense planning
- Exchange rate sensitivity

### Sensitivity Analysis

Always run sensitivity analysis to see:
- **Optimistic** - High business income, high rental income
- **Average** - Expected typical performance
- **Pessimistic** - Low business income, low rental income

This helps you understand:
- Best case scenario
- Worst case scenario
- Risk level of each investment

## Troubleshooting

### Module Not Found Errors

Make sure you installed dependencies:
```bash
pip install -r requirements.txt
```

### Dashboard Doesn't Open

Manually open `financial_dashboard.html` in your browser:
- Right-click the file
- Select "Open with" → Your browser

### Negative Savings Warning

If savings go negative, you need to adjust:
1. **Increase down payments** - Less borrowed = lower monthly payments
2. **Reduce loan terms** - But this increases monthly payments
3. **Add variable income buffer** - Ensure business income is realistic
4. **Cut variable expenses** - Reduce or delay planned trips

### Results Don't Match Expectations

Double-check `config.py`:
- Exchange rate (USD_TO_PEN_RATE)
- All income sources
- All expense categories
- Loan terms and interest rates

## Next Steps

1. **Iterate** - Run multiple scenarios with different assumptions
2. **Track Reality** - Compare projections with actual results monthly
3. **Adjust** - Update config.py as your situation changes
4. **Plan** - Use insights to make informed financial decisions

## Getting Help

Check the full documentation:
```bash
# Open README.md for complete documentation
```

Review example code:
```bash
# Look at example_customization.py for advanced usage
```

---

**Ready to start?** Run `python main.py` and make informed investment decisions! 💰

