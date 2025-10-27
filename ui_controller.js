/**
 * UI Controller V2 - Enhanced with comparison mode and insights
 */

class UIController {
    constructor() {
        this.config = this.getDefaultConfig();
        this.comparisonConfig = null; // For side-by-side comparison
        this.results = null;
        this.comparisonResults = null;
        this.activeScenarios = ['baseline', 'car_only', 'beach_house_only', 'both'];
        this.comparisonMode = false;
    }
    
    getDefaultConfig() {
        return {
            savingsUSD: 35000,
            monthlySalaryPEN: 2700,
            businessIncomeMinPEN: 1000,
            businessIncomeMaxPEN: 3000,
            businessIncomeAvgPEN: 2000,
            businessIncomeMonthsPerYear: 7,
            
            // Expense categories
            entertainmentDiningGymPEN: 1000,
            flexBudgetPEN: 500,
            additionalSavingsTargetPEN: 0,
            
            savingsInterestRateAnnual: 0.002,
            incomeScenario: 'average',
            
            masters: {
                costPerClassUSD: 1000,
                paymentFrequencyMonths: 4,
                classesRemaining: 10
            },
            
            car: {
                purchasePriceUSD: 13500,
                downPaymentUSD: 6000,
                loanAmountUSD: 7500,
                annualInterestRate: 0.12,
                loanTermYears: 8,
                extraMonthlyPaymentPEN: 0,
                purchaseMonth: 0
            },
            
            beachHouse: {
                totalCostPEN: 100000,
                downPaymentPercentage: 0.30,
                downPaymentPEN: 30000,
                loanAmountPEN: 70000,
                annualInterestRate: 0.085,
                loanTermYears: 10,
                extraMonthlyPaymentPEN: 0,
                constructionCompleteMonth: 14,
                firstRentalMonth: 16,
                rentalIncomeMinPEN: 15000,
                rentalIncomeMaxPEN: 20000,
                rentalIncomeAvgPEN: 17500,
                annualMaintenancePercentage: 0.05,
                propertyTaxAnnualPEN: 1000
            },
            
            usdToPenRate: 3.75,
            inflationRateAnnual: 0.03,
            forecastMonths: 60,
            
            buyCar: false,
            buildBeachHouse: false
        };
    }
    
    initializeEventListeners() {
        const inputs = document.querySelectorAll('input, select');
        
        inputs.forEach(input => {
            input.addEventListener('change', () => this.handleInputChange());
            input.addEventListener('input', () => {
                clearTimeout(this.inputTimeout);
                this.inputTimeout = setTimeout(() => this.handleInputChange(), 300);
            });
        });
        
        document.getElementById('resetBtn')?.addEventListener('click', () => this.resetToDefaults());
        document.getElementById('comparisonBtn')?.addEventListener('click', () => this.toggleComparison());
        document.getElementById('copyToComparisonBtn')?.addEventListener('click', () => this.copyToComparison());
        
        const scenarioCheckboxes = document.querySelectorAll('.scenario-toggle');
        scenarioCheckboxes.forEach(checkbox => {
            checkbox.addEventListener('change', () => this.handleScenarioToggle());
        });
        
        const collapsibles = document.querySelectorAll('.collapsible-header');
        collapsibles.forEach(header => {
            header.addEventListener('click', () => this.toggleSection(header));
        });
    }
    
    handleInputChange() {
        this.config = this.readAllInputs();
        if (this.comparisonMode) {
            this.comparisonConfig = this.readAllInputs('comparison');
        }
        this.validateInputs();
        this.recalculate();
    }
    
