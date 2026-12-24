const LOCAL_API_URL = "http://127.0.0.1:8000";
const ONLINE_API_URL = "https://maddy-ai-backend.onrender.com";

const hostname = window.location.hostname;

const IS_LOCAL =
    hostname === "localhost" ||
    hostname === "127.0.0.1";

// Local first; Render is the fallback.
let API_URL = IS_LOCAL
    ? LOCAL_API_URL
    : ONLINE_API_URL;

const SESSION_ID = "local-user";

console.log("MADDY API:", API_URL);


const statusElement = document.getElementById("system-status");
const backendElement = document.getElementById("backend-status");
const badgeElement = document.getElementById("connection-badge");

const chatForm = document.getElementById("chat-form");
const messageInput = document.getElementById("message-input");
const chatMessages = document.getElementById("chat-messages");
const chatStatus = document.getElementById("chat-status");
const sendButton = document.getElementById("send-button");

const memoryList = document.getElementById("memory-list");
const memoryCount = document.getElementById("memory-count");
const memoryTotal = document.getElementById("memory-total");

const clearHistoryButton = document.getElementById("clear-history");
const refreshMemoryButton = document.getElementById("refresh-memory");

let backendOnline = false;
let sendingMessage = false;


// API CONNECTION
async function apiRequest(path, options = {}) {
    const response = await fetch(API_URL + path, {
        ...options,
        headers: {
            "Content-Type": "application/json",
            ...(options.headers || {})
        }
    });

    const data = await response.json().catch(() => ({}));

    if (!response.ok) {
        throw new Error(
            data.detail || data.message || "HTTP Error " + response.status
        );
    }

    return data;
}


// CHAT MESSAGE DISPLAY
function addMessage(text, type) {
    const message = document.createElement("div");

    message.className = "message " + type;
    message.textContent = String(text ?? "");

    chatMessages.appendChild(message);
    chatMessages.scrollTop = chatMessages.scrollHeight;
}


function showInitialMessage() {
    chatMessages.innerHTML = "";

    addMessage(
        "Hello! I am MADDY. How can I help you?",
        "bot"
    );
}


// BACKEND HEALTH CHECK
async function checkBackend() {

    const urls = IS_LOCAL
        ? [LOCAL_API_URL, ONLINE_API_URL]
        : [ONLINE_API_URL];

    for (const url of urls) {

        try {

            const response = await fetch(url + "/api/health", {
                method: "GET",
                headers: {
                    "Accept": "application/json"
                }
            });

            if (!response.ok) {
                throw new Error("HTTP " + response.status);
            }

            const data = await response.json();

            const isHealthy =
                data.status === "online" ||
                data.backend === "running";

            if (!isHealthy) {
                throw new Error("Unexpected health response");
            }

            API_URL = url;
            backendOnline = true;

            statusElement.textContent = "BACKEND ONLINE";
            backendElement.textContent = "ONLINE";
            chatStatus.textContent = "MADDY backend connected.";

            badgeElement.classList.remove("offline");

            console.log("Connected to:", API_URL);

            return true;

        } catch (error) {

            console.error("Connection failed:", url, error);

        }
    }

    backendOnline = false;

    statusElement.textContent = "BACKEND OFFLINE";
    backendElement.textContent = "OFFLINE";
    chatStatus.textContent = "Backend connection failed.";

    badgeElement.classList.add("offline");

    return false;
}

// LOAD CHAT HISTORY
async function loadChatHistory() {
    try {
        const data = await apiRequest("/api/chat/history");

        const history = Array.isArray(data.history)
            ? data.history
            : [];

        chatMessages.innerHTML = "";

        if (history.length === 0) {
            showInitialMessage();
            return;
        }

        history.forEach(item => {
            const role = item.role || item.sender;
            const messageText = item.message || item.content || "";

            addMessage(
                messageText,
                role === "user" ? "user" : "bot"
            );
        });

    } catch (error) {
        console.error("Chat history error:", error);
        chatStatus.textContent = "Chat history unavailable.";
    }
}


// SEND MESSAGE TO MADDY
async function sendMessage(message) {
    const data = await apiRequest("/api/assistant/message", {
        method: "POST",
        body: JSON.stringify({
            message: message
        })
    });

    if (!data.success) {
        throw new Error(data.message || "Message failed");
    }

    addMessage(data.reply || "MADDY did not return a reply.", "bot");

    chatStatus.textContent = "MADDY is ready.";

    await loadMemories();
}


