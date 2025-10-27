/**
 * Visualizations - Create and update all Plotly charts
 */

const CHART_COLORS = {
    baseline: '#9CA3AF',
    car_only: '#60A5FA',
    beach_house_only: '#F472B6',
    both: '#34D399'
};

const DARK_LAYOUT = {
    paper_bgcolor: '#1a1a1a',
    plot_bgcolor: '#0f0f0f',
    font: { color: '#e0e0e0', family: 'Segoe UI, sans-serif' },
    xaxis: { 
        gridcolor: '#2d2d2d',
        zerolinecolor: '#3a3a3a',
        color: '#a0aec0'
    },
    yaxis: { 
        gridcolor: '#2d2d2d',
        zerolinecolor: '#3a3a3a',
        color: '#a0aec0'
    },
    hovermode: 'x unified',
    hoverlabel: {
        bgcolor: '#2d3748',
        bordercolor: '#4a5568',
        font: { color: '#fff' }
    }
};

const CHART_NAMES = {
    baseline: 'Baseline (No Investments)',
    car_only: 'Car Purchase Only',
    beach_house_only: 'Beach House Only',
    both: 'Both Investments'
};

/**
 * Update all charts with new data
 */
function updateAllCharts(results, activeScenarios, comparisonResults = null, comparisonMode = false) {
    updateDebtVsSavingsChart(results, activeScenarios);
    updateCashFlowHealthChart(results, activeScenarios);
    updateLoanAmortizationChart(results, activeScenarios);
    updateNetWorthChart(results, activeScenarios, comparisonResults, comparisonMode);
    updateBreakEvenChart(results, activeScenarios);
    updateLiquidityChart(results, activeScenarios, comparisonResults, comparisonMode);
}

/**
 * Chart 1: Debt vs Savings Over Time
 */
function updateDebtVsSavingsChart(results, activeScenarios) {
    const traces = [];
    
    activeScenarios.forEach(scenarioKey => {
        const result = results[scenarioKey];
        const data = result.data;
        
        // Savings trace
        traces.push({
            x: data.map(d => d.month),
            y: data.map(d => d.endingSavings),
            name: `${CHART_NAMES[scenarioKey]} - Savings`,
            type: 'scatter',
            mode: 'lines',
            line: { color: CHART_COLORS[scenarioKey], width: 2 },
            fill: 'tozeroy',
            hovertemplate: '<b>%{fullData.name}</b><br>Month: %{x}<br>Savings: PEN %{y:,.0f}<extra></extra>'
        });
        
        // Debt trace (negative for stacked effect)
        traces.push({
            x: data.map(d => d.month),
            y: data.map(d => -d.totalDebt),
            name: `${CHART_NAMES[scenarioKey]} - Debt`,
            type: 'scatter',
            mode: 'lines',
            line: { color: CHART_COLORS[scenarioKey], width: 2, dash: 'dot' },
            fill: 'tozeroy',
            hovertemplate: '<b>%{fullData.name}</b><br>Month: %{x}<br>Debt: PEN %{y:,.0f}<extra></extra>'
        });
    });
    
    const layout = {
        ...DARK_LAYOUT,
        title: { text: 'Savings vs Debt Over Time', font: { size: 18, color: '#fff' } },
        xaxis: { ...DARK_LAYOUT.xaxis, title: 'Month' },
        yaxis: { ...DARK_LAYOUT.yaxis, title: 'Amount (PEN)' },
        showlegend: true,
        legend: { 
            orientation: 'v', 
            x: 1.02, 
            y: 1,
            bgcolor: 'rgba(26, 26, 26, 0.8)',
            bordercolor: '#3a3a3a',
            borderwidth: 1
        }
    };
    
    Plotly.newPlot('debtVsSavingsChart', traces, layout, { responsive: true });
}

/**
 * Chart 2: Monthly Cash Flow Health
 */
