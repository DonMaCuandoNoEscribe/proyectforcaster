"""
Example: How to customize the financial model for different scenarios

This script shows how to modify configuration parameters to test different
financing strategies and investment options.
"""

import config
from financial_model import FinancialProjection, InvestmentAnalyzer

def example_1_aggressive_car_payoff():
    """
    Example 1: Aggressive car loan payoff strategy
    Pay extra $200/month to minimize interest
    """
    print("\n" + "="*70)
    print("EXAMPLE 1: Aggressive Car Loan Payoff")
    print("="*70)
    
    # Modify car configuration temporarily
    original_extra = config.CAR_CONFIG['extra_monthly_payment_pen']
    config.CAR_CONFIG['extra_monthly_payment_pen'] = 750  # Extra 750 PEN/month (~$200)
    
    # Run projection
    scenario = config.SCENARIOS['car_only']
    projection = FinancialProjection('car_only', scenario)
    df = projection.run_projection('average')
    
    # Calculate metrics
    metrics = InvestmentAnalyzer.calculate_car_loan_metrics(df)
    
    print(f"\nWith extra 750 PEN/month payment:")
    print(f"  Total Interest: PEN {metrics['total_interest_paid']:,.0f}")
    print(f"  Payoff Time: {metrics['payoff_month']} months ({metrics['payoff_month']/12:.1f} years)")
    print(f"  Final Net Worth: PEN {df.iloc[-1]['net_worth']:,.0f}")
    
    # Compare with standard payment
    config.CAR_CONFIG['extra_monthly_payment_pen'] = 0
    projection_standard = FinancialProjection('car_only', scenario)
    df_standard = projection_standard.run_projection('average')
    metrics_standard = InvestmentAnalyzer.calculate_car_loan_metrics(df_standard)
    
    print(f"\nWith standard payment (no extra):")
    print(f"  Total Interest: PEN {metrics_standard['total_interest_paid']:,.0f}")
    print(f"  Payoff Time: {metrics_standard['payoff_month']} months ({metrics_standard['payoff_month']/12:.1f} years)")
    print(f"  Final Net Worth: PEN {df_standard.iloc[-1]['net_worth']:,.0f}")
    
    savings = metrics_standard['total_interest_paid'] - metrics['total_interest_paid']
    print(f"\n💰 Interest Saved: PEN {savings:,.0f}")
    
    # Restore original
    config.CAR_CONFIG['extra_monthly_payment_pen'] = original_extra


def example_2_higher_beach_house_down_payment():
    """
    Example 2: Higher down payment on beach house (50% vs 30%)
    Reduces loan amount and total interest paid
    """
    print("\n" + "="*70)
    print("EXAMPLE 2: Higher Beach House Down Payment")
    print("="*70)
    
    # Save original values
    original_down_pct = config.BEACH_HOUSE_CONFIG['down_payment_percentage']
    original_down_payment = config.BEACH_HOUSE_CONFIG['down_payment_pen']
    original_loan_amount = config.BEACH_HOUSE_CONFIG['loan_amount_pen']
    
    # Test 50% down payment
    config.BEACH_HOUSE_CONFIG['down_payment_percentage'] = 0.50
    config.BEACH_HOUSE_CONFIG['down_payment_pen'] = config.BEACH_HOUSE_CONFIG['total_cost_pen'] * 0.50
    config.BEACH_HOUSE_CONFIG['loan_amount_pen'] = config.BEACH_HOUSE_CONFIG['total_cost_pen'] * 0.50
    
    scenario = config.SCENARIOS['beach_house_only']
    projection = FinancialProjection('beach_house_only', scenario)
    df = projection.run_projection('average')
    
    total_interest_50 = df['beach_house_interest'].sum()
    final_nw_50 = df.iloc[-1]['net_worth']
    
    print(f"\nWith 50% down payment (PEN {config.BEACH_HOUSE_CONFIG['down_payment_pen']:,.0f}):")
    print(f"  Loan Amount: PEN {config.BEACH_HOUSE_CONFIG['loan_amount_pen']:,.0f}")
    print(f"  Total Interest: PEN {total_interest_50:,.0f}")
    print(f"  Final Net Worth: PEN {final_nw_50:,.0f}")
    
    # Compare with 30% down payment
    config.BEACH_HOUSE_CONFIG['down_payment_percentage'] = 0.30
    config.BEACH_HOUSE_CONFIG['down_payment_pen'] = config.BEACH_HOUSE_CONFIG['total_cost_pen'] * 0.30
    config.BEACH_HOUSE_CONFIG['loan_amount_pen'] = config.BEACH_HOUSE_CONFIG['total_cost_pen'] * 0.70
    
    projection_30 = FinancialProjection('beach_house_only', scenario)
    df_30 = projection_30.run_projection('average')
    
    total_interest_30 = df_30['beach_house_interest'].sum()
    final_nw_30 = df_30.iloc[-1]['net_worth']
    
    print(f"\nWith 30% down payment (PEN {config.BEACH_HOUSE_CONFIG['down_payment_pen']:,.0f}):")
    print(f"  Loan Amount: PEN {config.BEACH_HOUSE_CONFIG['loan_amount_pen']:,.0f}")
    print(f"  Total Interest: PEN {total_interest_30:,.0f}")
    print(f"  Final Net Worth: PEN {final_nw_30:,.0f}")
    
    savings = total_interest_30 - total_interest_50
    print(f"\n💰 Interest Saved with higher down payment: PEN {savings:,.0f}")
    
    # Restore original values
    config.BEACH_HOUSE_CONFIG['down_payment_percentage'] = original_down_pct
    config.BEACH_HOUSE_CONFIG['down_payment_pen'] = original_down_payment
    config.BEACH_HOUSE_CONFIG['loan_amount_pen'] = original_loan_amount


