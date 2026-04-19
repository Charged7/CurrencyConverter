import { API, fetchJSON } from './api.js';
import { renderChart, renderCrossChart } from './chart.js';

export function populateSelects(rates) {
    const currencies = ['UAH', ...rates.map(r => r.currency)];
    const fromSelect = document.getElementById('from-currency');
    const toSelect = document.getElementById('to-currency');

    currencies.forEach(currency => {
        fromSelect.append(new Option(currency, currency));
        toSelect.append(new Option(currency, currency));
    });

    fromSelect.value = 'USD';
    toSelect.value = 'UAH';
}

export async function handleConvert() {
    const amount = document.getElementById('amount').value;
    const from_currency = document.getElementById('from-currency').value;
    const to_currency = document.getElementById('to-currency').value;

    if (!amount) return;

    try {
        const data = await fetchJSON(API.convert, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ amount, from_currency, to_currency }),
        });
        showResult(data);
    } catch (e) {
        alert(e.message);
    }
}

export function showResult(data) {
    const resultEl = document.getElementById('result');
    document.getElementById('result-amount').textContent = `${data.result}`;
    document.getElementById('result-currency').textContent = ` ${data.to_currency}`;
    document.getElementById('result-rate').textContent =
        `1 ${data.from_currency} = ${data.rate} ${data.to_currency}`;
    resultEl.classList.remove('hidden');
}

export function handleSwap() {
    const fromSelect = document.getElementById('from-currency');
    const toSelect = document.getElementById('to-currency');
    [fromSelect.value, toSelect.value] = [toSelect.value, fromSelect.value];
    handleCurrencyChange();
}

export async function handleCurrencyChange() {
    const from = document.getElementById('from-currency').value;
    const to = document.getElementById('to-currency').value;

    try {
        if (to === 'UAH') {
            const data = await fetchJSON(API.history(from, 30));
            renderChart(data.rates, 'UAH');
        } else if (from === 'UAH') {
            const data = await fetchJSON(API.history(to, 30));
            const inverted = data.rates.map(r => ({
                ...r,
                rate: (1 / parseFloat(r.rate)).toFixed(6),
            }));
            renderChart(inverted, to);
        } else {
            const [fromData, toData] = await Promise.all([
                fetchJSON(API.history(from, 30)),
                fetchJSON(API.history(to, 30)),
            ]);
            renderCrossChart(fromData.rates, toData.rates, from, to);
        }
    } catch (e) {
        console.error(e);
    }
}