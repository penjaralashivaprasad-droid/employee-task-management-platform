(function () {
    const labelsElement = document.getElementById('task-labels');
    const valuesElement = document.getElementById('task-values');
    const chartCanvas = document.getElementById('taskChart');

    if (!labelsElement || !valuesElement || !chartCanvas) return;

    const taskLabels = JSON.parse(labelsElement.textContent);
    const taskValues = JSON.parse(valuesElement.textContent);

    new Chart(chartCanvas, {
        type: 'pie',
        data: {
            labels: taskLabels,
            datasets: [{
                data: taskValues
            }]
        },
        options: {
            responsive: true,
            plugins: {
                legend: {
                    position: 'bottom'
                }
            }
        }
    });
})();
