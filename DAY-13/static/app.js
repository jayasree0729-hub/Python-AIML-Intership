const form = document.getElementById("chatForm");
const input = document.getElementById("messageInput");
const chat = document.getElementById("chat");
const button = document.getElementById("sendButton");
const statusText = document.getElementById("status");

function addMessage(text, role) {
    const div = document.createElement("div");
    div.className = "message " + role;
    div.textContent = text;
    chat.appendChild(div);
    chat.scrollTop = chat.scrollHeight;
    return div;
}

form.addEventListener("submit", async function(event) {
    event.preventDefault();

    const message = input.value.trim();
    if (!message) return;

    addMessage(message, "user");
    input.value = "";
    button.disabled = true;
    statusText.textContent = "AI is responding...";

    const answerElement = addMessage("", "assistant");

    try {
        const response = await fetch("/chat/stream", {
            method: "POST",
            headers: {"Content-Type": "application/json"},
            body: JSON.stringify({message: message})
        });

        if (!response.ok) {
            throw new Error("Server error: " + response.status);
        }

        if (!response.body) {
            throw new Error("Streaming is not supported by this response.");
        }

        const reader = response.body.getReader();
        const decoder = new TextDecoder();

        while (true) {
            const result = await reader.read();
            if (result.done) break;

            answerElement.textContent += decoder.decode(
                result.value,
                {stream: true}
            );

            chat.scrollTop = chat.scrollHeight;
        }

        answerElement.textContent += decoder.decode();

        if (!answerElement.textContent.trim()) {
            answerElement.textContent = "No response received. Please try again.";
        }

        statusText.textContent = "Ready";

    } catch (error) {
        answerElement.textContent =
            "Unable to connect to the chatbot. Please check the server and try again.";
        statusText.textContent = error.message;
    } finally {
        button.disabled = false;
        input.focus();
    }
});
