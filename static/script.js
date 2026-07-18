const userInput = document.getElementById('user-input');
const chatWindow = document.getElementById('chat-window');
const sendBtn = document.getElementById('send-btn');
const themeToggle = document.getElementById('theme-toggle');
const clearChat = document.getElementById('clear-chat');

// Theme Toggle
themeToggle.addEventListener('click', () => {
    document.body.classList.toggle('dark-mode');
    const icon = themeToggle.querySelector('i');
    icon.classList.toggle('fa-moon');
    icon.classList.toggle('fa-sun');
});

// Clear Chat
clearChat.addEventListener('click', () => {
    chatWindow.innerHTML = '<div class="message bot-message"><span>Chat cleared. How can I help you?</span></div>';
});

// Event Listeners
sendBtn.addEventListener('click', sendMessage);
userInput.addEventListener('keypress', (e) => { if (e.key === 'Enter') sendMessage(); });

function sendSuggestion(text) {
    userInput.value = text;
    sendMessage();
}

function sendMessage() {
    const message = userInput.value.trim();
    if (!message) return;

    addMessage(message, 'user-message');
    userInput.value = '';
    sendBtn.disabled = true;

    // Typing indicator
    const typingId = 'typing-' + Date.now();
    addMessage('NovaBot is typing...', 'bot-message', typingId);

    fetch('/get', {
        method: 'POST',
        headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
        body: `msg=${encodeURIComponent(message)}`
    })
    .then(response => response.json())
    .then(data => {
        document.getElementById(typingId).remove();
        addMessage(data.response, 'bot-message');
        sendBtn.disabled = false;
        userInput.focus();
    })
    .catch(() => {
        document.getElementById(typingId).remove();
        addMessage('Sorry, connection error.', 'bot-message');
        sendBtn.disabled = false;
    });
}

function addMessage(text, className, id = null) {
    const msgDiv = document.createElement('div');
    msgDiv.className = `message ${className}`;
    if (id) msgDiv.id = id;
    msgDiv.innerHTML = `<span>${text}</span>`;
    chatWindow.appendChild(msgDiv);
    chatWindow.scrollTop = chatWindow.scrollHeight;
    return id;
}
