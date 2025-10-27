"""
Visualization Module - Interactive charts using Plotly
"""

import plotly.graph_objects as go
from plotly.subplots import make_subplots
import plotly.express as px
import pandas as pd
import config
from financial_model import InvestmentAnalyzer


class FinancialVisualizer:
    """Creates interactive visualizations for financial analysis"""
    
    def __init__(self, scenarios_data):
        """
        scenarios_data: dict of {scenario_name: DataFrame}
        """
        self.scenarios_data = scenarios_data
        self.colors = {
            'baseline': '#808080',
            'car_only': '#3498db',
            'beach_house_only': '#e74c3c',
            'both': '#2ecc71'
        }
    
    def create_dashboard(self):
        """Create comprehensive dashboard with all visualizations"""
        
        # Create main dashboard HTML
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
                <h1>💰 Financial Forecasting Dashboard</h1>
                <p>5-Year Investment Analysis: Car Purchase vs Beach House Investment</p>
            </div>
        """
        
        # Add key metrics
        html_content += self._generate_metrics_html()
        
        # Add charts
        html_content += self._generate_charts_html()
        
        html_content += """
        </body>
        </html>
        """
        
        return html_content
    
    def _generate_metrics_html(self):
        """Generate HTML for key metrics cards"""
        html = '<div class="section-title">📊 Key Metrics Summary</div>'
        html += '<div class="metrics-grid">'
        
        # Calculate metrics for each scenario
        for scenario_name, df in self.scenarios_data.items():
            scenario_label = config.SCENARIOS[scenario_name]['name']
            final_net_worth = df.iloc[-1]['net_worth']
            final_savings = df.iloc[-1]['ending_savings']
            total_income = df['total_income'].sum()
            min_savings = df['ending_savings'].min()
            
            color = self.colors.get(scenario_name, '#667eea')
            
            html += f'''
            <div class="metric-card" style="border-left-color: {color}">
                <h3>{scenario_label}</h3>
                <div class="value" style="color: {color}">PEN {final_net_worth:,.0f}</div>
                <div class="subvalue">Final Net Worth</div>
                <div class="subvalue" style="margin-top: 10px;">
                    Savings: PEN {final_savings:,.0f}<br>
                    Min Savings: PEN {min_savings:,.0f}
                </div>
            </div>
            '''
        
        html += '</div>'
        return html
    
    def _generate_charts_html(self):
        """Generate HTML for all charts"""
        html = '<div class="section-title">📈 Financial Projections</div>'
        
        # Chart 1: Net Worth Comparison
        fig1 = self.plot_net_worth_comparison()
        html += f'<div class="chart-container">{fig1.to_html(include_plotlyjs=False, full_html=False, div_id="chart1")}</div>'
        
        # Chart 2: Cash Flow Comparison
        fig2 = self.plot_cash_flow_comparison()
        html += f'<div class="chart-container">{fig2.to_html(include_plotlyjs=False, full_html=False, div_id="chart2")}</div>'
        
        # Chart 3: Savings Over Time
        fig3 = self.plot_savings_trajectory()
        html += f'<div class="chart-container">{fig3.to_html(include_plotlyjs=False, full_html=False, div_id="chart3")}</div>'
        
        # Chart 4: Income vs Expenses Breakdown
        fig4 = self.plot_income_vs_expenses()
        html += f'<div class="chart-container">{fig4.to_html(include_plotlyjs=False, full_html=False, div_id="chart4")}</div>'
        
        # Chart 5: Loan Amortization (if applicable)
        if 'car_only' in self.scenarios_data or 'both' in self.scenarios_data:
            html += '<div class="section-title">🚗 Car Loan Analysis</div>'
            fig5 = self.plot_loan_amortization('car')
            html += f'<div class="chart-container">{fig5.to_html(include_plotlyjs=False, full_html=False, div_id="chart5")}</div>'
        
        # Chart 6: Beach House ROI
        if 'beach_house_only' in self.scenarios_data or 'both' in self.scenarios_data:
            html += '<div class="section-title">🏖️ Beach House Investment Analysis</div>'
            fig6 = self.plot_beach_house_roi()
            html += f'<div class="chart-container">{fig6.to_html(include_plotlyjs=False, full_html=False, div_id="chart6")}</div>'
            
            fig7 = self.plot_loan_amortization('beach_house')
            html += f'<div class="chart-container">{fig7.to_html(include_plotlyjs=False, full_html=False, div_id="chart7")}</div>'
        
        # Chart 8: Scenario Comparison Table
        html += '<div class="section-title">🔍 Detailed Scenario Comparison</div>'
        fig8 = self.create_comparison_table()
        html += f'<div class="chart-container">{fig8.to_html(include_plotlyjs=False, full_html=False, div_id="chart8")}</div>'
        
        return html
    
    def plot_net_worth_comparison(self):
        """Plot net worth over time for all scenarios"""
        fig = go.Figure()
        
        for scenario_name, df in self.scenarios_data.items():
            scenario_label = config.SCENARIOS[scenario_name]['name']
            color = self.colors.get(scenario_name, '#667eea')
            
            fig.add_trace(go.Scatter(
                x=df['month'],
                y=df['net_worth'],
                name=scenario_label,
                mode='lines',
                line=dict(color=color, width=3),
                hovertemplate='<b>%{fullData.name}</b><br>' +
                              'Month: %{x}<br>' +
                              'Net Worth: PEN %{y:,.0f}<br>' +
                              '<extra></extra>'
            ))
        
        fig.update_layout(
            title='Net Worth Trajectory - All Scenarios',
            xaxis_title='Month',
            yaxis_title='Net Worth (PEN)',
            hovermode='x unified',
            template='plotly_white',
            height=500,
            legend=dict(
                orientation="h",
                yanchor="bottom",
                y=1.02,
                xanchor="right",
                x=1
            )
        )
        
        return fig
    
    def plot_cash_flow_comparison(self):
        """Plot monthly cash flow for all scenarios"""
        fig = go.Figure()
        
        for scenario_name, df in self.scenarios_data.items():
            scenario_label = config.SCENARIOS[scenario_name]['name']
            color = self.colors.get(scenario_name, '#667eea')
            
            fig.add_trace(go.Scatter(
                x=df['month'],
                y=df['net_cash_flow'],
                name=scenario_label,
                mode='lines',
                line=dict(color=color, width=2),
                hovertemplate='<b>%{fullData.name}</b><br>' +
                              'Month: %{x}<br>' +
                              'Cash Flow: PEN %{y:,.0f}<br>' +
                              '<extra></extra>'
            ))
        
        # Add zero line
        fig.add_hline(y=0, line_dash="dash", line_color="red", opacity=0.5)
        
        fig.update_layout(
            title='Monthly Net Cash Flow Comparison',
            xaxis_title='Month',
            yaxis_title='Net Cash Flow (PEN)',
            hovermode='x unified',
            template='plotly_white',
            height=500,
            legend=dict(
                orientation="h",
                yanchor="bottom",
                y=1.02,
                xanchor="right",
                x=1
            )
        )
        
        return fig
    
    def plot_savings_trajectory(self):
        """Plot savings over time with area fill"""
        fig = go.Figure()
        
        for scenario_name, df in self.scenarios_data.items():
            scenario_label = config.SCENARIOS[scenario_name]['name']
            color = self.colors.get(scenario_name, '#667eea')
            
            fig.add_trace(go.Scatter(
                x=df['month'],
                y=df['ending_savings'],
                name=scenario_label,
                mode='lines',
                fill='tonexty' if scenario_name != 'baseline' else 'tozeroy',
                line=dict(color=color, width=2),
                hovertemplate='<b>%{fullData.name}</b><br>' +
                              'Month: %{x}<br>' +
                              'Savings: PEN %{y:,.0f}<br>' +
                              '<extra></extra>'
            ))
        
        # Add initial savings line
        fig.add_hline(
            y=self.scenarios_data['baseline'].iloc[0]['ending_savings'], 
            line_dash="dash", 
            line_color="gray", 
            opacity=0.5,
            annotation_text="Initial Savings"
        )
        
        fig.update_layout(
            title='Savings Trajectory Over Time',
            xaxis_title='Month',
            yaxis_title='Savings Balance (PEN)',
            hovermode='x unified',
            template='plotly_white',
            height=500,
            legend=dict(
                orientation="h",
                yanchor="bottom",
                y=1.02,
                xanchor="right",
                x=1
            )
        )
        
        return fig
    
    def plot_income_vs_expenses(self):
        """Plot income vs expenses breakdown for a scenario"""
        # Use the 'both' scenario if available, otherwise baseline
        scenario_name = 'both' if 'both' in self.scenarios_data else 'baseline'
        df = self.scenarios_data[scenario_name]
        
        fig = make_subplots(
            rows=1, cols=2,
            subplot_titles=('Monthly Income Breakdown', 'Monthly Expense Breakdown'),
            specs=[[{'type': 'bar'}, {'type': 'bar'}]]
        )
        
        # Income breakdown
        fig.add_trace(
            go.Bar(name='Salary', x=df['month'], y=df['salary'], marker_color='#3498db'),
            row=1, col=1
        )
        fig.add_trace(
            go.Bar(name='Business', x=df['month'], y=df['business_income'], marker_color='#2ecc71'),
            row=1, col=1
        )
        fig.add_trace(
            go.Bar(name='Beach Rental', x=df['month'], y=df['beach_rental_income'], marker_color='#e74c3c'),
            row=1, col=1
        )
        
        # Expense breakdown
        fig.add_trace(
            go.Bar(name='Base Expenses', x=df['month'], y=df['base_expenses'], marker_color='#95a5a6'),
            row=1, col=2
        )
        fig.add_trace(
            go.Bar(name='Car Payment', x=df['month'], y=df['car_payment'], marker_color='#3498db'),
            row=1, col=2
        )
        fig.add_trace(
            go.Bar(name='Beach House Payment', x=df['month'], y=df['beach_house_payment'], marker_color='#e74c3c'),
            row=1, col=2
        )
        fig.add_trace(
            go.Bar(name='Masters', x=df['month'], y=df['masters_expense'], marker_color='#f39c12'),
            row=1, col=2
        )
        
        fig.update_layout(
            barmode='stack',
            height=500,
            template='plotly_white',
            showlegend=True,
            title_text=f"Income & Expense Breakdown - {config.SCENARIOS[scenario_name]['name']}"
        )
        
        return fig
    
    def plot_loan_amortization(self, loan_type='car'):
        """Plot loan amortization schedule"""
        # Select appropriate scenario
        if loan_type == 'car':
            scenario_name = 'car_only' if 'car_only' in self.scenarios_data else 'both'
            df = self.scenarios_data[scenario_name]
            title = 'Car Loan Amortization Schedule'
            balance_col = 'car_balance'
            interest_col = 'car_interest'
            principal_col = 'car_principal'
        else:
            scenario_name = 'beach_house_only' if 'beach_house_only' in self.scenarios_data else 'both'
            df = self.scenarios_data[scenario_name]
            title = 'Beach House Loan Amortization Schedule'
            balance_col = 'beach_house_balance'
            interest_col = 'beach_house_interest'
            principal_col = 'beach_house_principal'
        
        # Filter to only months with loan payments
        loan_df = df[df[balance_col] > 0].copy()
        
        if loan_df.empty:
            # No loan data
            fig = go.Figure()
            fig.add_annotation(text="No loan data available", xref="paper", yref="paper",
                             x=0.5, y=0.5, showarrow=False, font=dict(size=20))
            return fig
        
        fig = make_subplots(
            rows=2, cols=1,
            subplot_titles=('Loan Balance Over Time', 'Monthly Payment Breakdown'),
            vertical_spacing=0.15,
            row_heights=[0.5, 0.5]
        )
        
        # Loan balance
        fig.add_trace(
            go.Scatter(
                x=loan_df['month'],
                y=loan_df[balance_col],
                name='Remaining Balance',
                fill='tozeroy',
                line=dict(color='#e74c3c', width=3),
                hovertemplate='Month: %{x}<br>Balance: PEN %{y:,.0f}<extra></extra>'
            ),
            row=1, col=1
        )
        
        # Payment breakdown
        fig.add_trace(
            go.Bar(
                x=loan_df['month'],
                y=loan_df[principal_col],
                name='Principal',
                marker_color='#2ecc71',
                hovertemplate='Month: %{x}<br>Principal: PEN %{y:,.0f}<extra></extra>'
            ),
            row=2, col=1
        )
        fig.add_trace(
            go.Bar(
                x=loan_df['month'],
                y=loan_df[interest_col],
                name='Interest',
                marker_color='#e74c3c',
                hovertemplate='Month: %{x}<br>Interest: PEN %{y:,.0f}<extra></extra>'
            ),
            row=2, col=1
        )
        
        fig.update_layout(
            height=700,
            template='plotly_white',
            title_text=title,
            barmode='stack'
        )
        
        fig.update_xaxes(title_text="Month", row=2, col=1)
        fig.update_yaxes(title_text="Balance (PEN)", row=1, col=1)
        fig.update_yaxes(title_text="Payment (PEN)", row=2, col=1)
        
        return fig
    
    def plot_beach_house_roi(self):
        """Plot beach house ROI and payback analysis"""
        scenario_name = 'beach_house_only' if 'beach_house_only' in self.scenarios_data else 'both'
        df = self.scenarios_data[scenario_name]
        
        # Calculate cumulative metrics
        df_copy = df.copy()
        df_copy['cumulative_rental'] = df_copy['beach_rental_income'].cumsum()
        df_copy['cumulative_costs'] = (df_copy['beach_maintenance'] + df_copy['beach_house_interest']).cumsum()
        df_copy['cumulative_profit'] = df_copy['cumulative_rental'] - df_copy['cumulative_costs']
        
        fig = make_subplots(
            rows=2, cols=1,
            subplot_titles=('Cumulative Beach House Returns', 'Monthly Rental Income Pattern'),
            vertical_spacing=0.15
        )
        
        # Cumulative returns
        fig.add_trace(
            go.Scatter(
                x=df_copy['month'],
                y=df_copy['cumulative_rental'],
                name='Cumulative Rental Income',
                line=dict(color='#2ecc71', width=3),
                fill='tozeroy'
            ),
            row=1, col=1
        )
        fig.add_trace(
            go.Scatter(
                x=df_copy['month'],
                y=df_copy['cumulative_costs'],
                name='Cumulative Costs',
                line=dict(color='#e74c3c', width=3),
                fill='tozeroy'
            ),
            row=1, col=1
        )
        
        # Break-even line
        initial_investment = config.BEACH_HOUSE_CONFIG['total_cost_pen']
        fig.add_hline(
            y=initial_investment,
            line_dash="dash",
            line_color="orange",
            opacity=0.7,
            annotation_text=f"Initial Investment: PEN {initial_investment:,.0f}",
            row=1, col=1
        )
        
        # Monthly rental income
        fig.add_trace(
            go.Bar(
                x=df_copy['month'],
                y=df_copy['beach_rental_income'],
                name='Monthly Rental Income',
                marker_color='#3498db'
            ),
            row=2, col=1
        )
        
        fig.update_layout(
            height=700,
            template='plotly_white',
            title_text='Beach House Investment Analysis'
        )
        
        fig.update_xaxes(title_text="Month", row=2, col=1)
        fig.update_yaxes(title_text="Cumulative Amount (PEN)", row=1, col=1)
        fig.update_yaxes(title_text="Monthly Income (PEN)", row=2, col=1)
        
        return fig
    
    def create_comparison_table(self):
        """Create detailed comparison table"""
        comparison_data = []
        
        for scenario_name, df in self.scenarios_data.items():
            scenario_label = config.SCENARIOS[scenario_name]['name']
            
            metrics = {
                'Scenario': scenario_label,
                'Final Net Worth': f"PEN {df.iloc[-1]['net_worth']:,.0f}",
                'Final Savings': f"PEN {df.iloc[-1]['ending_savings']:,.0f}",
                'Total Income': f"PEN {df['total_income'].sum():,.0f}",
                'Total Expenses': f"PEN {df['total_expenses'].sum():,.0f}",
                'Avg Monthly Surplus': f"PEN {df['net_cash_flow'].mean():,.0f}",
                'Min Savings': f"PEN {df['ending_savings'].min():,.0f}",
                'Car Interest Paid': f"PEN {df['car_interest'].sum():,.0f}" if df['car_interest'].sum() > 0 else 'N/A',
                'Beach House Interest Paid': f"PEN {df['beach_house_interest'].sum():,.0f}" if df['beach_house_interest'].sum() > 0 else 'N/A',
            }
            comparison_data.append(metrics)
        
        comparison_df = pd.DataFrame(comparison_data)
        
        fig = go.Figure(data=[go.Table(
            header=dict(
                values=list(comparison_df.columns),
                fill_color='#667eea',
                font=dict(color='white', size=12),
                align='left'
            ),
            cells=dict(
                values=[comparison_df[col] for col in comparison_df.columns],
                fill_color='#f9f9f9',
                align='left',
                font=dict(size=11),
                height=30
            )
        )])
        
        fig.update_layout(
            title='Scenario Comparison Summary',
            height=300
        )
        
        return fig


def generate_dashboard(scenarios_data, output_file='financial_dashboard.html'):
    """Generate and save the complete interactive dashboard"""
    visualizer = FinancialVisualizer(scenarios_data)
    html_content = visualizer.create_dashboard()
    
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(html_content)
    
    print(f"\nDashboard generated successfully: {output_file}")
    return output_file

