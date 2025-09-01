document.getElementById("showTrend").addEventListener("click", () => {
    const product = document.getElementById("product").value;
    const months = document.getElementById("months").value;

    fetch(`/sales-trend?product=${product}&months=${months}`)
        .then(response => response.json())
        .then(data => {
            // Display Insights
            const insightsDiv = document.getElementById("insights");
            insightsDiv.innerHTML = "<h3>Insights:</h3>" + data.insights.map(i => `<p>${i}</p>`).join("");

            // Draw Chart
            const ctx = document.getElementById("salesChart").getContext("2d");
            if (window.salesChartInstance) window.salesChartInstance.destroy();

            window.salesChartInstance = new Chart(ctx, {
                type: "line",
                data: {
                    labels: data.months,
                    datasets: [{
                        label: `${product} Sales`,
                        data: data.sales,
                        backgroundColor: "rgba(75, 192, 192, 0.2)",
                        borderColor: "rgba(75, 192, 192, 1)",
                        borderWidth: 2,
                        fill: true,
                        tension: 0.3
                    }]
                },
                options: {
                    responsive: true,
                    plugins: {
                        legend: { display: true },
                        title: { display: true, text: `Sales Trend for ${product}` }
                    },
                    scales: {
                        y: { beginAtZero: true }
                    }
                }
            });
        })
        .catch(err => console.error("Error fetching sales trend:", err));
});