    readAllInputs(prefix = '') {
        const config = { ...this.getDefaultConfig() };
        const idPrefix = prefix ? prefix + '-' : '';
        
        config.savingsUSD = this.getInputValue(idPrefix + 'savingsUSD', 35000);
        config.monthlySalaryPEN = this.getInputValue(idPrefix + 'monthlySalaryPEN', 2700);
        config.businessIncomeAvgPEN = this.getInputValue(idPrefix + 'businessIncomeAvgPEN', 2000);
        config.businessIncomeMinPEN = this.getInputValue(idPrefix + 'businessIncomeMinPEN', 1000);
        config.businessIncomeMaxPEN = this.getInputValue(idPrefix + 'businessIncomeMaxPEN', 3000);
        config.businessIncomeMonthsPerYear = this.getInputValue(idPrefix + 'businessIncomeMonthsPerYear', 7);
        
        config.entertainmentDiningGymPEN = this.getInputValue(idPrefix + 'entertainmentDiningGymPEN', 1000);
        config.flexBudgetPEN = this.getInputValue(idPrefix + 'flexBudgetPEN', 500);
        config.additionalSavingsTargetPEN = this.getInputValue(idPrefix + 'additionalSavingsTargetPEN', 0);
        
        const incomeScenarioEl = document.getElementById(idPrefix + 'incomeScenario');
        config.incomeScenario = incomeScenarioEl ? incomeScenarioEl.value : 'average';
        
        config.masters.costPerClassUSD = this.getInputValue(idPrefix + 'mastersCostUSD', 1000);
        config.masters.classesRemaining = this.getInputValue(idPrefix + 'mastersClassesRemaining', 10);
        
        config.car.purchasePriceUSD = this.getInputValue(idPrefix + 'carPriceUSD', 13500);
        config.car.downPaymentUSD = this.getInputValue(idPrefix + 'carDownPaymentUSD', 6000);
        config.car.loanAmountUSD = config.car.purchasePriceUSD - config.car.downPaymentUSD;
        config.car.annualInterestRate = this.getInputValue(idPrefix + 'carInterestRate', 12) / 100;
        config.car.loanTermYears = this.getInputValue(idPrefix + 'carLoanTermYears', 8);
        config.car.extraMonthlyPaymentPEN = this.getInputValue(idPrefix + 'carExtraPaymentPEN', 0);
        config.car.purchaseMonth = this.getInputValue(idPrefix + 'carPurchaseMonth', 0);
        
        config.beachHouse.totalCostPEN = this.getInputValue(idPrefix + 'beachHouseCostPEN', 100000);
        config.beachHouse.downPaymentPercentage = this.getInputValue(idPrefix + 'beachHouseDownPaymentPct', 30) / 100;
        config.beachHouse.downPaymentPEN = config.beachHouse.totalCostPEN * config.beachHouse.downPaymentPercentage;
        config.beachHouse.loanAmountPEN = config.beachHouse.totalCostPEN - config.beachHouse.downPaymentPEN;
        config.beachHouse.annualInterestRate = this.getInputValue(idPrefix + 'beachHouseInterestRate', 8.5) / 100;
        config.beachHouse.loanTermYears = this.getInputValue(idPrefix + 'beachHouseLoanTermYears', 10);
        config.beachHouse.extraMonthlyPaymentPEN = this.getInputValue(idPrefix + 'beachHouseExtraPaymentPEN', 0);
        config.beachHouse.constructionCompleteMonth = this.getInputValue(idPrefix + 'beachHouseConstructionMonth', 14);
        config.beachHouse.rentalIncomeAvgPEN = this.getInputValue(idPrefix + 'beachHouseRentalIncomePEN', 17500);
        
        config.usdToPenRate = this.getInputValue(idPrefix + 'usdToPenRate', 3.75);
        
        return config;
    }
    
    getInputValue(id, defaultValue) {
        const input = document.getElementById(id);
        if (!input) return defaultValue;
        
        const value = parseFloat(input.value);
        return isNaN(value) ? defaultValue : value;
    }
    
    validateInputs() {
        const inputs = document.querySelectorAll('input[type="number"]');
        inputs.forEach(input => {
            const value = parseFloat(input.value);
            if (value < 0) {
                input.classList.add('invalid');
            } else {
                input.classList.remove('invalid');
            }
        });
        
        if (this.config.car.downPaymentUSD > this.config.car.purchasePriceUSD) {
            this.showWarning('Car down payment cannot exceed purchase price');
        }
    }
    
    showWarning(message) {
        let warningEl = document.getElementById('validationWarning');
        if (!warningEl) {
            warningEl = document.createElement('div');
            warningEl.id = 'validationWarning';
            warningEl.className = 'warning-message';
            document.querySelector('.input-panel').prepend(warningEl);
        }
        warningEl.textContent = message;
        warningEl.style.display = 'block';
        
        setTimeout(() => {
            warningEl.style.display = 'none';
        }, 5000);
    }
    
