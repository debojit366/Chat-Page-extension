document.getElementById('btn').onclick = async () => {
  const [tab] = await chrome.tabs.query({ active: true, currentWindow: true });
  const question = document.getElementById('q').value;
  const ansDiv = document.getElementById('ans');

  ansDiv.innerText = "Loading..";

  const res = await fetch('http://127.0.0.1:8000/ask', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ url: tab.url, question: question })
});

  const data = await res.json();
  ansDiv.innerText = data.answer;
};