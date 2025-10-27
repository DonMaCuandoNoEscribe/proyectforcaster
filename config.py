"""
Configuration file for Financial Forecasting Tool
All assumptions and parameters are stored here for easy modification
"""

from datetime import datetime

# ==================== PERSONAL FINANCES ====================
CURRENT_DATE = datetime(2025, 10, 27)  # Starting point for forecast
FORECAST_MONTHS = 60  # 5 years

# Savings
SAVINGS_USD = 35000  # Current savings in USD
SAVINGS_INTEREST_RATE_ANNUAL = 0.002  # 0.2% annual interest on savings

# Income (in PEN)
MONTHLY_SALARY_PEN = 2700  # Fixed monthly salary

# Business Income (in PEN)
BUSINESS_INCOME_MIN_PEN = 1000  # Minimum monthly business income
BUSINESS_INCOME_MAX_PEN = 3000  # Maximum monthly business income
BUSINESS_INCOME_AVG_PEN = 2000  # Average monthly business income
BUSINESS_INCOME_MONTHS_PER_YEAR = 7  # Expected 6-8 months, using 7 as average

# ==================== EXPENSES (in PEN) ====================
# Base Monthly Expenses
BASE_EXPENSES = {
    'entertainment_dining_gym': 1000,
    'flex_budget': 500,
}
MONTHLY_BASE_EXPENSES_PEN = sum(BASE_EXPENSES.values())  # 1500 PEN total

# Variable Expenses (can be adjusted monthly)
# Format: {month_index: additional_expense, ...}
VARIABLE_MONTHLY_EXPENSES = {
    # Example: Extra trip expenses in certain months
    # 6: 2000,  # Month 6: extra 2000 PEN for a trip
    # 12: 1500, # Month 12: extra 1500 PEN
}

# Masters Program
MASTERS_COST_PER_CLASS_USD = 1000  # Cost per class in USD
MASTERS_PAYMENT_FREQUENCY_MONTHS = 4  # Pay every 4 months
MASTERS_CLASSES_REMAINING = 10  # 10 classes left

# ==================== CURRENCY ====================
USD_TO_PEN_RATE = 3.75  # Exchange rate (can adjust for sensitivity analysis)

# ==================== CAR PURCHASE ====================
CAR_CONFIG = {
    'purchase_price_usd': 13500,  # Mid-range of 12-15K USD
    'down_payment_usd': 6000,  # Amount to pay from savings
    'loan_amount_usd': None,  # Will be calculated (purchase_price - down_payment)
    'annual_interest_rate': 0.12,  # 12% annual (mid-range of 9-18%)
    'loan_term_years': 8,  # 7-10 years, using 8 as baseline
    'extra_monthly_payment_pen': 0,  # Additional payment to reduce interest
    'purchase_month': 0,  # Month 0 = buy immediately
}

# Calculate loan amount
CAR_CONFIG['loan_amount_usd'] = CAR_CONFIG['purchase_price_usd'] - CAR_CONFIG['down_payment_usd']

# ==================== BEACH HOUSE INVESTMENT ====================
BEACH_HOUSE_CONFIG = {
    'total_cost_pen': 100000,  # Cost for one floor
    'down_payment_percentage': 0.30,  # 30% down payment
    'down_payment_pen': None,  # Will be calculated
    'loan_amount_pen': None,  # Will be calculated
    'annual_interest_rate': 0.085,  # 8.5% annual (between 7-12%)
    'loan_term_years': 10,  # 10 year mortgage
    'extra_monthly_payment_pen': 0,  # Additional payment to reduce interest
    'construction_complete_month': 14,  # December 2026 (14 months from Oct 2025)
    'first_rental_month': 16,  # January 2027 (summer starts)
    
    # Rental Income (seasonal - only Dec, Jan, Feb each year)
    'rental_income_min_pen': 15000,  # Total per summer season
    'rental_income_max_pen': 20000,  # Total per summer season
    'rental_income_avg_pen': 17500,  # Average per summer season
    'rental_months': [12, 1, 2],  # December, January, February
    
    # Operating costs
    'annual_maintenance_percentage': 0.05,  # 5% of property value annually
    'property_tax_annual_pen': 1000,  # Annual property tax estimate
}

# Calculate beach house financing
BEACH_HOUSE_CONFIG['down_payment_pen'] = BEACH_HOUSE_CONFIG['total_cost_pen'] * BEACH_HOUSE_CONFIG['down_payment_percentage']
BEACH_HOUSE_CONFIG['loan_amount_pen'] = BEACH_HOUSE_CONFIG['total_cost_pen'] - BEACH_HOUSE_CONFIG['down_payment_pen']

# ==================== SCENARIO CONFIGURATIONS ====================
# Different scenarios to analyze
SCENARIOS = {
    'baseline': {
        'name': 'Baseline (No Investments)',
        'buy_car': False,
        'build_beach_house': False,
    },
    'car_only': {
        'name': 'Car Purchase Only',
        'buy_car': True,
        'build_beach_house': False,
    },
    'beach_house_only': {
        'name': 'Beach House Only',
        'buy_car': False,
        'build_beach_house': True,
    },
    'both': {
        'name': 'Both Investments',
        'buy_car': True,
        'build_beach_house': True,
    }
}

