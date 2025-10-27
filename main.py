"""
Main Financial Forecasting Tool
Run complete analysis and generate interactive dashboard
"""

import sys
import webbrowser
import os
from pathlib import Path

import config
from financial_model import run_all_scenarios, InvestmentAnalyzer
from visualizations import generate_dashboard


def print_banner():
    """Print welcome banner"""
    print("\n" + "="*70)
    print("  FINANCIAL FORECASTING TOOL - Investment Analysis")
    print("="*70)


def print_summary_report(scenarios_data):
    """Print text summary of key findings"""
    print("\n" + "="*70)
    print("  EXECUTIVE SUMMARY")
    print("="*70)
    
    # Baseline comparison
    baseline_df = scenarios_data['baseline']
    baseline_final = baseline_df.iloc[-1]['net_worth']
    
    print(f"\n{'Scenario':<30} {'Final Net Worth':>20} {'vs Baseline':>15}")
    print("-"*70)
    
    for scenario_name, df in scenarios_data.items():
        scenario_label = config.SCENARIOS[scenario_name]['name']
        final_net_worth = df.iloc[-1]['net_worth']
        diff = final_net_worth - baseline_final
        diff_pct = (diff / baseline_final * 100) if baseline_final != 0 else 0
        
        print(f"{scenario_label:<30} PEN {final_net_worth:>15,.0f}   {diff_pct:>+6.1f}%")
    
    # Car loan analysis
    print("\n" + "="*70)
    print("  CAR LOAN ANALYSIS")
    print("="*70)
    
    for scenario_name in ['car_only', 'both']:
        if scenario_name in scenarios_data:
            df = scenarios_data[scenario_name]
            metrics = InvestmentAnalyzer.calculate_car_loan_metrics(df)
            
            print(f"\nScenario: {config.SCENARIOS[scenario_name]['name']}")
            print(f"  Loan Amount: PEN {config.CAR_CONFIG['loan_amount_usd'] * config.USD_TO_PEN_RATE:,.0f}")
            print(f"  Interest Rate: {config.CAR_CONFIG['annual_interest_rate']*100:.1f}%")
            print(f"  Total Interest Paid: PEN {metrics['total_interest_paid']:,.0f}")
            print(f"  Total Amount Paid: PEN {metrics['total_amount_paid']:,.0f}")
            if metrics['payoff_month']:
                years = metrics['payoff_month'] / 12
                print(f"  Payoff Time: {metrics['payoff_month']} months ({years:.1f} years)")
            break
    
    # Beach house analysis
    print("\n" + "="*70)
    print("  BEACH HOUSE INVESTMENT ANALYSIS")
    print("="*70)
    
    for scenario_name in ['beach_house_only', 'both']:
        if scenario_name in scenarios_data:
            df = scenarios_data[scenario_name]
            metrics = InvestmentAnalyzer.calculate_beach_house_metrics(df)
            
            if metrics:
                print(f"\nScenario: {config.SCENARIOS[scenario_name]['name']}")
                print(f"  Initial Investment: PEN {metrics['initial_investment']:,.0f}")
                print(f"  Total Rental Income (5 years): PEN {metrics['total_rental_income']:,.0f}")
                print(f"  Total Costs (maintenance + interest): PEN {metrics['total_costs']:,.0f}")
                print(f"  Net Profit: PEN {metrics['net_profit']:,.0f}")
                print(f"  ROI: {metrics['roi_percentage']:.2f}%")
                
                if metrics['payback_month']:
                    years = metrics['payback_month'] / 12
                    print(f"  Payback Period: {metrics['payback_month']} months ({years:.1f} years)")
                else:
                    print(f"  Payback Period: Not achieved within forecast period")
                
                if metrics['irr_annual']:
                    print(f"  IRR (Annual): {metrics['irr_annual']*100:.2f}%")
            break
    
    # Cash flow analysis
    print("\n" + "="*70)
    print("  CASH FLOW ANALYSIS")
    print("="*70)
    
    for scenario_name, df in scenarios_data.items():
        scenario_label = config.SCENARIOS[scenario_name]['name']
        avg_monthly_cf = df['net_cash_flow'].mean()
        min_savings = df['ending_savings'].min()
        final_savings = df.iloc[-1]['ending_savings']
        
        print(f"\n{scenario_label}:")
        print(f"  Average Monthly Cash Flow: PEN {avg_monthly_cf:,.0f}")
        print(f"  Minimum Savings: PEN {min_savings:,.0f}")
        print(f"  Final Savings: PEN {final_savings:,.0f}")
        
        # Check for negative savings
        if min_savings < 0:
            print(f"  WARNING: Savings go negative! Risk of insufficient funds.")
    
    # Recommendations
    print("\n" + "="*70)
    print("  RECOMMENDATIONS")
    print("="*70)
    
    # Find best scenario
    best_scenario = max(scenarios_data.items(), key=lambda x: x[1].iloc[-1]['net_worth'])
    best_name = config.SCENARIOS[best_scenario[0]]['name']
    
    print(f"\n1. BEST NET WORTH: {best_name}")
    print(f"   Achieves highest net worth of PEN {best_scenario[1].iloc[-1]['net_worth']:,.0f}")
    
    # Check for cash flow issues
    risky_scenarios = []
    for scenario_name, df in scenarios_data.items():
        if df['ending_savings'].min() < 5000:  # Less than 5k emergency fund
            risky_scenarios.append(config.SCENARIOS[scenario_name]['name'])
    
    if risky_scenarios:
        print(f"\n2. LIQUIDITY RISK: {', '.join(risky_scenarios)}")
        print(f"   These scenarios have low savings at some point. Consider:")
        print(f"   - Increasing down payments to reduce monthly obligations")
        print(f"   - Adding extra payments to loans when cash flow allows")
        print(f"   - Maintaining larger emergency fund")
    
    # Beach house vs car comparison
    if 'car_only' in scenarios_data and 'beach_house_only' in scenarios_data:
        car_nw = scenarios_data['car_only'].iloc[-1]['net_worth']
        beach_nw = scenarios_data['beach_house_only'].iloc[-1]['net_worth']
        
        print(f"\n3. INVESTMENT COMPARISON:")
        if beach_nw > car_nw:
            diff = beach_nw - car_nw
            print(f"   Beach house investment yields PEN {diff:,.0f} more net worth than car")
            print(f"   Consider prioritizing beach house investment")
        else:
            print(f"   Results suggest focusing on minimizing car debt")
    
    print("\n" + "="*70 + "\n")


