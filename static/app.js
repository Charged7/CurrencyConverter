import { API, fetchJSON } from './api.js';
import { renderChart } from './chart.js';
import { populateSelects, handleConvert, handleSwap, handleCurrencyChange } from './converter.js';

async function init() {
    const [latestData, historyData] = await Promise.all([
        fetchJSON(API.latest),
        fetchJSON(API.history('USD', 30)),
    ]);

    populateSelects(latestData.rates);
    renderChart(historyData.rates, 'UAH');
}

document.addEventListener('DOMContentLoaded', async () => {
    await init();

    document.getElementById('convert-btn').addEventListener('click', handleConvert);
    document.getElementById('swap-btn').addEventListener('click', handleSwap);
    document.getElementById('from-currency').addEventListener('change', handleCurrencyChange);
    document.getElementById('to-currency').addEventListener('change', handleCurrencyChange);
});