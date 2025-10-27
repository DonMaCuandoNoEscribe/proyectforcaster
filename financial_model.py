"""
Financial Model - Core calculation engine
Handles cash flows, loan amortization, ROI, and financial projections
"""

import numpy as np
import pandas as pd
from datetime import datetime, timedelta
from dateutil.relativedelta import relativedelta
import config

class LoanCalculator:
    """Handles loan amortization calculations"""
    
    @staticmethod
    def calculate_monthly_payment(principal, annual_rate, years):
        """
        Calculate monthly payment for a loan using amortization formula
        """
        if annual_rate == 0:
            return principal / (years * 12)
        
        monthly_rate = annual_rate / 12
        num_payments = years * 12
        
        payment = principal * (monthly_rate * (1 + monthly_rate)**num_payments) / \
                  ((1 + monthly_rate)**num_payments - 1)
        return payment
    
    @staticmethod
    def generate_amortization_schedule(principal, annual_rate, years, extra_payment=0, start_month=0):
        """
        Generate complete amortization schedule with option for extra payments
        Returns DataFrame with: month, payment, principal, interest, balance, total_interest
        """
        monthly_payment = LoanCalculator.calculate_monthly_payment(principal, annual_rate, years)
        monthly_rate = annual_rate / 12
        
        schedule = []
        balance = principal
        total_interest = 0
        month = start_month
        
        while balance > 0.01:  # Continue until loan is paid off
            interest_payment = balance * monthly_rate
            principal_payment = monthly_payment - interest_payment + extra_payment
            
            # Handle final payment
            if principal_payment > balance:
                principal_payment = balance
                total_payment = balance + interest_payment
            else:
                total_payment = monthly_payment + extra_payment
            
            balance -= principal_payment
            total_interest += interest_payment
            
            schedule.append({
                'month': month,
                'payment': total_payment,
                'principal': principal_payment,
                'interest': interest_payment,
                'balance': max(0, balance),
                'total_interest': total_interest
            })
            
            month += 1
            
            # Safety check to prevent infinite loops
            if month > start_month + years * 12 + 120:  # Max 10 extra years
                break
        
        return pd.DataFrame(schedule)


