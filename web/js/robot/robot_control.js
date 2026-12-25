// ==========================================
// MADDY ROBOT CONTROL SYSTEM
// ==========================================

const MADDY_ROBOT_API =
    window.location.hostname === "localhost" ||
    window.location.hostname === "127.0.0.1"
        ? "http://127.0.0.1:8000"
        : "https://maddy-ai-backend.onrender.com";


// ==========================================
// ROBOT EXPRESSIONS
// ==========================================

const MADDY_EXPRESSIONS = [
    "SMILE",
    "NORMAL",
    "HAPPY",
    "ANGRY",
    "BEAST",
    "COOL",
    "CYBER",
    "SLEEPY",
    "THINKING",
    "WINK",
    "SCAN",
    "SURPRISED",
    "LOVE",
    "SHY",
    "BLUSH",
    "EXCITED",
    "LAUGH",
    "CONFUSED",
    "CURIOUS",
    "PROUD",
    "LISTENING",
    "ALERT"
];


// ==========================================
// ROBOT STATUS
// ==========================================

let robotStatusTimer = null;

async function updateRobotStatus() {

    const status = document.getElementById(
        "robot-connection-status"
    );

    const connection = document.getElementById(
        "robot-connection-detail"
    );

    if (!status || !connection) return;

    try {

        const response = await fetch(
            MADDY_ROBOT_API + "/api/robot/status",
            {
                method: "GET",
                cache: "no-store"
            }
        );

        if (!response.ok) {
            throw new Error("Backend unavailable");
        }

        const data = await response.json();

        if (data.connected === true) {

            status.textContent = "ESP32 ONLINE";
            status.className = "robot-online";

            connection.textContent =
                "MADDY robot connected successfully";

        } else {

            status.textContent = "ESP32 OFFLINE";
            status.className = "robot-offline";

            connection.textContent =
                "Waiting for ESP32 connection";
        }

    } catch (error) {

        status.textContent = "BACKEND OFFLINE";
        status.className = "robot-offline";

        connection.textContent =
            "Cannot connect to MADDY backend";
    }
}


// ==========================================
// SEND ROBOT EXPRESSION
// ==========================================

async function sendRobotExpression(expression) {

    const result = document.getElementById(
        "robot-command-result"
    );

    const buttons = document.querySelectorAll(
        ".robot-expression-button"
    );

    if (result) {
        result.textContent =
            "Sending " + expression + "...";
    }

    buttons.forEach(button => {
        button.disabled = true;
    });

    try {

        const response = await fetch(
            MADDY_ROBOT_API + "/api/robot/command",
            {
                method: "POST",

                headers: {
                    "Content-Type": "application/json"
                },

                body: JSON.stringify({
                    command: expression
                })
            }
        );

        const data = await response.json();

        if (!response.ok || data.success !== true) {
            throw new Error(
                data.message || "Robot command failed"
            );
        }

        if (result) {
            result.textContent =
                "✓ " + expression + " command sent";
        }

        updateActiveExpression(expression);

    } catch (error) {

        if (result) {
            result.textContent =
                "✕ " + error.message;
        }

    } finally {

        buttons.forEach(button => {
            button.disabled = false;
        });
    }
}


// ==========================================
// ACTIVE EXPRESSION
// ==========================================

function updateActiveExpression(expression) {

    const buttons = document.querySelectorAll(
        ".robot-expression-button"
    );

    buttons.forEach(button => {

        button.classList.toggle(
            "active",
            button.dataset.expression === expression
        );

    });

    const current = document.getElementById(
        "robot-current-expression"
    );

    if (current) {
        current.textContent = expression;
    }
}


// ==========================================
// CREATE EXPRESSION BUTTONS
// ==========================================

function initializeRobotControls() {

    const container = document.getElementById(
        "robot-expression-buttons"
    );

    if (!container) {
        console.warn(
            "MADDY Robot: Expression container not found"
        );
        return;
    }

    container.innerHTML = "";

    MADDY_EXPRESSIONS.forEach(expression => {

        const button = document.createElement("button");

        button.type = "button";

        button.className =
            "robot-expression-button";

        button.textContent = expression;

        button.dataset.expression = expression;

        button.addEventListener("click", () => {
            sendRobotExpression(expression);
        });

        container.appendChild(button);

    });

    updateRobotStatus();

    if (robotStatusTimer !== null) {
        clearInterval(robotStatusTimer);
    }

    robotStatusTimer = setInterval(
        updateRobotStatus,
        5000
    );

    console.log(
        "MADDY Robot Control Initialized"
    );
}


// ==========================================
// INITIALIZE
// ==========================================

if (document.readyState === "loading") {

    document.addEventListener(
        "DOMContentLoaded",
        initializeRobotControls
    );

} else {

    initializeRobotControls();

}