    recalculate() {
        try {
            this.showLoading(true);
            
            this.results = runAllScenarios(this.config);
            
            if (this.comparisonMode && this.comparisonConfig) {
                this.comparisonResults = runAllScenarios(this.comparisonConfig);
            }
            
            this.updateKPIs();
            this.updateInsights();
            updateAllCharts(this.results, this.activeScenarios, this.comparisonResults, this.comparisonMode);
            
            this.showLoading(false);
        } catch (error) {
            console.error('Calculation error:', error);
            this.showWarning('Error in calculations. Please check your inputs.');
            this.showLoading(false);
        }
    }
    
    updateKPIs() {
        if (!this.results) return;
        
        Object.keys(this.results).forEach(scenarioKey => {
            const result = this.results[scenarioKey];
            const kpis = result.kpis;
            
            // Debt-to-Income
            const dtiEl = document.getElementById(`dti-${scenarioKey}`);
            if (dtiEl) {
                const dtiPct = (kpis.debtToIncome.avg * 100).toFixed(1);
                dtiEl.textContent = `${dtiPct}%`;
                
                if (kpis.debtToIncome.avg < 0.30) {
                    dtiEl.className = 'kpi-value good';
                } else if (kpis.debtToIncome.avg < 0.40) {
                    dtiEl.className = 'kpi-value warning';
                } else {
                    dtiEl.className = 'kpi-value danger';
                }
            }
            
            // Liquidity
            const liquidityEl = document.getElementById(`liquidity-${scenarioKey}`);
            if (liquidityEl) {
                liquidityEl.textContent = `PEN ${this.formatNumber(kpis.liquidity.min)}`;
                
                if (kpis.liquidity.monthsCovered >= 6) {
                    liquidityEl.className = 'kpi-value good';
                } else if (kpis.liquidity.monthsCovered >= 3) {
                    liquidityEl.className = 'kpi-value warning';
                } else {
                    liquidityEl.className = 'kpi-value danger';
                }
            }
            
            // Monthly Payments
            const carPaymentEl = document.getElementById(`car-payment-${scenarioKey}`);
            if (carPaymentEl && kpis.carMonthlyPayment) {
                const payment = kpis.carMonthlyPayment;
                carPaymentEl.innerHTML = `
                    <strong>PEN ${this.formatNumber(payment.total)}</strong><br>
                    <small>P: ${this.formatNumber(payment.principal)} | I: ${this.formatNumber(payment.interest)}</small>
                `;
            } else if (carPaymentEl) {
                carPaymentEl.textContent = 'N/A';
            }
            
            const beachPaymentEl = document.getElementById(`beach-payment-${scenarioKey}`);
            if (beachPaymentEl && kpis.beachMonthlyPayment) {
                const payment = kpis.beachMonthlyPayment;
                beachPaymentEl.innerHTML = `
                    <strong>PEN ${this.formatNumber(payment.total)}</strong><br>
                    <small>P: ${this.formatNumber(payment.principal)} | I: ${this.formatNumber(payment.interest)}</small>
                `;
            } else if (beachPaymentEl) {
                beachPaymentEl.textContent = 'N/A';
            }
            
            // Payback & Break-even
            const carPaybackEl = document.getElementById(`car-payback-${scenarioKey}`);
            if (carPaybackEl) {
                if (kpis.carPayback) {
                    const years = (kpis.carPayback / 12).toFixed(1);
                    carPaybackEl.textContent = `${years} years`;
                } else {
                    carPaybackEl.textContent = 'N/A';
                }
            }
            
            const breakEvenEl = document.getElementById(`breakeven-${scenarioKey}`);
            if (breakEvenEl) {
                if (kpis.breakEven) {
                    const years = (kpis.breakEven / 12).toFixed(1);
                    breakEvenEl.textContent = `${years} years`;
                } else if (result.name.includes('Beach')) {
                    breakEvenEl.textContent = '>5 years';
                } else {
                    breakEvenEl.textContent = 'N/A';
                }
            }
            
            const netWorthEl = document.getElementById(`networth-${scenarioKey}`);
            if (netWorthEl) {
                netWorthEl.textContent = `PEN ${this.formatNumber(kpis.finalNetWorth)}`;
            }
        });
    }
    