function updateCashFlowHealthChart(results, activeScenarios) {
    // Show the first active scenario in detail
    const scenarioKey = activeScenarios[0] || 'baseline';
    const result = results[scenarioKey];
    const data = result.data;
    
    const colors = data.map(d => d.netCashFlow >= 0 ? '#34D399' : '#FC8181');
    
    const trace = {
        x: data.map(d => d.month),
        y: data.map(d => d.netCashFlow),
        type: 'bar',
        marker: { color: colors },
        name: 'Net Cash Flow',
        hovertemplate: 'Month: %{x}<br>Cash Flow: PEN %{y:,.0f}<extra></extra>'
    };
    
    const layout = {
        ...DARK_LAYOUT,
        title: { text: `Monthly Cash Flow Health - ${CHART_NAMES[scenarioKey]}`, font: { size: 18, color: '#fff' } },
        xaxis: { ...DARK_LAYOUT.xaxis, title: 'Month' },
        yaxis: { ...DARK_LAYOUT.yaxis, title: 'Net Cash Flow (PEN)' },
        shapes: [{
            type: 'line',
            x0: 0,
            x1: data.length,
            y0: 0,
            y1: 0,
            line: { color: '#FC8181', width: 2, dash: 'dash' }
        }]
    };
    
    Plotly.newPlot('cashFlowHealthChart', [trace], layout, { responsive: true });
}

/**
 * Chart 3: Loan Amortization Comparison
 */
function updateLoanAmortizationChart(results, activeScenarios) {
    // Show both scenario if active, otherwise first scenario with loans
    let scenarioKey = activeScenarios.includes('both') ? 'both' : 
                      activeScenarios.find(s => s === 'car_only' || s === 'beach_house_only') || 
                      'both';
    
    const result = results[scenarioKey];
    const data = result.data;
    
    const traces = [];
    
    // Car loan traces
    const carData = data.filter(d => d.carBalance > 0);
    if (carData.length > 0) {
        traces.push({
            x: carData.map(d => d.month),
            y: carData.map(d => d.carPrincipal),
            name: 'Car - Principal',
            type: 'bar',
            marker: { color: '#60A5FA' },
            hovertemplate: 'Month: %{x}<br>Principal: PEN %{y:,.0f}<extra></extra>'
        });
        
        traces.push({
            x: carData.map(d => d.month),
            y: carData.map(d => d.carInterest),
            name: 'Car - Interest',
            type: 'bar',
            marker: { color: '#FC8181' },
            hovertemplate: 'Month: %{x}<br>Interest: PEN %{y:,.0f}<extra></extra>'
        });
    }
    
    // Beach house loan traces
    const beachData = data.filter(d => d.beachHouseBalance > 0);
    if (beachData.length > 0) {
        traces.push({
            x: beachData.map(d => d.month),
            y: beachData.map(d => d.beachHousePrincipal),
            name: 'Beach House - Principal',
            type: 'bar',
            marker: { color: '#A78BFA' },
            hovertemplate: 'Month: %{x}<br>Principal: PEN %{y:,.0f}<extra></extra>'
        });
        
        traces.push({
            x: beachData.map(d => d.month),
            y: beachData.map(d => d.beachHouseInterest),
            name: 'Beach House - Interest',
            type: 'bar',
            marker: { color: '#FBBF24' },
            hovertemplate: 'Month: %{x}<br>Interest: PEN %{y:,.0f}<extra></extra>'
        });
    }
    
    const layout = {
        ...DARK_LAYOUT,
        title: { text: `Loan Amortization: Principal vs Interest - ${CHART_NAMES[scenarioKey]}`, font: { size: 18, color: '#fff' } },
        xaxis: { ...DARK_LAYOUT.xaxis, title: 'Month' },
        yaxis: { ...DARK_LAYOUT.yaxis, title: 'Payment (PEN)' },
        barmode: 'stack',
        showlegend: true,
        legend: {
            bgcolor: 'rgba(26, 26, 26, 0.8)',
            bordercolor: '#3a3a3a',
            borderwidth: 1
        }
    };
    
    if (traces.length === 0) {
        traces.push({
            x: [0],
            y: [0],
            type: 'bar',
            marker: { color: '#3a3a3a' }
        });
        layout.annotations = [{
            text: 'No loan data for this scenario',
            xref: 'paper',
            yref: 'paper',
            x: 0.5,
            y: 0.5,
            showarrow: false,
            font: { size: 16, color: '#a0aec0' }
        }];
    }
    
    Plotly.newPlot('loanAmortizationChart', traces, layout, { responsive: true });
}

/**
 * Chart 4: Net Worth Trajectory
 */
