// static/js/main.js

document.addEventListener('DOMContentLoaded', () => {
    const form = document.getElementById('urlForm');
    const urlInput = document.getElementById('urlInput');
    const resultDiv = document.getElementById('result');
    const verdictBox = document.getElementById('verdictBox');
    const verdictText = document.getElementById('verdictText');
    const scoreText = document.getElementById('scoreText');
    const detailsList = document.getElementById('detailsList');

    // Optional: Auto-focus input on page load
    urlInput.focus();

    form.addEventListener('submit', async (e) => {
        e.preventDefault();
        
        const url = urlInput.value.trim();
        if (!url) return;

        // Reset & show loading state
        resultDiv.classList.remove('hidden');
        resultDiv.classList.add('opacity-50');
        detailsList.innerHTML = '<li class="text-center py-4 text-gray-500">Analyzing...</li>';
        
        try {
            const response = await fetch('/analyze', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/x-www-form-urlencoded',
                },
                body: `url=${encodeURIComponent(url)}`
            });

            const data = await response.json();

            if (data.error) {
                verdictText.textContent = "Error";
                verdictBox.className = "p-6 rounded-xl border-2 text-center mb-6 bg-red-50 border-red-400 text-red-700";
                scoreText.textContent = data.error;
                detailsList.innerHTML = '';
                return;
            }

            // Update main verdict
            verdictText.textContent = data.verdict || "Analysis Complete";
            scoreText.textContent = `Risk Score: ${data.score}/${data.max_possible}`;
            
            // Apply correct styling class
            const verdictClass = `p-6 rounded-xl border-2 text-center mb-6 verdict-${data.verdict_class}`;
            verdictBox.className = verdictClass;

            // Clear previous details
            detailsList.innerHTML = '';

            // Add each analysis detail
            if (data.details && data.details.length > 0) {
                data.details.forEach(([text, level]) => {
                    const li = document.createElement('li');
                    li.className = `detail-item ${level}`;
                    li.innerHTML = `<span class="font-medium">${text}</span>`;
                    detailsList.appendChild(li);
                });
            } else {
                detailsList.innerHTML = '<li class="text-center py-4 text-green-600">No special warnings detected</li>';
            }

        } catch (error) {
            verdictText.textContent = "Connection Error";
            scoreText.textContent = "Failed to connect to analysis service";
            detailsList.innerHTML = `<li class="text-red-600">${error.message}</li>`;
        } finally {
            resultDiv.classList.remove('opacity-50');
        }
    });

    // Optional: Clear result when user starts typing new URL
    urlInput.addEventListener('input', () => {
        if (urlInput.value.trim() === '') {
            resultDiv.classList.add('hidden');
        }
    });
});