def example_3_variable_monthly_expenses():
    """
    Example 3: Adding variable monthly expenses for trips
    Shows impact of planned large expenses
    """
    print("\n" + "="*70)
    print("EXAMPLE 3: Planning for Variable Expenses (Trips)")
    print("="*70)
    
    # Add some trip expenses
    config.VARIABLE_MONTHLY_EXPENSES[6] = 2500   # Month 6: 2500 PEN trip
    config.VARIABLE_MONTHLY_EXPENSES[12] = 3000  # Month 12: 3000 PEN trip
    config.VARIABLE_MONTHLY_EXPENSES[24] = 2000  # Month 24: 2000 PEN trip
    
    scenario = config.SCENARIOS['both']
    projection = FinancialProjection('both', scenario)
    df = projection.run_projection('average')
    
    print(f"\nWith planned trips (2500, 3000, 2000 PEN):")
    print(f"  Minimum Savings: PEN {df['ending_savings'].min():,.0f}")
    print(f"  Final Net Worth: PEN {df.iloc[-1]['net_worth']:,.0f}")
    
    # Show months with negative impact
    trip_months = [6, 12, 24]
    print(f"\n  Impact on savings in trip months:")
    for month in trip_months:
        if month < len(df):
            savings = df.iloc[month]['ending_savings']
            expense = config.VARIABLE_MONTHLY_EXPENSES[month]
            print(f"    Month {month}: PEN {savings:,.0f} (after {expense:,.0f} PEN trip)")
    
    # Clear variable expenses
    config.VARIABLE_MONTHLY_EXPENSES.clear()


def example_4_exchange_rate_sensitivity():
    """
    Example 4: Test different USD/PEN exchange rates
    Important for car purchase and initial savings conversion
    """
    print("\n" + "="*70)
    print("EXAMPLE 4: Exchange Rate Sensitivity Analysis")
    print("="*70)
    
    original_rate = config.USD_TO_PEN_RATE
    rates_to_test = [3.50, 3.75, 4.00]  # PEN per USD
    
    results = []
    
    for rate in rates_to_test:
        config.USD_TO_PEN_RATE = rate
        
        # This affects initial savings and car price
        scenario = config.SCENARIOS['both']
        projection = FinancialProjection('both', scenario)
        df = projection.run_projection('average')
        
        results.append({
            'rate': rate,
            'initial_savings_pen': config.SAVINGS_USD * rate,
            'car_loan_pen': config.CAR_CONFIG['loan_amount_usd'] * rate,
            'final_net_worth': df.iloc[-1]['net_worth']
        })
    
    print(f"\n{'Exchange Rate':<15} {'Initial Savings':<20} {'Car Loan':<20} {'Final Net Worth':<20}")
    print("-" * 75)
    for r in results:
        print(f"{r['rate']:<15.2f} PEN {r['initial_savings_pen']:<17,.0f} PEN {r['car_loan_pen']:<17,.0f} PEN {r['final_net_worth']:<17,.0f}")
    
    print(f"\n💡 A weaker PEN (higher rate) means:")
    print(f"   + More PEN from USD savings")
    print(f"   + Higher car loan amount in PEN")
    print(f"   = Net effect on final wealth")
    
    # Restore original rate
    config.USD_TO_PEN_RATE = original_rate


if __name__ == "__main__":
    print("\n" + "="*70)
    print("  🔬 CUSTOMIZATION EXAMPLES")
    print("  Learn how to modify the model for your specific needs")
    print("="*70)
    
    # Run examples
    example_1_aggressive_car_payoff()
    example_2_higher_beach_house_down_payment()
    example_3_variable_monthly_expenses()
    example_4_exchange_rate_sensitivity()
    
    print("\n" + "="*70)
    print("  ✅ EXAMPLES COMPLETE")
    print("="*70)
    print("\n💡 You can modify config.py directly or create similar scripts")
    print("   to test your own scenarios and assumptions.\n")

