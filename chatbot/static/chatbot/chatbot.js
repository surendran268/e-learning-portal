async function sendMessage() {
    const input = document.getElementById("userMessage");
    const message = input.value.trim();
    if (!message) return;

    addUserMessage(message);
    input.value = "";

    const response = await fetch("/chatbot/ask/", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ message: message })
    });

    const data = await response.json();
    addBotMessage(data.reply);
}

function addUserMessage(text) {
    const chatBox = document.getElementById("chatBox");
    chatBox.innerHTML += `
        <div class="flex justify-end mt-2">
            <div class="bg-teal-600 text-white px-4 py-2 rounded-xl">${text}</div>
        </div>
    `;
}

function addBotMessage(text) {
    const chatBox = document.getElementById("chatBox");
    chatBox.innerHTML += `
        <div class="flex justify-start mt-2">
            <div class="bg-gray-200 text-black px-4 py-2 rounded-xl">${text}</div>
        </div>
    `;
    chatBox.scrollTop = chatBox.scrollHeight;
}
