document.getElementById('send-btn').addEventListener('click', sendMessage);
document.getElementById('user-input').addEventListener('keypress', function (e) {
    if (e.key === 'Enter') sendMessage();
});

function sendMessage() {
    const input = document.getElementById('user-input');
    const message = input.value.trim();
    if (!message) return;

    addMessage(message, 'user-message');
    input.value = '';

    // Show loading indicator
    const loadingId = addMessage('...', 'bot-message');

    fetch('/get', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/x-www-form-urlencoded',
        },
        body: `msg=${encodeURIComponent(message)}`
    })
    .then(response => response.json())
    .then(data => {
        // Remove loading indicator
        document.getElementById(loadingId).remove();
        addMessage(data.response, 'bot-message');
    })
    .catch(error => {
        console.error('Error:', error);
        document.getElementById(loadingId).remove();
        addMessage('Sorry, I am having trouble connecting.', 'bot-message');
    });
}

function addMessage(text, className) {
    const chatWindow = document.getElementById('chat-window');
    const msgDiv = document.createElement('div');
    msgDiv.className = `message ${className}`;
    msgDiv.innerText = text;
    
    // Assign unique ID for loading indicator
    if (text === '...') {
        msgDiv.id = 'loading-indicator';
    }
    
    chatWindow.appendChild(msgDiv);
    chatWindow.scrollTop = chatWindow.scrollHeight; // Auto scroll
    return msgDiv.id;
}
