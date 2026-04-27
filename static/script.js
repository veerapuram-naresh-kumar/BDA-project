document.getElementById('predictionForm').addEventListener('submit', async (e) => {
    e.preventDefault();

    const spx = document.getElementById('spx').value;
    const uso = document.getElementById('uso').value;
    const slv = document.getElementById('slv').value;
    const eur_usd = document.getElementById('eur_usd').value;

    const emptyState = document.getElementById('emptyState');
    const loadingSpinner = document.getElementById('loadingSpinner');
    const resultCard = document.getElementById('resultCard');
    const predictedPrice = document.getElementById('predictedPrice');

    // UI transitions
    emptyState.classList.add('hidden');
    resultCard.classList.add('hidden');
    loadingSpinner.classList.remove('hidden');

    try {
        const response = await fetch('/predict', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                SPX: spx,
                USO: uso,
                SLV: slv,
                EUR_USD: eur_usd
            })
        });

        const data = await response.json();

        // Simulate network delay for effect
        setTimeout(() => {
            loadingSpinner.classList.add('hidden');
            
            if (data.success) {
                // Animate numbers
                animateValue(predictedPrice, 0, data.prediction, 1500);
                resultCard.classList.remove('hidden');
            } else {
                alert('Error predicting price: ' + data.error);
                emptyState.classList.remove('hidden');
            }
        }, 800);

    } catch (err) {
        loadingSpinner.classList.add('hidden');
        emptyState.classList.remove('hidden');
        alert('Failed to connect to the prediction server.');
    }
});

function animateValue(obj, start, end, duration) {
    let startTimestamp = null;
    const step = (timestamp) => {
        if (!startTimestamp) startTimestamp = timestamp;
        const progress = Math.min((timestamp - startTimestamp) / duration, 1);
        
        // Easing function for smooth slowdown
        const easeOutQuart = 1 - Math.pow(1 - progress, 4);
        
        const currentVal = start + (end - start) * easeOutQuart;
        obj.innerHTML = currentVal.toFixed(2);
        
        if (progress < 1) {
            window.requestAnimationFrame(step);
        }
    };
    window.requestAnimationFrame(step);
}

// Dashboard Chart Logic
document.addEventListener('DOMContentLoaded', async () => {
    try {
        const response = await fetch('/api/dashboard_data');
        const data = await response.json();

        if (data.error) {
            console.error("Dashboard Error:", data.error);
            return;
        }

        const ctx = document.getElementById('historicalChart').getContext('2d');
        
        // Define gradients for chart
        const actualGradient = ctx.createLinearGradient(0, 0, 0, 400);
        actualGradient.addColorStop(0, 'rgba(56, 189, 248, 0.5)');
        actualGradient.addColorStop(1, 'rgba(56, 189, 248, 0.05)');

        const predictedGradient = ctx.createLinearGradient(0, 0, 0, 400);
        predictedGradient.addColorStop(0, 'rgba(251, 191, 36, 0.5)');
        predictedGradient.addColorStop(1, 'rgba(251, 191, 36, 0.05)');

        new Chart(ctx, {
            type: 'line',
            data: {
                labels: data.dates.map((d, i) => `T-${data.dates.length - i}`),
                datasets: [
                    {
                        label: 'Actual GLD Price',
                        data: data.actual,
                        borderColor: '#38bdf8',
                        backgroundColor: actualGradient,
                        borderWidth: 2,
                        pointRadius: 0,
                        pointHoverRadius: 4,
                        fill: true,
                        tension: 0.4
                    },
                    {
                        label: 'Predicted GLD Price (RF Model)',
                        data: data.predicted,
                        borderColor: '#fbbf24',
                        backgroundColor: predictedGradient,
                        borderWidth: 2,
                        borderDash: [5, 5],
                        pointRadius: 0,
                        pointHoverRadius: 4,
                        fill: true,
                        tension: 0.4
                    }
                ]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                interaction: {
                    mode: 'index',
                    intersect: false,
                },
                plugins: {
                    legend: {
                        labels: { color: '#f8fafc', font: { family: 'Outfit', size: 14 } }
                    },
                    tooltip: {
                        backgroundColor: 'rgba(15, 23, 42, 0.9)',
                        titleFont: { family: 'Outfit', size: 13 },
                        bodyFont: { family: 'Outfit', size: 14, weight: 'bold' },
                        padding: 12,
                        borderColor: 'rgba(255,255,255,0.1)',
                        borderWidth: 1
                    }
                },
                scales: {
                    x: {
                        grid: { color: 'rgba(255, 255, 255, 0.05)' },
                        ticks: { color: '#94a3b8', maxTicksLimit: 10 }
                    },
                    y: {
                        grid: { color: 'rgba(255, 255, 255, 0.05)' },
                        ticks: { color: '#94a3b8' }
                    }
                }
            }
        });
    } catch (err) {
        console.error("Failed to load dashboard data.", err);
    }
});