function updateNetWorthChart(results, activeScenarios, comparisonResults = null, comparisonMode = false) {
    const traces = [];
    
    activeScenarios.forEach(scenarioKey => {
        const result = results[scenarioKey];
        const data = result.data;
        
        traces.push({
            x: data.map(d => d.month),
            y: data.map(d => d.netWorth),
            name: CHART_NAMES[scenarioKey] + (comparisonMode ? ' (A)' : ''),
            type: 'scatter',
            mode: 'lines',
            line: { color: CHART_COLORS[scenarioKey], width: 3 },
            hovertemplate: '<b>%{fullData.name}</b><br>Month: %{x}<br>Net Worth: PEN %{y:,.0f}<extra></extra>'
        });
    });
    
    // Add comparison traces if in comparison mode
    if (comparisonMode && comparisonResults) {
        activeScenarios.forEach(scenarioKey => {
            const result = comparisonResults[scenarioKey];
            const data = result.data;
            
            traces.push({
                x: data.map(d => d.month),
                y: data.map(d => d.netWorth),
                name: CHART_NAMES[scenarioKey] + ' (B)',
                type: 'scatter',
                mode: 'lines',
                line: { color: CHART_COLORS[scenarioKey], width: 3, dash: 'dash' },
                hovertemplate: '<b>%{fullData.name}</b><br>Month: %{x}<br>Net Worth: PEN %{y:,.0f}<extra></extra>'
            });
        });
    }
    
    const layout = {
        ...DARK_LAYOUT,
        title: { text: 'Net Worth Trajectory Comparison' + (comparisonMode ? ' (Solid: A, Dashed: B)' : ''), font: { size: 18, color: '#fff' } },
        xaxis: { ...DARK_LAYOUT.xaxis, title: 'Month' },
        yaxis: { ...DARK_LAYOUT.yaxis, title: 'Net Worth (PEN)' },
        showlegend: true,
        legend: { 
            orientation: 'h', 
            y: -0.2,
            bgcolor: 'rgba(26, 26, 26, 0.8)',
            bordercolor: '#3a3a3a',
            borderwidth: 1
        }
    };
    
    Plotly.newPlot('netWorthChart', traces, layout, { responsive: true });
}

/**
 * Chart 5: Beach House Break-Even Analysis
 */
function updateBreakEvenChart(results, activeScenarios) {
    // Show scenario with beach house
    let scenarioKey = activeScenarios.find(s => s === 'beach_house_only' || s === 'both') || 'beach_house_only';
    
    const result = results[scenarioKey];
    const data = result.data;
    
    // Calculate cumulative metrics
    let cumulativeRental = 0;
    let cumulativeCosts = 0;
    const cumulativeData = data.map(d => {
        cumulativeRental += d.beachRentalIncome;
        cumulativeCosts += d.beachMaintenance + d.beachHouseInterest;
        return {
            month: d.month,
            cumulativeRental,
            cumulativeCosts,
            cumulativeProfit: cumulativeRental - cumulativeCosts
        };
    });
    
    const traces = [
        {
            x: cumulativeData.map(d => d.month),
            y: cumulativeData.map(d => d.cumulativeRental),
            name: 'Cumulative Rental Income',
            type: 'scatter',
            mode: 'lines',
            line: { color: '#34D399', width: 3 },
            fill: 'tozeroy',
            hovertemplate: 'Month: %{x}<br>Income: PEN %{y:,.0f}<extra></extra>'
        },
        {
            x: cumulativeData.map(d => d.month),
            y: cumulativeData.map(d => d.cumulativeCosts),
            name: 'Cumulative Costs',
            type: 'scatter',
            mode: 'lines',
            line: { color: '#FC8181', width: 3 },
            fill: 'tozeroy',
            hovertemplate: 'Month: %{x}<br>Costs: PEN %{y:,.0f}<extra></extra>'
        },
        {
            x: cumulativeData.map(d => d.month),
            y: cumulativeData.map(d => d.cumulativeProfit),
            name: 'Net Profit',
            type: 'scatter',
            mode: 'lines',
            line: { color: '#60A5FA', width: 3, dash: 'dash' },
            hovertemplate: 'Month: %{x}<br>Profit: PEN %{y:,.0f}<extra></extra>'
        }
    ];
    
    const layout = {
        ...DARK_LAYOUT,
        title: { text: `Beach House Investment Analysis - ${CHART_NAMES[scenarioKey]}`, font: { size: 18, color: '#fff' } },
        xaxis: { ...DARK_LAYOUT.xaxis, title: 'Month' },
        yaxis: { ...DARK_LAYOUT.yaxis, title: 'Cumulative Amount (PEN)' },
        showlegend: true,
        legend: {
            bgcolor: 'rgba(26, 26, 26, 0.8)',
            bordercolor: '#3a3a3a',
            borderwidth: 1
        }
    };
    
    // Add break-even line if available
    const breakEven = result.kpis.breakEven;
    if (breakEven) {
        layout.shapes = [{
            type: 'line',
            x0: breakEven,
            x1: breakEven,
            y0: 0,
            y1: Math.max(...cumulativeData.map(d => d.cumulativeRental)),
            line: { color: '#F6AD55', width: 2, dash: 'dash' }
        }];
        layout.annotations = [{
            x: breakEven,
            y: Math.max(...cumulativeData.map(d => d.cumulativeRental)) * 0.9,
            text: `Break-Even<br>Month ${breakEven}`,
            showarrow: true,
            arrowhead: 2,
            ax: 40,
            ay: -40,
            bgcolor: '#F6AD55',
            font: { color: '#1a1a1a', size: 12 }
        }];
    }
    
    Plotly.newPlot('breakEvenChart', traces, layout, { responsive: true });
}

