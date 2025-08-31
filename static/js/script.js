const insightsDiv = document.getElementById("insights");

document.getElementById("generateBtn").addEventListener("click", async () => {
  const months = document.getElementById("months").value;
  
  try {
    const response = await fetch(`/sales-trend?months=${months}`);
    const data = await response.json();

    // Update chart
    const ctx = document.getElementById('salesChart').getContext('2d');
    if (window.salesChart && typeof window.salesChart.destroy === 'function') {
      window.salesChart.destroy();
    }
    window.salesChart = new Chart(ctx, {
      type: 'line',
      data: {
        labels: data.months || [],
        datasets: [{
          label: 'Sales',
          data: data.sales || [],
          borderColor: '#4b6cb7',
          backgroundColor: 'rgba(75, 108, 183, 0.2)',
          tension: 0.4,
          fill: true,
        }]
      },
      options: {
        responsive: true,
        plugins: { 
          legend: { display: true }, 
          title: { display: true, text: 'Sales Trend', font: { size: 18 } } 
        },
        scales: { y: { beginAtZero: true } }
      }
    });

    // Show insights safely
    insightsDiv.innerHTML = "";
    if (data.insights && Array.isArray(data.insights) && data.insights.length > 0) {
      data.insights.forEach(insight => {
        const p = document.createElement("p");
        p.textContent = insight;
        insightsDiv.appendChild(p);
      });
    } else {
      insightsDiv.textContent = "No insights available for the selected months.";
    }

  } catch (err) {
    console.error("Error fetching sales trend:", err);
    insightsDiv.textContent = "Failed to fetch sales data. Please try again.";
  }
});