// CHAT FORM
chatForm.addEventListener("submit", async event => {
    event.preventDefault();

    if (sendingMessage) return;

    const message = messageInput.value.trim();

    if (!message) return;

    sendingMessage = true;
    sendButton.disabled = true;

    addMessage(message, "user");

    messageInput.value = "";
    chatStatus.textContent = "MADDY is thinking...";

    try {
        if (!backendOnline) {
            const online = await checkBackend();

            if (!online) {
                throw new Error("Backend is offline.");
            }
        }

        await sendMessage(message);

    } catch (error) {
        addMessage(
            "Connection error: " + error.message,
            "bot"
        );

        chatStatus.textContent = "Message failed.";

        console.error("Chat error:", error);

    } finally {
        sendingMessage = false;
        sendButton.disabled = false;
        messageInput.focus();
    }
});


// LOAD MEMORY CENTER
async function loadMemories() {
    try {
        const data = await apiRequest("/api/memory");

        const memories = Array.isArray(data.memories)
            ? data.memories
            : [];

        memoryList.innerHTML = "";

        memoryCount.textContent = memories.length;

        memoryTotal.textContent =
            memories.length +
            (memories.length === 1 ? " Memory" : " Memories");

        if (memories.length === 0) {
            memoryList.innerHTML =
                '<p class="empty-state">No saved memories yet.</p>';
            return;
        }

        memories.forEach(item => {
            const memoryId = item.id ?? item.memory_id;

            const card = document.createElement("div");
            card.className = "memory-item";

            const content = document.createElement("div");
            content.className = "memory-item-content";

            const category = document.createElement("strong");
            category.textContent = item.category || "General";

            const text = document.createElement("p");
            text.textContent = item.content || "";

            const date = document.createElement("small");
            date.textContent = "Memory ID: " + (memoryId ?? "Unknown");

            content.appendChild(category);
            content.appendChild(text);
            content.appendChild(date);

            card.appendChild(content);

            if (memoryId !== undefined && memoryId !== null) {
                const deleteButton = document.createElement("button");

                deleteButton.className = "delete-memory";
                deleteButton.type = "button";
                deleteButton.textContent = "DELETE";

                deleteButton.addEventListener("click", async () => {
                    if (!window.confirm("Indha memory-ai delete pannava?")) {
                        return;
                    }

                    try {
                        await apiRequest(
                            "/api/memory/" + encodeURIComponent(memoryId),
                            { method: "DELETE" }
                        );

                        await loadMemories();

                    } catch (error) {
                        alert("Memory delete failed: " + error.message);
                        console.error(error);
                    }
                });

                card.appendChild(deleteButton);
            }

            memoryList.appendChild(card);
        });

    } catch (error) {
        memoryList.innerHTML =
            '<p class="empty-state">Could not load memories.</p>';

        memoryCount.textContent = "Error";
        memoryTotal.textContent = "Memory unavailable";

        console.error("Memory error:", error);
    }
}


// CLEAR CHAT HISTORY
clearHistoryButton.addEventListener("click", async () => {
    if (!window.confirm(
        "Chat history clear pannava? Saved memories delete aagadhu."
    )) {
        return;
    }

    try {
        await apiRequest("/api/chat/history", {
            method: "DELETE"
        });

        showInitialMessage();
        chatStatus.textContent = "Chat history cleared.";

    } catch (error) {
        chatStatus.textContent = "Could not clear history.";
        console.error(error);
    }
});


// REFRESH MEMORY
refreshMemoryButton.addEventListener("click", loadMemories);


// WEBSITE INITIALIZATION
async function initializeWebsite() {
    const online = await checkBackend();

    if (online) {
        await loadChatHistory();
        await loadMemories();
    } else {
        showInitialMessage();
    }
}


// START WEBSITE
initializeWebsite();


// AUTO BACKEND CHECK
setInterval(checkBackend, 15000);

// SIDEBAR NAVIGATION ACTIVE HIGHLIGHT

const navLinks = document.querySelectorAll(".nav-link");
const pageSections = document.querySelectorAll(".page-section");

const sectionObserver = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
        if (entry.isIntersecting) {
            const sectionId = entry.target.id;

            navLinks.forEach(link => {
                link.classList.toggle(
                    "active",
                    link.getAttribute("href") === "#" + sectionId
                );
            });
        }
    });
}, {
    threshold: 0.25
});

pageSections.forEach(section => {
    sectionObserver.observe(section);
});