    updateInsights() {
        const insightsPanel = document.getElementById('insightsPanel');
        if (!insightsPanel || !this.results) return;
        
        const insights = this.generateInsights();
        insightsPanel.innerHTML = insights;
    }
    
    generateInsights() {
        const results = this.results;
        let html = '<h3>💡 Key Insights & Recommendations</h3>';
        
        // Find best scenario
        const bestScenario = Object.keys(results).reduce((best, key) => {
            return results[key].kpis.finalNetWorth > results[best].kpis.finalNetWorth ? key : best;
        }, 'baseline');
        
        html += `<div class="insight good">
            <strong>Best Net Worth:</strong> ${results[bestScenario].name} 
            (PEN ${this.formatNumber(results[bestScenario].kpis.finalNetWorth)})
        </div>`;
        
        // Check liquidity risks
        const riskyScenarios = [];
        Object.keys(results).forEach(key => {
            if (results[key].kpis.liquidity.min < 5000) {
                riskyScenarios.push(results[key].name);
            }
        });
        
        if (riskyScenarios.length > 0) {
            html += `<div class="insight warning">
                <strong>⚠️ Liquidity Warning:</strong> ${riskyScenarios.join(', ')} 
                have low savings (<5000 PEN) at some point. Consider increasing emergency fund or reducing expenses.
            </div>`;
        }
        
        // Debt-to-income warnings
        Object.keys(results).forEach(key => {
            const dti = results[key].kpis.debtToIncome.avg;
            if (dti > 0.40) {
                html += `<div class="insight danger">
                    <strong>🚨 High Debt Burden:</strong> ${results[key].name} 
                    has ${(dti * 100).toFixed(1)}% debt-to-income ratio. This is risky!
                </div>`;
            }
        });
        
        // Beach house analysis
        if (results.beach_house_only) {
            const breakEven = results.beach_house_only.kpis.breakEven;
            if (breakEven && breakEven < 60) {
                html += `<div class="insight good">
                    <strong>🏖️ Beach House ROI:</strong> Break-even in ${(breakEven / 12).toFixed(1)} years. 
                    This is a good investment!
                </div>`;
            } else {
                html += `<div class="insight warning">
                    <strong>🏖️ Beach House ROI:</strong> Break-even not reached in 5 years. 
                    Consider increasing rental income or reducing costs.
                </div>`;
            }
        }
        
        // Comparison insights
        if (this.comparisonMode && this.comparisonResults) {
            const diff = results.both.kpis.finalNetWorth - this.comparisonResults.both.kpis.finalNetWorth;
            html += `<div class="insight info">
                <strong>📊 Comparison:</strong> Scenario A vs B difference: PEN ${this.formatNumber(Math.abs(diff))} 
                ${diff > 0 ? '(A is better)' : '(B is better)'}
            </div>`;
        }
        
        return html;
    }
    
    formatNumber(num) {
        return Math.round(num).toLocaleString('en-US');
    }
    
    showLoading(show) {
        const loader = document.getElementById('loader');
        if (loader) {
            loader.style.display = show ? 'block' : 'none';
        }
    }
    
    resetToDefaults() {
        this.config = this.getDefaultConfig();
        this.populateInputs();
        this.recalculate();
    }
    
    toggleComparison() {
        this.comparisonMode = !this.comparisonMode;
        const comparisonPanel = document.getElementById('comparisonPanel');
        const btn = document.getElementById('comparisonBtn');
        
        if (comparisonPanel && btn) {
            if (this.comparisonMode) {
                comparisonPanel.style.display = 'block';
                btn.textContent = 'Hide Comparison';
                this.comparisonConfig = { ...this.config };
                this.populateInputs('comparison');
            } else {
                comparisonPanel.style.display = 'none';
                btn.textContent = 'Compare Scenarios';
                this.comparisonConfig = null;
                this.comparisonResults = null;
            }
        }
        
        this.recalculate();
    }
    
    copyToComparison() {
        if (this.comparisonMode) {
            this.comparisonConfig = { ...this.config };
            this.populateInputs('comparison');
            this.recalculate();
        }
    }
    
