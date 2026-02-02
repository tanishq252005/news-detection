function checkFake() {
    let text = document.getElementById("fakeInput").value;

    fetch("/fake-news", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ text: text })
    })
    .then(res => res.json())
    .then(data => {
        document.getElementById("fakeResult").innerText = "Result: " + data.result;
    });
}

function checkAI() {
    let text = document.getElementById("aiInput").value;

    fetch("/ai-detector", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ text: text })
    })
    .then(res => res.json())
    .then(data => {
        document.getElementById("aiResult").innerText = "Result: " + data.result;
    });
}

function uploadFile() {
    let file = document.getElementById("uploadFile").files[0];
    let formData = new FormData();
    formData.append("file", file);

    fetch("/upload-file", {
        method: "POST",
        body: formData
    })
    .then(res => res.json())
    .then(data => {
        document.getElementById("fileFake").innerText = "Fake News Result: " + data.fake_result;
        document.getElementById("fileAI").innerText = "AI Detection Result: " + data.ai_result;
        document.getElementById("fileText").value = data.text;
    })
}