def run_sensitivity_analysis(scenarios_data):
    """Run sensitivity analysis on key variables"""
    print("\n" + "="*70)
    print("  SENSITIVITY ANALYSIS")
    print("="*70)
    print("\nRunning optimistic and pessimistic scenarios...\n")
    
    # Run optimistic scenario
    print("Running OPTIMISTIC scenario (high business income, high rental income)...")
    optimistic_results = run_all_scenarios(income_scenario='optimistic')
    
    print("Running PESSIMISTIC scenario (low business income, low rental income)...")
    pessimistic_results = run_all_scenarios(income_scenario='pessimistic')
    
    # Compare with baseline
    print("\n" + "-"*70)
    print(f"{'Scenario':<30} {'Pessimistic':>15} {'Average':>15} {'Optimistic':>15}")
    print("-"*70)
    
    for scenario_name in scenarios_data.keys():
        scenario_label = config.SCENARIOS[scenario_name]['name']
        
        pess_nw = pessimistic_results[scenario_name].iloc[-1]['net_worth']
        avg_nw = scenarios_data[scenario_name].iloc[-1]['net_worth']
        opt_nw = optimistic_results[scenario_name].iloc[-1]['net_worth']
        
        print(f"{scenario_label:<30} {pess_nw:>15,.0f} {avg_nw:>15,.0f} {opt_nw:>15,.0f}")
    
    print("-"*70)
    print("\nThis shows the range of possible outcomes based on income variability.")
    print("="*70 + "\n")
    
    return optimistic_results, pessimistic_results


def main():
    """Main execution function"""
    print_banner()
    
    # Display configuration
    print("\nLoading configuration...")
    config.print_config_summary()
    
    # Run main scenarios
    print("\n\nRunning financial projections...")
    print("This may take a moment...\n")
    
    scenarios_data = run_all_scenarios(income_scenario='average')
    
    print("Projections complete!\n")
    
    # Generate summary report
    print_summary_report(scenarios_data)
    
    # Ask if user wants sensitivity analysis
    print("Would you like to run sensitivity analysis? (y/n): ", end='')
    response = input().strip().lower()
    
    if response == 'y':
        optimistic_results, pessimistic_results = run_sensitivity_analysis(scenarios_data)
    
    # Generate interactive dashboard
    print("\nGenerating interactive dashboard...")
    output_file = 'financial_dashboard.html'
    generate_dashboard(scenarios_data, output_file)
    
    # Open in browser
    print("\nOpening dashboard in browser...")
    file_path = Path(output_file).absolute()
    webbrowser.open(f'file://{file_path}')
    
    print("\n" + "="*70)
    print("  ANALYSIS COMPLETE!")
    print("="*70)
    print(f"\n  Dashboard saved to: {output_file}")
    print(f"  You can reopen it anytime in your browser.\n")
    print("  TIP: Hover over charts for detailed information")
    print("  TIP: Modify config.py to adjust assumptions and re-run\n")
    print("="*70 + "\n")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nAnalysis interrupted by user.")
        sys.exit(0)
    except Exception as e:
        print(f"\n\nError occurred: {str(e)}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