    populateInputs(prefix = '') {
        const config = prefix === 'comparison' ? this.comparisonConfig : this.config;
        if (!config) return;
        
        const idPrefix = prefix ? prefix + '-' : '';
        
        this.setInputValue(idPrefix + 'savingsUSD', config.savingsUSD);
        this.setInputValue(idPrefix + 'monthlySalaryPEN', config.monthlySalaryPEN);
        this.setInputValue(idPrefix + 'businessIncomeAvgPEN', config.businessIncomeAvgPEN);
        this.setInputValue(idPrefix + 'businessIncomeMonthsPerYear', config.businessIncomeMonthsPerYear);
        
        this.setInputValue(idPrefix + 'entertainmentDiningGymPEN', config.entertainmentDiningGymPEN);
        this.setInputValue(idPrefix + 'flexBudgetPEN', config.flexBudgetPEN);
        this.setInputValue(idPrefix + 'additionalSavingsTargetPEN', config.additionalSavingsTargetPEN);
        
        this.setInputValue(idPrefix + 'mastersCostUSD', config.masters.costPerClassUSD);
        this.setInputValue(idPrefix + 'mastersClassesRemaining', config.masters.classesRemaining);
        
        this.setInputValue(idPrefix + 'carPriceUSD', config.car.purchasePriceUSD);
        this.setInputValue(idPrefix + 'carDownPaymentUSD', config.car.downPaymentUSD);
        this.setInputValue(idPrefix + 'carInterestRate', config.car.annualInterestRate * 100);
        this.setInputValue(idPrefix + 'carLoanTermYears', config.car.loanTermYears);
        this.setInputValue(idPrefix + 'carExtraPaymentPEN', config.car.extraMonthlyPaymentPEN);
        this.setInputValue(idPrefix + 'carPurchaseMonth', config.car.purchaseMonth);
        
        this.setInputValue(idPrefix + 'beachHouseCostPEN', config.beachHouse.totalCostPEN);
        this.setInputValue(idPrefix + 'beachHouseDownPaymentPct', config.beachHouse.downPaymentPercentage * 100);
        this.setInputValue(idPrefix + 'beachHouseInterestRate', config.beachHouse.annualInterestRate * 100);
        this.setInputValue(idPrefix + 'beachHouseLoanTermYears', config.beachHouse.loanTermYears);
        this.setInputValue(idPrefix + 'beachHouseExtraPaymentPEN', config.beachHouse.extraMonthlyPaymentPEN);
        this.setInputValue(idPrefix + 'beachHouseConstructionMonth', config.beachHouse.constructionCompleteMonth);
        this.setInputValue(idPrefix + 'beachHouseRentalIncomePEN', config.beachHouse.rentalIncomeAvgPEN);
        
        this.setInputValue(idPrefix + 'usdToPenRate', config.usdToPenRate);
        
        const incomeScenarioEl = document.getElementById(idPrefix + 'incomeScenario');
        if (incomeScenarioEl) {
            incomeScenarioEl.value = config.incomeScenario;
        }
    }
    
    setInputValue(id, value) {
        const input = document.getElementById(id);
        if (input) {
            input.value = value;
        }
    }
    
    handleScenarioToggle() {
        this.activeScenarios = [];
        const checkboxes = document.querySelectorAll('.scenario-toggle:checked');
        checkboxes.forEach(cb => {
            this.activeScenarios.push(cb.value);
        });
        
        if (this.results) {
            updateAllCharts(this.results, this.activeScenarios, this.comparisonResults, this.comparisonMode);
        }
    }
    
    toggleSection(header) {
        const content = header.nextElementSibling;
        const icon = header.querySelector('.collapse-icon');
        
        if (content.style.display === 'none') {
            content.style.display = 'block';
            if (icon) icon.textContent = '▼';
        } else {
            content.style.display = 'none';
            if (icon) icon.textContent = '▶';
        }
    }
    
    initialize() {
        this.populateInputs();
        this.initializeEventListeners();
        this.recalculate();
    }
}

let uiController;
document.addEventListener('DOMContentLoaded', () => {
    uiController = new UIController();
    uiController.initialize();
});

