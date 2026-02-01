// Initialize Firebase
if (!firebase.apps.length) {
    firebase.initializeApp(firebaseConfig);
}
const db = firebase.database();

let currentSessionId = localStorage.getItem('r1_session_id') || '';
let currentButtons = [];
let currentProfileName = '';
let unsubscribeLayout = null;

const loginScreen = document.getElementById('login-screen');
const appScreen = document.getElementById('app');
const sessionInput = document.getElementById('session-input');
const statusEl = document.getElementById('status');
const gridEl = document.getElementById('grid');

function connectSession() {
    const code = sessionInput.value.trim().toUpperCase();
    if (code.length < 4) {
        alert("Enter 4-digit code");
        return;
    }
    currentSessionId = code;
    localStorage.setItem('r1_session_id', currentSessionId);
    showApp();
}

function showApp() {
    loginScreen.classList.add('hidden');
    appScreen.classList.remove('hidden');
    startListening();
}

function logout() {
    localStorage.removeItem('r1_session_id');
    location.reload();
}

function startListening() {
    if (unsubscribeLayout) unsubscribeLayout();

    const layoutRef = db.ref(`sessions/${currentSessionId}/layout`);

    layoutRef.on('value', (snapshot) => {
        const data = snapshot.val();
        if (data) {
            updateUI(data);
            statusEl.textContent = `Connected: ${data.window || 'Unknown'}`;
            statusEl.style.color = '#00ff00';
        } else {
            // Maybe invalid session?
            statusEl.textContent = "Waiting for PC...";
            statusEl.style.color = '#FFA500';
        }
    }, (error) => {
        console.error(error);
        statusEl.textContent = "Connection Error";
        statusEl.style.color = 'red';
    });
}

function updateUI(data) {
    const newButtons = data.buttons || [];
    // Always re-render to be safe with dynamic changes
    renderButtons(newButtons);
}

function renderButtons(buttons) {
    gridEl.innerHTML = '';
    buttons.forEach(btn => {
        const el = document.createElement('div');
        el.className = 'deck-btn';
        el.textContent = btn.label;
        el.style.backgroundColor = btn.color || '#333';

        el.onclick = () => sendPress(btn.action);
        gridEl.appendChild(el);
    });
}

function sendPress(action) {
    // We push to a queue or just set current? 
    // Setting "command" node directly is simplest for 1-user-per-session
    try {
        const cmdRef = db.ref(`sessions/${currentSessionId}/command`);
        cmdRef.set({
            action: action,
            timestamp: Date.now()
        });

        // Vibrate
        if (navigator.vibrate) navigator.vibrate(50);

    } catch (e) {
        console.error("Failed to send", e);
    }
}

// Auto-login
if (currentSessionId) {
    sessionInput.value = currentSessionId;
    connectSession();
}
