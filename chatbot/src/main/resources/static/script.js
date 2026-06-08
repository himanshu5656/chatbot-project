function getCurrentTime() {
    const now = new Date();

    return now.toLocaleTimeString([], {
        hour: '2-digit',
        minute: '2-digit'
    });
}

async function sendMessage() {

    const input = document.getElementById("message");
    const message = input.value.trim();

    if (message === "") return;

    const chatBox = document.getElementById("chat-box");

    // User Message
    chatBox.innerHTML += `
        <div class="user-message">
            ${message}
            <br>
            <small>${getCurrentTime()}</small>
        </div>
    `;

    input.value = "";

    chatBox.scrollTop = chatBox.scrollHeight;

    // Typing Indicator
    const typingId = "typing-" + Date.now();

    chatBox.innerHTML += `
        <div class="typing" id="${typingId}">
            Nexora AI is typing...
        </div>
    `;

    chatBox.scrollTop = chatBox.scrollHeight;

    try {

        const response = await fetch("/chat", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: `"${message}"`
        });

        const data = await response.text();
        const json = JSON.parse(data);

        setTimeout(() => {

            const typingElement =
                document.getElementById(typingId);

            if (typingElement) {

                typingElement.outerHTML = `
                    <div class="bot-message">
                        <strong>Nexora AI</strong><br>
                        ${json.response}
                        <br>
                        <small>${getCurrentTime()}</small>
                    </div>
                `;

                chatBox.scrollTop =
                    chatBox.scrollHeight;
            }

        }, 1000);

    } catch (error) {

        const typingElement =
            document.getElementById(typingId);

        if (typingElement) {

            typingElement.outerHTML = `
                <div class="bot-message">
                    <strong>Nexora AI</strong><br>
                    ⚠️ Unable to connect to server.
                    <br>
                    <small>${getCurrentTime()}</small>
                </div>
            `;
        }

        console.error(error);
    }
}

// Enter key support
document.addEventListener("DOMContentLoaded", () => {

    const input =
        document.getElementById("message");

    input.addEventListener("keypress", function(event) {

        if (event.key === "Enter") {
            sendMessage();
        }

    });

    input.focus();

});