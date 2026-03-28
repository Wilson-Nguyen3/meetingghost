document.getElementById('captureBtn').addEventListener('click', async () => {
    const status = document.getElementById('status');
    status.innerText = "Capturing...";
    
    // Logic to communicate with content.js and backend
    const transcript = "Sample transcript text from Google Meet..."; // Placeholder
    
    try {
        const response = await fetch('http://localhost:5000/process', {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify({ transcript })
        });
        const data = await response.json();
        document.getElementById('summaryText').innerText = data.summary;
        document.getElementById('results').classList.remove('hidden');
        status.innerText = "Done!";
    } catch (err) {
        status.innerText = "Error connecting to backend.";
    }
});

