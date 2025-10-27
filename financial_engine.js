/**
 * Financial Engine V2 - Enhanced with expense categories and income scenarios
 * All calculations run client-side in JavaScript
 */

class LoanCalculator {
    static calculateMonthlyPayment(principal, annualRate, years) {
        if (annualRate === 0) {
            return principal / (years * 12);
        }
        
        const monthlyRate = annualRate / 12;
        const numPayments = years * 12;
        
        const payment = principal * (monthlyRate * Math.pow(1 + monthlyRate, numPayments)) / 
                       (Math.pow(1 + monthlyRate, numPayments) - 1);
        return payment;
    }
    
    static generateAmortizationSchedule(principal, annualRate, years, extraPayment = 0, startMonth = 0) {
        const monthlyPayment = this.calculateMonthlyPayment(principal, annualRate, years);
        const monthlyRate = annualRate / 12;
        
        const schedule = [];
        let balance = principal;
        let totalInterest = 0;
        let month = startMonth;
        
        while (balance > 0.01) {
            const interestPayment = balance * monthlyRate;
            let principalPayment = monthlyPayment - interestPayment + extraPayment;
            
            let totalPayment;
            if (principalPayment > balance) {
                principalPayment = balance;
                totalPayment = balance + interestPayment;
            } else {
                totalPayment = monthlyPayment + extraPayment;
            }
            
            balance -= principalPayment;
            totalInterest += interestPayment;
            
            schedule.push({
                month: month,
                payment: totalPayment,
                principal: principalPayment,
                interest: interestPayment,
                balance: Math.max(0, balance),
                totalInterest: totalInterest
            });
            
            month++;
            
            if (month > startMonth + years * 12 + 120) {
                break;
            }
        }
        
        return schedule;
    }
}

class FinancialProjection {
    constructor(config) {
        this.config = config;
        this.monthlyData = [];
        
        this.initialSavingsPEN = config.savingsUSD * config.usdToPenRate;
        this.currentSavings = this.initialSavingsPEN;
        
        this.carLoanSchedule = null;
        this.beachHouseLoanSchedule = null;
    }
    
    runProjection() {
        const config = this.config;
        
        // Generate loan schedules
        if (config.buyCar) {
            const carLoanPEN = config.car.loanAmountUSD * config.usdToPenRate;
            this.carLoanSchedule = LoanCalculator.generateAmortizationSchedule(
                carLoanPEN,
                config.car.annualInterestRate,
                config.car.loanTermYears,
                config.car.extraMonthlyPaymentPEN,
                config.car.purchaseMonth
            );
        }
        
        if (config.buildBeachHouse) {
            this.beachHouseLoanSchedule = LoanCalculator.generateAmortizationSchedule(
                config.beachHouse.loanAmountPEN,
                config.beachHouse.annualInterestRate,
                config.beachHouse.loanTermYears,
                config.beachHouse.extraMonthlyPaymentPEN,
                config.beachHouse.constructionCompleteMonth
            );
        }
        
        const businessMonths = this.getBusinessIncomeMonths();
        
        this.monthlyData = [];
        this.currentSavings = this.initialSavingsPEN;
        
        for (let month = 0; month < config.forecastMonths; month++) {
            const monthData = this.calculateMonth(month, businessMonths);
            this.monthlyData.push(monthData);
            this.currentSavings = monthData.endingSavings;
        }
        
        return this.monthlyData;
    }
    
    getBusinessIncomeMonths() {
        const config = this.config;
        let monthsPerYear = config.businessIncomeMonthsPerYear;
        
        // Adjust based on income scenario
        if (config.incomeScenario === 'optimistic') {
            monthsPerYear = Math.min(12, monthsPerYear + 1);
        } else if (config.incomeScenario === 'pessimistic') {
            monthsPerYear = Math.max(0, monthsPerYear - 1);
        }
        
        const likelyMonths = [2, 3, 4, 5, 6, 7, 8, 9, 10, 11];
        return likelyMonths.slice(0, monthsPerYear);
    }
    
    getMastersPaymentMonths() {
        const config = this.config;
        const months = [];
        for (let i = 0; i < config.masters.classesRemaining; i++) {
            const month = i * config.masters.paymentFrequencyMonths;
            if (month < config.forecastMonths) {
                months.push(month);
            }
        }
        return months;
    }
    
