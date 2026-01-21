async function sendMessage() {
    const input = document.getElementById("userMessage");
    const message = input.value.trim();
    if (!message) return;

    addUserMessage(message);
    input.value = "";

    const response = await fetch("/chatbot/ask/", {
        method: "POST",
        headers: {
            "Content-Type": "application/json",
        },
        body: JSON.stringify({ message: message })
    });

    const data = await response.json();
    addBotMessage(data.reply);
}

function addUserMessage(msg) {
    document.getElementById("chatBox").innerHTML += `
        <div class="flex justify-end mt-2">
            <div class="px-4 py-2 bg-teal-600 text-white rounded-xl">${msg}</div>
        </div>
    `;
}

function addBotMessage(msg) {
    document.getElementById("chatBox").innerHTML += `
        <div class="flex justify-start mt-2">
            <div class="px-4 py-2 bg-gray-200 text-gray-800 rounded-xl">${msg}</div>
        </div>
    `;
}


// CSRF Helper
function getCookie(name) {
    let cookieValue = null;
    if (document.cookie && document.cookie !== "") {
        const cookies = document.cookie.split(";");
        for (let cookie of cookies) {
            cookie = cookie.trim();
            if (cookie.startsWith(name + "=")) {
                cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                break;
            }
        }
    }
    return cookieValue;
}
