export const API = {
    latest: '/api/rates/latest/',
    history: (currency, days) => `/api/rates/history/?currency=${currency}&days=${days}`,
    convert: '/api/rates/convert/',
};

export async function fetchJSON(url, options = {}) {
    const response = await fetch(url, options);
    if (!response.ok) {
        const error = await response.json();
        throw new Error(error.detail || 'Помилка запиту');
    }
    return response.json();
}