class FinancialProjection:
    """Main financial projection engine"""
    
    def __init__(self, scenario_name='baseline', scenario_config=None):
        self.scenario_name = scenario_name
        self.scenario_config = scenario_config or config.SCENARIOS['baseline']
        
        # Initialize tracking variables
        self.months = config.FORECAST_MONTHS
        self.monthly_data = []
        
        # Convert USD savings to PEN for easier calculations
        self.initial_savings_pen = config.SAVINGS_USD * config.USD_TO_PEN_RATE
        self.current_savings = self.initial_savings_pen
        
        # Loan tracking
        self.car_loan_schedule = None
        self.beach_house_loan_schedule = None
        
    def run_projection(self, income_scenario='average'):
        """
        Run the complete financial projection
        income_scenario: 'average', 'optimistic', or 'pessimistic'
        """
        # Generate loan schedules if applicable
        if self.scenario_config['buy_car']:
            car_loan_usd = config.CAR_CONFIG['loan_amount_usd']
            car_loan_pen = car_loan_usd * config.USD_TO_PEN_RATE
            self.car_loan_schedule = LoanCalculator.generate_amortization_schedule(
                principal=car_loan_pen,
                annual_rate=config.CAR_CONFIG['annual_interest_rate'],
                years=config.CAR_CONFIG['loan_term_years'],
                extra_payment=config.CAR_CONFIG['extra_monthly_payment_pen'],
                start_month=config.CAR_CONFIG['purchase_month']
            )
        
        if self.scenario_config['build_beach_house']:
            self.beach_house_loan_schedule = LoanCalculator.generate_amortization_schedule(
                principal=config.BEACH_HOUSE_CONFIG['loan_amount_pen'],
                annual_rate=config.BEACH_HOUSE_CONFIG['annual_interest_rate'],
                years=config.BEACH_HOUSE_CONFIG['loan_term_years'],
                extra_payment=config.BEACH_HOUSE_CONFIG['extra_monthly_payment_pen'],
                start_month=config.BEACH_HOUSE_CONFIG['construction_complete_month']
            )
        
        # Get business income pattern
        business_months = config.get_business_income_months(income_scenario)
        
        # Determine business income amount based on scenario
        if income_scenario == 'optimistic':
            business_income = config.BUSINESS_INCOME_MAX_PEN
        elif income_scenario == 'pessimistic':
            business_income = config.BUSINESS_INCOME_MIN_PEN
        else:
            business_income = config.BUSINESS_INCOME_AVG_PEN
        
        # Masters payment months
        masters_months = config.get_masters_payment_months()
        
        # Run month-by-month projection
        for month in range(self.months):
            month_data = self._calculate_month(
                month, 
                business_months, 
                business_income, 
                masters_months,
                income_scenario
            )
            self.monthly_data.append(month_data)
            
            # Update savings for next month
            self.current_savings = month_data['ending_savings']
        
        return pd.DataFrame(self.monthly_data)
    
    def _calculate_month(self, month, business_months, business_income, masters_months, income_scenario):
        """Calculate all financial metrics for a single month"""
        
        # Get date
        date = config.CURRENT_DATE + relativedelta(months=month)
        month_of_year = date.month
        
        # ========== INCOME ==========
        salary = config.MONTHLY_SALARY_PEN
        
        # Business income (only in active months)
        business = business_income if (month % 12) in business_months else 0
        
        # Savings interest (monthly)
        savings_interest = self.current_savings * (config.SAVINGS_INTEREST_RATE_ANNUAL / 12)
        
        # Beach house rental income (only in summer months after completion)
        beach_rental = 0
        if self.scenario_config['build_beach_house']:
            if month >= config.BEACH_HOUSE_CONFIG['first_rental_month']:
                # Check if it's a rental month (Dec, Jan, Feb)
                if month_of_year in config.BEACH_HOUSE_CONFIG['rental_months']:
                    # Distribute seasonal income across 3 months
                    if income_scenario == 'optimistic':
                        beach_rental = config.BEACH_HOUSE_CONFIG['rental_income_max_pen'] / 3
                    elif income_scenario == 'pessimistic':
                        beach_rental = config.BEACH_HOUSE_CONFIG['rental_income_min_pen'] / 3
                    else:
                        beach_rental = config.BEACH_HOUSE_CONFIG['rental_income_avg_pen'] / 3
        
        total_income = salary + business + savings_interest + beach_rental
        
        # ========== EXPENSES ==========
        base_expenses = config.MONTHLY_BASE_EXPENSES_PEN
        
        # Variable expenses
        variable_expenses = config.VARIABLE_MONTHLY_EXPENSES.get(month, 0)
        
        # Masters tuition (convert from USD to PEN)
        masters_expense = (config.MASTERS_COST_PER_CLASS_USD * config.USD_TO_PEN_RATE) if month in masters_months else 0
        
        # Beach house maintenance (monthly)
        beach_maintenance = 0
        if self.scenario_config['build_beach_house'] and month >= config.BEACH_HOUSE_CONFIG['construction_complete_month']:
            annual_maintenance = config.BEACH_HOUSE_CONFIG['total_cost_pen'] * config.BEACH_HOUSE_CONFIG['annual_maintenance_percentage']
            beach_maintenance = annual_maintenance / 12
            # Add property tax monthly
            beach_maintenance += config.BEACH_HOUSE_CONFIG['property_tax_annual_pen'] / 12
        
        # ========== LOAN PAYMENTS ==========
        car_payment = 0
        car_interest = 0
        car_principal = 0
        car_balance = 0
        
        if self.scenario_config['buy_car'] and self.car_loan_schedule is not None:
            loan_data = self.car_loan_schedule[self.car_loan_schedule['month'] == month]
            if not loan_data.empty:
                car_payment = loan_data.iloc[0]['payment']
                car_interest = loan_data.iloc[0]['interest']
                car_principal = loan_data.iloc[0]['principal']
                car_balance = loan_data.iloc[0]['balance']
        
        beach_house_payment = 0
        beach_house_interest = 0
        beach_house_principal = 0
        beach_house_balance = 0
        
        if self.scenario_config['build_beach_house'] and self.beach_house_loan_schedule is not None:
            loan_data = self.beach_house_loan_schedule[self.beach_house_loan_schedule['month'] == month]
            if not loan_data.empty:
                beach_house_payment = loan_data.iloc[0]['payment']
                beach_house_interest = loan_data.iloc[0]['interest']
                beach_house_principal = loan_data.iloc[0]['principal']
                beach_house_balance = loan_data.iloc[0]['balance']
        
        total_expenses = (base_expenses + variable_expenses + masters_expense + 
                         beach_maintenance + car_payment + beach_house_payment)
        
        # ========== ONE-TIME COSTS ==========
        one_time_costs = 0
        
        # Car down payment
        if self.scenario_config['buy_car'] and month == config.CAR_CONFIG['purchase_month']:
            one_time_costs += config.CAR_CONFIG['down_payment_usd'] * config.USD_TO_PEN_RATE
        
        # Beach house down payment (at construction start)
        if self.scenario_config['build_beach_house'] and month == config.BEACH_HOUSE_CONFIG['construction_complete_month']:
            one_time_costs += config.BEACH_HOUSE_CONFIG['down_payment_pen']
        
        # ========== CALCULATE SAVINGS ==========
        net_cash_flow = total_income - total_expenses - one_time_costs
        ending_savings = self.current_savings + net_cash_flow
        
        # ========== NET WORTH ==========
        # Assets: savings + beach house value (if owned)
        assets = ending_savings
        if self.scenario_config['build_beach_house'] and month >= config.BEACH_HOUSE_CONFIG['construction_complete_month']:
            # Beach house value appreciates with inflation
            months_owned = month - config.BEACH_HOUSE_CONFIG['construction_complete_month']
            appreciation = (1 + config.ANALYSIS_OPTIONS['inflation_rate_annual']/12) ** months_owned
            assets += config.BEACH_HOUSE_CONFIG['total_cost_pen'] * appreciation
        
        # Car depreciates (not counted as significant asset)
        
        # Liabilities: loan balances
        liabilities = car_balance + beach_house_balance
        
        net_worth = assets - liabilities
        
        return {
            'month': month,
            'date': date,
            'salary': salary,
            'business_income': business,
            'savings_interest': savings_interest,
            'beach_rental_income': beach_rental,
            'total_income': total_income,
            'base_expenses': base_expenses,
            'variable_expenses': variable_expenses,
            'masters_expense': masters_expense,
            'beach_maintenance': beach_maintenance,
            'car_payment': car_payment,
            'car_interest': car_interest,
            'car_principal': car_principal,
            'car_balance': car_balance,
            'beach_house_payment': beach_house_payment,
            'beach_house_interest': beach_house_interest,
            'beach_house_principal': beach_house_principal,
            'beach_house_balance': beach_house_balance,
            'total_expenses': total_expenses,
            'one_time_costs': one_time_costs,
            'net_cash_flow': net_cash_flow,
            'ending_savings': ending_savings,
            'assets': assets,
            'liabilities': liabilities,
            'net_worth': net_worth,
        }


