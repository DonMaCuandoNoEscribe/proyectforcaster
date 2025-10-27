"""
Fix the dashboard by ensuring Plotly.js is properly included for all charts
"""

import config
from financial_model import run_all_scenarios
from visualizations import FinancialVisualizer

def create_fixed_dashboard():
    """Create a corrected dashboard with proper Plotly.js inclusion"""
    
    print("Running financial projections...")
    scenarios_data = run_all_scenarios(income_scenario='average')
    
    print("Creating fixed dashboard...")
    visualizer = FinancialVisualizer(scenarios_data)
    
    # Create the corrected HTML
    html_content = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Financial Forecasting Dashboard</title>
        <script src="https://cdn.plot.ly/plotly-2.35.2.min.js" charset="utf-8"></script>
        <style>
            body {
                font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                margin: 0;
                padding: 20px;
                background-color: #f5f5f5;
            }
            .header {
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                color: white;
                padding: 30px;
                border-radius: 10px;
                margin-bottom: 30px;
                box-shadow: 0 4px 6px rgba(0,0,0,0.1);
            }
            .header h1 {
                margin: 0;
                font-size: 2.5em;
            }
            .header p {
                margin: 10px 0 0 0;
                font-size: 1.2em;
                opacity: 0.9;
            }
            .metrics-grid {
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
                gap: 20px;
                margin-bottom: 30px;
            }
            .metric-card {
                background: white;
                padding: 20px;
                border-radius: 10px;
                box-shadow: 0 2px 4px rgba(0,0,0,0.1);
                border-left: 4px solid #667eea;
            }
            .metric-card h3 {
                margin: 0 0 10px 0;
                color: #333;
                font-size: 0.9em;
                text-transform: uppercase;
                letter-spacing: 0.5px;
            }
            .metric-card .value {
                font-size: 2em;
                font-weight: bold;
                color: #667eea;
            }
            .metric-card .subvalue {
                font-size: 0.9em;
                color: #666;
                margin-top: 5px;
            }
            .chart-container {
                background: white;
                padding: 20px;
                border-radius: 10px;
                margin-bottom: 30px;
                box-shadow: 0 2px 4px rgba(0,0,0,0.1);
            }
            .chart-title {
                font-size: 1.5em;
                font-weight: bold;
                color: #333;
                margin-bottom: 15px;
            }
            .section-title {
                font-size: 2em;
                font-weight: bold;
                color: #333;
                margin: 40px 0 20px 0;
                border-bottom: 3px solid #667eea;
                padding-bottom: 10px;
            }
        </style>
    </head>
    <body>
        <div class="header">
            <h1>Financial Forecasting Dashboard</h1>
            <p>5-Year Investment Analysis: Car Purchase vs Beach House Investment</p>
        </div>
    """
    
    # Add key metrics
    html_content += visualizer._generate_metrics_html()
    
    # Add charts with proper Plotly.js inclusion
    html_content += '<div class="section-title">Financial Projections</div>'
    
    # Chart 1: Net Worth Comparison
    fig1 = visualizer.plot_net_worth_comparison()
    html_content += f'<div class="chart-container">{fig1.to_html(include_plotlyjs=False, full_html=False, div_id="chart1")}</div>'
    
    # Chart 2: Cash Flow Comparison
    fig2 = visualizer.plot_cash_flow_comparison()
    html_content += f'<div class="chart-container">{fig2.to_html(include_plotlyjs=False, full_html=False, div_id="chart2")}</div>'
    
    # Chart 3: Savings Over Time
    fig3 = visualizer.plot_savings_trajectory()
    html_content += f'<div class="chart-container">{fig3.to_html(include_plotlyjs=False, full_html=False, div_id="chart3")}</div>'
    
    # Chart 4: Income vs Expenses Breakdown
    fig4 = visualizer.plot_income_vs_expenses()
    html_content += f'<div class="chart-container">{fig4.to_html(include_plotlyjs=False, full_html=False, div_id="chart4")}</div>'
    
    # Chart 5: Car Loan Analysis
    if 'car_only' in scenarios_data or 'both' in scenarios_data:
        html_content += '<div class="section-title">Car Loan Analysis</div>'
        fig5 = visualizer.plot_loan_amortization('car')
        html_content += f'<div class="chart-container">{fig5.to_html(include_plotlyjs=False, full_html=False, div_id="chart5")}</div>'
    
    # Chart 6: Beach House ROI
    if 'beach_house_only' in scenarios_data or 'both' in scenarios_data:
        html_content += '<div class="section-title">Beach House Investment Analysis</div>'
        fig6 = visualizer.plot_beach_house_roi()
        html_content += f'<div class="chart-container">{fig6.to_html(include_plotlyjs=False, full_html=False, div_id="chart6")}</div>'
        
        fig7 = visualizer.plot_loan_amortization('beach_house')
        html_content += f'<div class="chart-container">{fig7.to_html(include_plotlyjs=False, full_html=False, div_id="chart7")}</div>'
    
    # Chart 8: Comparison Table
    html_content += '<div class="section-title">Detailed Scenario Comparison</div>'
    fig8 = visualizer.create_comparison_table()
    html_content += f'<div class="chart-container">{fig8.to_html(include_plotlyjs=False, full_html=False, div_id="chart8")}</div>'
    
    html_content += """
    </body>
    </html>
    """
    
    # Save the fixed dashboard
    with open('fixed_dashboard.html', 'w', encoding='utf-8') as f:
        f.write(html_content)
    
    print("Fixed dashboard created: fixed_dashboard.html")
    print("This should now show all charts properly!")

if __name__ == "__main__":
    create_fixed_dashboard()
