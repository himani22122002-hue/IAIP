document.getElementById('send-btn').addEventListener('click', sendMessage);
const userInput = document.getElementById('user-input');

userInput.addEventListener('keypress', function (e) {
    if (e.key === 'Enter') sendMessage();
});

function sendMessage() {
    const message = userInput.value.trim();
    if (!message) return; // Prevent empty messages

    addMessage(message, 'user-message');
    userInput.value = '';
    
    // Disable send button
    const sendBtn = document.getElementById('send-btn');
    sendBtn.disabled = true;

    // Show typing indicator
    const typingId = addMessage('Bot is typing...', 'bot-message', true);

    fetch('/get', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/x-www-form-urlencoded',
        },
        body: `msg=${encodeURIComponent(message)}`
    })
    .then(response => response.json())
    .then(data => {
        // Remove typing indicator and add real response
        document.getElementById(typingId).remove();
        addMessage(data.response, 'bot-message');
        sendBtn.disabled = false;
        userInput.focus(); // Auto focus
    })
    .catch(error => {
        console.error('Error:', error);
        document.getElementById(typingId).remove();
        addMessage('Sorry, I am having trouble connecting.', 'bot-message');
        sendBtn.disabled = false;
        userInput.focus(); // Auto focus
    });
}

function addMessage(text, className, isTyping = false) {
    const chatWindow = document.getElementById('chat-window');
    const msgDiv = document.createElement('div');
    msgDiv.className = `message ${className}`;
    
    const time = new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
    
    if (isTyping) {
        msgDiv.id = 'typing-indicator';
        msgDiv.innerText = text;
    } else {
        msgDiv.innerHTML = `<span>${text}</span><small class="timestamp">${time}</small>`;
    }
    
    chatWindow.appendChild(msgDiv);
    chatWindow.scrollTop = chatWindow.scrollHeight;
    return msgDiv.id;
}