class InvestmentAnalyzer:
    """Analyzes investment returns and key metrics"""
    
    @staticmethod
    def calculate_beach_house_metrics(projection_df):
        """Calculate beach house specific metrics"""
        if config.BEACH_HOUSE_CONFIG['construction_complete_month'] >= len(projection_df):
            return None
        
        initial_investment = config.BEACH_HOUSE_CONFIG['total_cost_pen']
        
        # Calculate total rental income
        total_rental_income = projection_df['beach_rental_income'].sum()
        
        # Calculate total costs (maintenance + interest)
        total_maintenance = projection_df['beach_maintenance'].sum()
        total_interest = projection_df['beach_house_interest'].sum()
        total_costs = total_maintenance + total_interest
        
        # Net profit
        net_profit = total_rental_income - total_costs
        
        # Payback period (when cumulative rental income exceeds initial investment)
        cumulative_rental = projection_df['beach_rental_income'].cumsum()
        payback_month = None
        for idx, cum_income in enumerate(cumulative_rental):
            if cum_income >= initial_investment:
                payback_month = idx
                break
        
        # Calculate IRR (Internal Rate of Return)
        cash_flows = [-initial_investment]  # Initial investment
        first_income_month = config.BEACH_HOUSE_CONFIG['first_rental_month']
        
        for idx, row in projection_df.iterrows():
            if idx >= first_income_month:
                monthly_cf = row['beach_rental_income'] - row['beach_maintenance'] - row['beach_house_interest']
                cash_flows.append(monthly_cf)
        
        try:
            # Calculate IRR using numpy's roots function
            # IRR is the rate where NPV = 0
            from numpy import roots, isreal
            
            # Create polynomial coefficients for NPV equation
            # Only proceed if we have enough data points
            if len(cash_flows) > 1:
                # Use a simple iterative approach to find IRR
                def npv(rate, cash_flows):
                    return sum(cf / (1 + rate) ** i for i, cf in enumerate(cash_flows))
                
                # Try different rates to find IRR
                for test_rate in [r/1000 for r in range(-50, 100)]:  # -5% to 10% monthly
                    if abs(npv(test_rate, cash_flows)) < 100:  # Close enough to zero
                        irr_monthly = test_rate
                        irr_annual = (1 + irr_monthly) ** 12 - 1
                        break
                else:
                    irr_annual = None
            else:
                irr_annual = None
        except:
            irr_annual = None
        
        # ROI
        roi = (net_profit / initial_investment) * 100
        
        return {
            'initial_investment': initial_investment,
            'total_rental_income': total_rental_income,
            'total_costs': total_costs,
            'net_profit': net_profit,
            'roi_percentage': roi,
            'payback_month': payback_month,
            'irr_annual': irr_annual,
        }
    
    @staticmethod
    def calculate_car_loan_metrics(projection_df):
        """Calculate car loan specific metrics"""
        total_interest = projection_df['car_interest'].sum()
        total_principal = projection_df['car_principal'].sum()
        total_paid = total_interest + total_principal
        
        # Months to pay off
        payoff_month = None
        for idx, row in projection_df.iterrows():
            if row['car_balance'] <= 0 and idx > 0:
                payoff_month = idx
                break
        
        return {
            'total_interest_paid': total_interest,
            'total_principal_paid': total_principal,
            'total_amount_paid': total_paid,
            'payoff_month': payoff_month,
        }
    
    @staticmethod
    def compare_scenarios(scenarios_data):
        """Compare multiple scenarios and generate insights"""
        comparison = {}
        
        for scenario_name, df in scenarios_data.items():
            final_net_worth = df.iloc[-1]['net_worth']
            final_savings = df.iloc[-1]['ending_savings']
            total_income = df['total_income'].sum()
            total_expenses = df['total_expenses'].sum()
            avg_monthly_surplus = df['net_cash_flow'].mean()
            
            comparison[scenario_name] = {
                'final_net_worth': final_net_worth,
                'final_savings': final_savings,
                'total_income': total_income,
                'total_expenses': total_expenses,
                'avg_monthly_surplus': avg_monthly_surplus,
                'min_savings': df['ending_savings'].min(),
                'max_savings': df['ending_savings'].max(),
            }
        
        return pd.DataFrame(comparison).T


def run_all_scenarios(income_scenario='average'):
    """Run projections for all scenarios"""
    results = {}
    
    for scenario_key, scenario_config in config.SCENARIOS.items():
        print(f"Running scenario: {scenario_config['name']}...")
        projection = FinancialProjection(scenario_key, scenario_config)
        df = projection.run_projection(income_scenario)
        results[scenario_key] = df
    
    return results

