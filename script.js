const chatBox = document.getElementById('chat-box');

const responses = {
    '1': "📅 <b>CURRENT SCHEDULE (Today):</b><br>• Super Mario: 10:20, 14:40, 18:10<br>• Scammers: 12:30, 16:50, 21:00<br>• Temirlan: 11:00, 15:30, 20:20<br>• The Black Court: 13:10, 19:45, 23:15",
    '2': "🍿 <b>MENU & SNACKS:</b><br>• Popcorn: 1,500 – 3,200 KZT<br>• Soft Drinks (0.5L): 1,200 KZT<br>• Nachos: 1,800 KZT<br>• Combo Mix: starts from 2,500 KZT",
    '3': "💳 <b>TICKET PRICES (KZT):</b><br>• Child: 1,500 – 2,200<br>• Student: 1,800 – 3,200<br>• Adult: 2,500 – 4,500<br>• VIP Halls: 10,000+",
    '4': "📍 <b>LOCATION:</b><br>62 Kabanbay Batyr Ave, Astana<br>MEGA Silk Way Mall, 2nd Floor",
    '5': "⭐️ <b>MOVIE RATINGS:</b><br>• Super Mario: 8.0/10<br>• Scammers: 7.8/10<br>• Temirlan: 7.5/10<br>• The Black Court: 8.2/10"
};

const labels = {
    '1': 'Cinema schedule',
    '2': 'Menu (Cinema Market)',
    '3': 'Ticket price',
    '4': 'Location',
    '5': 'Movie rating'
};

function handleChoice(choice) {
    // Show user choice
    addMessage(labels[choice], 'user-msg');
    
    // Typing effect delay
    setTimeout(() => {
        addMessage(responses[choice], 'bot-msg');
    }, 400);
}

function addMessage(text, className) {
    const msgDiv = document.createElement('div');
    msgDiv.className = className;
    msgDiv.innerHTML = text;
    chatBox.appendChild(msgDiv);
    
    // Auto-scroll to bottom
    chatBox.scrollTop = chatBox.scrollHeight;
}

function clearChat() {
    chatBox.innerHTML = '<div class="bot-msg">History cleared. How can I help you?</div>';
}
