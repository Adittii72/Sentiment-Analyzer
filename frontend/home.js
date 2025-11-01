async function analyzeText() {
  const text = document.getElementById("inputText").value;
  const resultDiv = document.getElementById("result");

  if (!text.trim()) {
    resultDiv.innerText = "Please enter some text.";
    resultDiv.className = "result neutral";
    return;
  }

  try {
    const response = await fetch("http://127.0.0.1:8000/analyze", {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify({ text: text })
    });

    const data = await response.json();

    resultDiv.innerText = `Sentiment: ${data.sentiment.toUpperCase()}`;
    resultDiv.className = "result " + data.sentiment;
  } catch (error) {
    resultDiv.innerText = "Error connecting to backend.";
    resultDiv.className = "result neutral";
    console.error(error);
  }
}