/**
 * Chart 6: Liquidity Forecast
 */
function updateLiquidityChart(results, activeScenarios, comparisonResults = null, comparisonMode = false) {
    const traces = [];
    
    activeScenarios.forEach(scenarioKey => {
        const result = results[scenarioKey];
        const data = result.data;
        
        traces.push({
            x: data.map(d => d.month),
            y: data.map(d => d.endingSavings),
            name: CHART_NAMES[scenarioKey] + (comparisonMode ? ' (A)' : ''),
            type: 'scatter',
            mode: 'lines',
            line: { color: CHART_COLORS[scenarioKey], width: 2 },
            fill: 'tozeroy',
            hovertemplate: '<b>%{fullData.name}</b><br>Month: %{x}<br>Liquid Savings: PEN %{y:,.0f}<extra></extra>'
        });
    });
    
    // Add comparison traces
    if (comparisonMode && comparisonResults) {
        activeScenarios.forEach(scenarioKey => {
            const result = comparisonResults[scenarioKey];
            const data = result.data;
            
            traces.push({
                x: data.map(d => d.month),
                y: data.map(d => d.endingSavings),
                name: CHART_NAMES[scenarioKey] + ' (B)',
                type: 'scatter',
                mode: 'lines',
                line: { color: CHART_COLORS[scenarioKey], width: 2, dash: 'dash' },
                hovertemplate: '<b>%{fullData.name}</b><br>Month: %{x}<br>Liquid Savings: PEN %{y:,.0f}<extra></extra>'
            });
        });
    }
    
    const layout = {
        ...DARK_LAYOUT,
        title: { text: 'Liquidity Forecast (Available Cash)' + (comparisonMode ? ' (Solid: A, Dashed: B)' : ''), font: { size: 18, color: '#fff' } },
        xaxis: { ...DARK_LAYOUT.xaxis, title: 'Month' },
        yaxis: { ...DARK_LAYOUT.yaxis, title: 'Liquid Savings (PEN)' },
        showlegend: true,
        legend: { 
            orientation: 'h', 
            y: -0.2,
            bgcolor: 'rgba(26, 26, 26, 0.8)',
            bordercolor: '#3a3a3a',
            borderwidth: 1
        }
    };
    
    // Add warning line at 5000 PEN (emergency fund threshold)
    layout.shapes = [{
        type: 'line',
        x0: 0,
        x1: 60,
        y0: 5000,
        y1: 5000,
        line: { color: '#F6AD55', width: 2, dash: 'dash' }
    }];
    
    layout.annotations = [{
        x: 5,
        y: 5000,
        text: 'Minimum Emergency Fund',
        showarrow: false,
        yanchor: 'bottom',
        font: { color: '#F6AD55', size: 12 }
    }];
    
    Plotly.newPlot('liquidityChart', traces, layout, { responsive: true });
}


