let chart = null;

export function renderChart(rates, toCurrency, label = null) {
    const labels = rates.map(r => r.date);
    const values = rates.map(r => parseFloat(r.rate));
    const ctx = document.getElementById('rate-chart').getContext('2d');

    if (chart) chart.destroy();

    chart = new Chart(ctx, {
        type: 'line',
        data: {
            labels,
            datasets: [{
                label: label ?? `Курс до ${toCurrency}`,
                data: values,
                borderColor: '#c9a84c',
                backgroundColor: 'rgba(201, 168, 76, 0.08)',
                tension: 0.3,
                fill: true,
            }],
        },
        options: {
            responsive: true,
            plugins: {
                legend: { display: true },
            },
            scales: {
                x: { ticks: { maxTicksLimit: 8 } },
            },
        },
    });
}

export function renderCrossChart(fromRates, toRates, fromCurrency, toCurrency) {
    const toByDate = {};
    toRates.forEach(r => toByDate[r.date] = parseFloat(r.rate));

    const crossRates = fromRates
        .filter(r => toByDate[r.date])
        .map(r => ({
            date: r.date,
            rate: (parseFloat(r.rate) / toByDate[r.date]).toFixed(6),
        }));

    renderChart(crossRates, toCurrency, `${fromCurrency}/${toCurrency}`);
}