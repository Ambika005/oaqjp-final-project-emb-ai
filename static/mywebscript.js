const RunSentimentAnalysis = () => {
    const textToAnalyze = document.getElementById("textToAnalyze").value;
    const responseElement = document.getElementById("system_response");
    const params = new URLSearchParams({ textToAnalyze });

    const xhttp = new XMLHttpRequest();
    xhttp.onreadystatechange = function() {
        if (this.readyState === XMLHttpRequest.DONE) {
            responseElement.textContent = xhttp.responseText;
        }
    };
    xhttp.open("GET", `/emotionDetector?${params.toString()}`, true);
    xhttp.send();
};
