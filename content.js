async function analyzePage() {
    let text = document.body.innerText.slice(0, 3000);

    const res = await fetch("http://127.0.0.1:8000/analyze", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ text })
    });

    const data = await res.json();
    console.log("AI Analysis:", data);

    highlightContent(data.prediction);
}

function highlightContent(label) {
    if (label === "FAKE") {
        document.body.style.border = "8px solid red";
    } else {
        document.body.style.border = "8px solid green";
    }
}

// Archived experiment. Never collect page text automatically.