# ==================== ANALYSIS OPTIONS ====================
ANALYSIS_OPTIONS = {
    'include_best_worst_case': True,  # Include optimistic/pessimistic scenarios
    'inflation_rate_annual': 0.03,  # 3% annual inflation for Peru
    'risk_free_rate': 0.05,  # 5% for NPV calculations
}

# ==================== HELPER FUNCTIONS ====================
def get_masters_payment_months():
    """Returns list of months where masters tuition is due"""
    months = []
    for i in range(MASTERS_CLASSES_REMAINING):
        month = i * MASTERS_PAYMENT_FREQUENCY_MONTHS
        if month < FORECAST_MONTHS:
            months.append(month)
    return months

def get_business_income_months(scenario='average'):
    """
    Returns which months have business income
    scenario: 'average', 'optimistic', or 'pessimistic'
    """
    import random
    random.seed(42)  # For reproducibility
    
    if scenario == 'optimistic':
        months_with_income = BUSINESS_INCOME_MONTHS_PER_YEAR + 1
    elif scenario == 'pessimistic':
        months_with_income = BUSINESS_INCOME_MONTHS_PER_YEAR - 1
    else:
        months_with_income = BUSINESS_INCOME_MONTHS_PER_YEAR
    
    # Generate pattern: typically more business in certain months
    # Assume business is slower in Jan-Feb (summer vacation), picks up rest of year
    all_months = list(range(12))
    # Remove January and February (indices 0, 1) first
    likely_months = [m for m in all_months if m not in [0, 1]]
    
    # Select months with income
    selected = random.sample(likely_months, min(months_with_income, len(likely_months)))
    
    return sorted(selected)

def print_config_summary():
    """Print a summary of the current configuration"""
    print("=" * 60)
    print("FINANCIAL FORECASTING TOOL - CONFIGURATION SUMMARY")
    print("=" * 60)
    print(f"\nPERSONAL FINANCES:")
    print(f"   Savings: ${SAVINGS_USD:,.0f} USD (= {SAVINGS_USD * USD_TO_PEN_RATE:,.0f} PEN)")
    print(f"   Monthly Salary: {MONTHLY_SALARY_PEN:,.0f} PEN")
    print(f"   Business Income: {BUSINESS_INCOME_MIN_PEN:,.0f}-{BUSINESS_INCOME_MAX_PEN:,.0f} PEN ({BUSINESS_INCOME_MONTHS_PER_YEAR} months/year)")
    print(f"   Base Monthly Expenses: {MONTHLY_BASE_EXPENSES_PEN:,.0f} PEN")
    print(f"   Masters Classes Remaining: {MASTERS_CLASSES_REMAINING} (${MASTERS_COST_PER_CLASS_USD:,.0f} USD each)")
    
    print(f"\nCAR PURCHASE:")
    print(f"   Price: ${CAR_CONFIG['purchase_price_usd']:,.0f} USD")
    print(f"   Down Payment: ${CAR_CONFIG['down_payment_usd']:,.0f} USD ({CAR_CONFIG['down_payment_usd']/CAR_CONFIG['purchase_price_usd']*100:.1f}%)")
    print(f"   Loan Amount: ${CAR_CONFIG['loan_amount_usd']:,.0f} USD")
    print(f"   Interest Rate: {CAR_CONFIG['annual_interest_rate']*100:.1f}%")
    print(f"   Loan Term: {CAR_CONFIG['loan_term_years']} years")
    
    print(f"\nBEACH HOUSE INVESTMENT:")
    print(f"   Total Cost: {BEACH_HOUSE_CONFIG['total_cost_pen']:,.0f} PEN")
    print(f"   Down Payment: {BEACH_HOUSE_CONFIG['down_payment_pen']:,.0f} PEN ({BEACH_HOUSE_CONFIG['down_payment_percentage']*100:.0f}%)")
    print(f"   Loan Amount: {BEACH_HOUSE_CONFIG['loan_amount_pen']:,.0f} PEN")
    print(f"   Interest Rate: {BEACH_HOUSE_CONFIG['annual_interest_rate']*100:.1f}%")
    print(f"   Loan Term: {BEACH_HOUSE_CONFIG['loan_term_years']} years")
    print(f"   Construction Complete: Month {BEACH_HOUSE_CONFIG['construction_complete_month']}")
    print(f"   Expected Summer Income: {BEACH_HOUSE_CONFIG['rental_income_min_pen']:,.0f}-{BEACH_HOUSE_CONFIG['rental_income_max_pen']:,.0f} PEN/season")
    
    print(f"\nANALYSIS PERIOD: {FORECAST_MONTHS} months ({FORECAST_MONTHS//12} years)")
    print(f"   Exchange Rate: {USD_TO_PEN_RATE} PEN/USD")
    print(f"   Inflation Rate: {ANALYSIS_OPTIONS['inflation_rate_annual']*100:.1f}%")
    print("=" * 60)

