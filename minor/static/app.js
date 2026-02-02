function login() {
    let u = user.value;
    let p = pass.value;

    if (u === "admin" && p === "123") {
        window.location = "dashboard.html";
    } else {
        error.innerText = "Invalid credentials";
    }
}

function showPage(id) {
    document.getElementById("fake").classList.add("hidden")
    document.getElementById("ai").classList.add("hidden")
    document.getElementById(id).classList.remove("hidden")
}

/* FAKE NEWS */
function detectFake() {
    saveHistory("Fake News Check: " + fakeText.value)
    fakeResult.innerText = "Result from backend here..."
}

/* AI DETECTOR */
function detectAI() {
    saveHistory("AI Check: " + aiText.value)
    aiResult.innerText = "Result from backend here..."
}

/* CHAT HISTORY */
function saveHistory(text) {
    let li = document.createElement("li")
    li.innerText = text
    historyList.appendChild(li)
}

function logout() {
    window.location = "index.html"
}
