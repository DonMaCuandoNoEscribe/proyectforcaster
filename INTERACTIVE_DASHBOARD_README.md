# Interactive Financial Decision Dashboard

## Overview

This is a fully interactive, client-side financial forecasting tool that helps you make informed investment decisions by comparing different scenarios in real-time.

## Features

### 🎯 Real-Time Calculations
- All calculations run in your browser (no server required)
- Changes to any input automatically update all projections
- Instant feedback (< 500ms response time)

### 📊 Key Performance Indicators (KPIs)

The dashboard tracks 4 critical decision-making metrics:

1. **Debt-to-Income Ratio**
   - Color-coded: Green (<30%), Yellow (30-40%), Red (>40%)
   - Shows average DTI across the projection period
   - Helps assess financial stress and borrowing capacity

2. **Monthly Liquidity (Minimum)**
   - Shows the lowest savings balance you'll reach
   - Color-coded based on emergency fund coverage
   - Critical for avoiding cash flow problems

3. **Loan Payback Periods**
   - Car loan: When the car will be paid off
   - Tracks actual payback vs original term
   - Shows impact of extra payments

4. **Beach House Break-Even**
   - When cumulative rental income covers the investment
   - Helps evaluate investment viability
   - Shows ROI timeline

### 📈 Decision-Focused Visualizations

1. **Net Worth Trajectory** - Compare all 4 scenarios
2. **Savings vs Debt Over Time** - See your financial position evolve
3. **Monthly Cash Flow Health** - Identify risky months (red bars = negative cash flow)
4. **Liquidity Forecast** - Emergency fund monitoring with threshold line
5. **Loan Amortization** - Principal vs Interest breakdown
6. **Beach House Analysis** - Break-even point and cumulative returns

### 🎮 Interactive Controls

#### Personal Finances
- Current savings (USD)
- Monthly salary (PEN)
- Business income and frequency
- Base monthly expenses

#### Masters Program
- Cost per class
- Classes remaining

#### Car Purchase
- Purchase price and down payment
- Interest rate and loan term
- Extra monthly payments (accelerate payoff)
- Purchase timing

#### Beach House Investment
- Total cost and down payment
- Interest rate and loan term
- Construction timing
- Expected rental income
- Extra monthly payments

#### General Settings
- USD/PEN exchange rate

## How to Use

### 1. Open the Dashboard
Simply open `interactive_dashboard.html` in any modern web browser (Chrome, Firefox, Edge, Safari).

### 2. Adjust Inputs
- Click on collapsible sections to expand/collapse
- Modify any input value
- Changes automatically trigger recalculation
- Hover over ⓘ icons for helpful tooltips

### 3. Compare Scenarios
Use the checkboxes at the top to show/hide scenarios:
- ✓ Baseline (No Investments)
- ✓ Car Purchase Only
- ✓ Beach House Only
- ✓ Both Investments

### 4. Analyze Results
- Check KPI cards for quick insights
- Review charts for detailed analysis
- Look for color-coded warnings (red/yellow)
- Hover over charts for exact values

### 5. Make Decisions
Use the insights to:
- Determine if you can afford both investments
- Decide on optimal down payment amounts
- Evaluate impact of extra loan payments
- Choose the best timing for investments
- Assess risk of cash flow problems

## Key Insights to Look For

### ✅ Good Financial Health
- Debt-to-income ratio < 30% (green)
- Minimum liquidity > 6 months expenses (green)
- Positive cash flow in most months
- Clear upward net worth trajectory

### ⚠️ Warning Signs
- Debt-to-income ratio 30-40% (yellow)
- Liquidity drops below 3-6 months expenses
- Several months with negative cash flow
- Break-even period > 5 years

### 🚨 Red Flags
- Debt-to-income ratio > 40% (red)
- Savings go negative (insufficient funds)
- Consistently negative cash flow
- Net worth declining over time

## Example Use Cases

### Scenario 1: Can I afford both investments?
1. Check "Both Investments" KPIs
2. Look at minimum liquidity - is it sufficient?
3. Review debt-to-income ratio - is it manageable?
4. Check cash flow chart for risky months

### Scenario 2: Should I make extra loan payments?
1. Increase "Extra Monthly Payment" for a loan
2. Compare payback period before/after
3. Check impact on liquidity
4. Evaluate if the reduced interest is worth the cash flow impact

### Scenario 3: What if my rental income is lower?
1. Reduce "Summer Rental Income" value
2. Check break-even point - does it still occur?
3. Compare net worth with original assumptions
4. Assess if investment is still worthwhile

### Scenario 4: Different timing strategies
1. Adjust "Purchase Month" or "Construction Complete Month"
2. See how timing affects liquidity and cash flow
3. Find optimal timing that minimizes financial stress

## Technical Details

### Files
- `interactive_dashboard.html` - Main dashboard interface
- `financial_engine.js` - Calculation engine
- `ui_controller.js` - Input handling and state management
- `visualizations.js` - Chart rendering with Plotly

### Browser Requirements
- Modern browser with JavaScript enabled
- Works offline (no internet needed after initial load)
- No installation or setup required

### Performance
- Handles 60-month projections
- 4 scenarios calculated simultaneously
- Updates in < 500ms on modern hardware

## Tips for Best Results

1. **Start with defaults** - Use "Reset to Defaults" button to restore original values
2. **Make incremental changes** - Adjust one parameter at a time to see its isolated impact
3. **Watch the colors** - Green = good, yellow = caution, red = danger
4. **Check all scenarios** - Don't just focus on one; compare trade-offs
5. **Focus on liquidity** - Running out of cash is the biggest risk
6. **Consider sensitivity** - Try optimistic/pessimistic values for key assumptions

## Troubleshooting

**Charts not showing?**
- Ensure JavaScript is enabled
- Check browser console for errors (F12)
- Try refreshing the page

**Calculations seem wrong?**
- Verify all inputs are positive numbers
- Check that down payment < purchase price
- Ensure loan terms are reasonable

**Dashboard not responding?**
- Clear browser cache
- Try a different browser
- Check file paths are correct

## Comparison with Python Version

### Interactive Dashboard (New)
- ✅ Real-time input adjustments
- ✅ Instant visualization updates
- ✅ No Python/coding required
- ✅ Works offline in browser
- ✅ Decision-focused KPIs
- ✅ Better UX with tooltips and validation

### Python Version (Legacy)
- ✅ Detailed terminal reports
- ✅ Sensitivity analysis automation
- ✅ Batch scenario generation
- ✅ Easy to extend with code

**Recommendation:** Use the interactive dashboard for exploring scenarios and making decisions. Use the Python version for detailed analysis and reports.

## Future Enhancements

Potential additions (not yet implemented):
- PDF export of results
- Save/load configurations
- Monte Carlo simulation
- Inflation scenarios
- Tax calculations
- Investment portfolio tracking

## Support

For questions or issues:
1. Check the tooltips (ⓘ icons) for parameter explanations
2. Review the Python code in `financial_model.py` for calculation logic
3. Inspect browser console (F12) for JavaScript errors

---

**Last Updated:** October 2025  
**Version:** 1.0  
**License:** Personal Use