    calculateMonth(month, businessMonths) {
        const config = this.config;
        const monthOfYear = (month % 12);
        
        // ========== INCOME ==========
        const salary = config.monthlySalaryPEN;
        
        // Business income based on scenario
        let business = 0;
        if (businessMonths.includes(monthOfYear)) {
            if (config.incomeScenario === 'optimistic') {
                business = config.businessIncomeMaxPEN;
            } else if (config.incomeScenario === 'pessimistic') {
                business = config.businessIncomeMinPEN;
            } else {
                business = config.businessIncomeAvgPEN;
            }
        }
        
        const savingsInterest = this.currentSavings * (config.savingsInterestRateAnnual / 12);
        
        // Beach house rental
        let beachRental = 0;
        if (config.buildBeachHouse && month >= config.beachHouse.firstRentalMonth) {
            const rentalMonths = [11, 0, 1];
            if (rentalMonths.includes(monthOfYear)) {
                if (config.incomeScenario === 'optimistic') {
                    beachRental = config.beachHouse.rentalIncomeMaxPEN / 3;
                } else if (config.incomeScenario === 'pessimistic') {
                    beachRental = config.beachHouse.rentalIncomeMinPEN / 3;
                } else {
                    beachRental = config.beachHouse.rentalIncomeAvgPEN / 3;
                }
            }
        }
        
        const totalIncome = salary + business + savingsInterest + beachRental;
        
        // ========== EXPENSES (with categories) ==========
        const entertainmentExpenses = config.entertainmentDiningGymPEN;
        const flexExpenses = config.flexBudgetPEN;
        const baseExpenses = entertainmentExpenses + flexExpenses;
        
        // Additional savings is expense reduction
        const additionalSavings = config.additionalSavingsTargetPEN;
        
        const mastersMonths = this.getMastersPaymentMonths();
        const mastersExpense = mastersMonths.includes(month) ? 
            (config.masters.costPerClassUSD * config.usdToPenRate) : 0;
        
        let beachMaintenance = 0;
        if (config.buildBeachHouse && month >= config.beachHouse.constructionCompleteMonth) {
            const annualMaintenance = config.beachHouse.totalCostPEN * 
                config.beachHouse.annualMaintenancePercentage;
            beachMaintenance = annualMaintenance / 12;
            beachMaintenance += config.beachHouse.propertyTaxAnnualPEN / 12;
        }
        
        // ========== LOAN PAYMENTS ==========
        let carPayment = 0, carInterest = 0, carPrincipal = 0, carBalance = 0;
        if (config.buyCar && this.carLoanSchedule) {
            const loanData = this.carLoanSchedule.find(item => item.month === month);
            if (loanData) {
                carPayment = loanData.payment;
                carInterest = loanData.interest;
                carPrincipal = loanData.principal;
                carBalance = loanData.balance;
            }
        }
        
        let beachHousePayment = 0, beachHouseInterest = 0, beachHousePrincipal = 0, beachHouseBalance = 0;
        if (config.buildBeachHouse && this.beachHouseLoanSchedule) {
            const loanData = this.beachHouseLoanSchedule.find(item => item.month === month);
            if (loanData) {
                beachHousePayment = loanData.payment;
                beachHouseInterest = loanData.interest;
                beachHousePrincipal = loanData.principal;
                beachHouseBalance = loanData.balance;
            }
        }
        
        const totalExpenses = baseExpenses + mastersExpense + beachMaintenance + 
                             carPayment + beachHousePayment - additionalSavings;
        
        // ========== ONE-TIME COSTS ==========
        let oneTimeCosts = 0;
        
        if (config.buyCar && month === config.car.purchaseMonth) {
            oneTimeCosts += config.car.downPaymentUSD * config.usdToPenRate;
        }
        
        if (config.buildBeachHouse && month === config.beachHouse.constructionCompleteMonth) {
            oneTimeCosts += config.beachHouse.downPaymentPEN;
        }
        
        // ========== CALCULATE SAVINGS ==========
        const netCashFlow = totalIncome - totalExpenses - oneTimeCosts;
        const endingSavings = this.currentSavings + netCashFlow;
        
        // ========== NET WORTH ==========
        let assets = endingSavings;
        if (config.buildBeachHouse && month >= config.beachHouse.constructionCompleteMonth) {
            const monthsOwned = month - config.beachHouse.constructionCompleteMonth;
            const appreciation = Math.pow(1 + config.inflationRateAnnual / 12, monthsOwned);
            assets += config.beachHouse.totalCostPEN * appreciation;
        }
        
        const liabilities = carBalance + beachHouseBalance;
        const netWorth = assets - liabilities;
        
        // ========== DEBT-TO-INCOME RATIO ==========
        const monthlyDebtPayments = carPayment + beachHousePayment;
        const debtToIncomeRatio = totalIncome > 0 ? (monthlyDebtPayments / totalIncome) : 0;
        
        return {
            month,
            salary,
            businessIncome: business,
            savingsInterest,
            beachRentalIncome: beachRental,
            totalIncome,
            entertainmentExpenses,
            flexExpenses,
            baseExpenses,
            mastersExpense,
            beachMaintenance,
            carPayment,
            carInterest,
            carPrincipal,
            carBalance,
            beachHousePayment,
            beachHouseInterest,
            beachHousePrincipal,
            beachHouseBalance,
            totalExpenses,
            oneTimeCosts,
            netCashFlow,
            endingSavings,
            assets,
            liabilities,
            netWorth,
            debtToIncomeRatio,
            totalDebt: carBalance + beachHouseBalance,
            monthlyDebtPayments
        };
    }
}

class KPICalculator {
    static calculateDebtToIncome(monthlyData) {
        const ratios = monthlyData.map(m => m.debtToIncomeRatio);
        const avgRatio = ratios.reduce((a, b) => a + b, 0) / ratios.length;
        const maxRatio = Math.max(...ratios);
        const currentRatio = ratios.length > 0 ? ratios[0] : 0;
        
        return { avg: avgRatio, max: maxRatio, current: currentRatio };
    }
    
    static calculatePaybackPeriod(monthlyData, loanType) {
        const balanceKey = loanType === 'car' ? 'carBalance' : 'beachHouseBalance';
        
        for (let i = 0; i < monthlyData.length; i++) {
            if (monthlyData[i][balanceKey] <= 0 && i > 0) {
                return i;
            }
        }
        return null;
    }
    
    static calculateTotalInterest(monthlyData, loanType) {
        const interestKey = loanType === 'car' ? 'carInterest' : 'beachHouseInterest';
        return monthlyData.reduce((sum, m) => sum + m[interestKey], 0);
    }
    
    static calculateMonthlyPayment(monthlyData, loanType) {
        const paymentKey = loanType === 'car' ? 'carPayment' : 'beachHousePayment';
        const interestKey = loanType === 'car' ? 'carInterest' : 'beachHouseInterest';
        const principalKey = loanType === 'car' ? 'carPrincipal' : 'beachHousePrincipal';
        
        // Get average monthly payment (when loan is active)
        const activeMonths = monthlyData.filter(m => m[paymentKey] > 0);
        if (activeMonths.length === 0) return null;
        
        const avgPayment = activeMonths.reduce((sum, m) => sum + m[paymentKey], 0) / activeMonths.length;
        const avgInterest = activeMonths.reduce((sum, m) => sum + m[interestKey], 0) / activeMonths.length;
        const avgPrincipal = activeMonths.reduce((sum, m) => sum + m[principalKey], 0) / activeMonths.length;
        
        return {
            total: avgPayment,
            interest: avgInterest,
            principal: avgPrincipal
        };
    }
    
    static calculateBreakEven(monthlyData, initialInvestment) {
        let cumulativeProfit = 0;
        
        for (let i = 0; i < monthlyData.length; i++) {
            const m = monthlyData[i];
            cumulativeProfit += m.beachRentalIncome - m.beachMaintenance - m.beachHouseInterest;
            
            if (cumulativeProfit >= initialInvestment) {
                return i;
            }
        }
        return null;
    }
    
    static calculateLiquidity(monthlyData) {
        const minSavings = Math.min(...monthlyData.map(m => m.endingSavings));
        const avgSavings = monthlyData.reduce((sum, m) => sum + m.endingSavings, 0) / monthlyData.length;
        const finalSavings = monthlyData[monthlyData.length - 1].endingSavings;
        
        const avgExpenses = monthlyData.reduce((sum, m) => sum + m.totalExpenses, 0) / monthlyData.length;
        const monthsCovered = avgExpenses > 0 ? minSavings / avgExpenses : 0;
        
        return {
            min: minSavings,
            avg: avgSavings,
            final: finalSavings,
            monthsCovered
        };
    }
}

function runAllScenarios(config) {
    const scenarios = [
        { name: 'Baseline (No Investments)', key: 'baseline', buyCar: false, buildBeachHouse: false },
        { name: 'Car Purchase Only', key: 'car_only', buyCar: true, buildBeachHouse: false },
        { name: 'Beach House Only', key: 'beach_house_only', buyCar: false, buildBeachHouse: true },
        { name: 'Both Investments', key: 'both', buyCar: true, buildBeachHouse: true }
    ];
    
    const results = {};
    
    scenarios.forEach(scenario => {
        const scenarioConfig = {
            ...config,
            buyCar: scenario.buyCar,
            buildBeachHouse: scenario.buildBeachHouse
        };
        
        const projection = new FinancialProjection(scenarioConfig);
        const data = projection.runProjection();
        
        const debtToIncome = KPICalculator.calculateDebtToIncome(data);
        const liquidity = KPICalculator.calculateLiquidity(data);
        
        let carPayback = null, carInterest = 0, carMonthlyPayment = null;
        if (scenario.buyCar) {
            carPayback = KPICalculator.calculatePaybackPeriod(data, 'car');
            carInterest = KPICalculator.calculateTotalInterest(data, 'car');
            carMonthlyPayment = KPICalculator.calculateMonthlyPayment(data, 'car');
        }
        
        let beachPayback = null, beachInterest = 0, beachMonthlyPayment = null, breakEven = null;
        if (scenario.buildBeachHouse) {
            beachPayback = KPICalculator.calculatePaybackPeriod(data, 'beachHouse');
            beachInterest = KPICalculator.calculateTotalInterest(data, 'beachHouse');
            beachMonthlyPayment = KPICalculator.calculateMonthlyPayment(data, 'beachHouse');
            breakEven = KPICalculator.calculateBreakEven(data, config.beachHouse.totalCostPEN);
        }
        
        results[scenario.key] = {
            name: scenario.name,
            data: data,
            kpis: {
                debtToIncome,
                liquidity,
                carPayback,
                carInterest,
                carMonthlyPayment,
                beachPayback,
                beachInterest,
                beachMonthlyPayment,
                breakEven,
                finalNetWorth: data[data.length - 1].netWorth
            }
        };
    });
    
    return results;
}

