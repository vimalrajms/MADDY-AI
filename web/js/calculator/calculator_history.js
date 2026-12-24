(function () {
    "use strict";

    const STORAGE_KEY = "maddy_calculator_history";
    const MAX_HISTORY = 100;

    const historyList = document.getElementById("calculator-history-list");
    const clearButton = document.getElementById("clear-calculator-history");

    let historyData = [];

    // Load saved history
    function loadHistory() {
        try {
            const savedData = localStorage.getItem(STORAGE_KEY);

            if (savedData) {
                const parsedData = JSON.parse(savedData);

                historyData = Array.isArray(parsedData)
                    ? parsedData
                    : [];
            }
        } catch (error) {
            console.error("MADDY History Load Error:", error);
            historyData = [];
        }

        renderHistory();
    }

    // Save history
    function saveHistory() {
        try {
            localStorage.setItem(
                STORAGE_KEY,
                JSON.stringify(historyData)
            );
        } catch (error) {
            console.error("MADDY History Save Error:", error);
        }
    }

    // Add calculation
    function addHistory(expression, result) {
        if (
            expression === undefined ||
            result === undefined ||
            expression === null ||
            result === null
        ) {
            return;
        }

        const item = {
            id: Date.now() + Math.random(),
            expression: String(expression),
            result: String(result),
            timestamp: new Date().toISOString()
        };

        historyData.unshift(item);

        if (historyData.length > MAX_HISTORY) {
            historyData = historyData.slice(0, MAX_HISTORY);
        }

        saveHistory();
        renderHistory();
    }

    // Format date
    function formatDate(timestamp) {
        const date = new Date(timestamp);

        if (Number.isNaN(date.getTime())) {
            return "Unknown date";
        }

        return date.toLocaleString();
    }

    // Copy result
    async function copyResult(value, button) {
        try {
            await navigator.clipboard.writeText(value);

            button.textContent = "COPIED";

            setTimeout(function () {
                button.textContent = "COPY";
            }, 1200);

        } catch (error) {
            console.error("Clipboard Error:", error);
            button.textContent = "FAILED";

            setTimeout(function () {
                button.textContent = "COPY";
            }, 1200);
        }
    }

    // Render history
    function renderHistory() {
        if (!historyList) {
            return;
        }

        historyList.innerHTML = "";

        if (historyData.length === 0) {
            const emptyMessage = document.createElement("p");

            emptyMessage.className = "history-empty";
            emptyMessage.textContent = "No calculation history yet.";

            historyList.appendChild(emptyMessage);
            return;
        }

        historyData.forEach(function (item) {
            const historyItem = document.createElement("div");
            historyItem.className = "calculator-history-item";

            const details = document.createElement("div");
            details.className = "calculator-history-details";

            const expression = document.createElement("div");
            expression.className = "history-expression";
            expression.textContent = item.expression;

            const result = document.createElement("div");
            result.className = "history-result";
            result.textContent = "= " + item.result;

            const date = document.createElement("div");
            date.className = "history-date";
            date.textContent = formatDate(item.timestamp);

            const copyButton = document.createElement("button");
            copyButton.type = "button";
            copyButton.className = "history-copy-button";
            copyButton.textContent = "COPY";

            copyButton.addEventListener("click", function () {
                copyResult(item.result, copyButton);
            });

            details.appendChild(expression);
            details.appendChild(result);
            details.appendChild(date);

            historyItem.appendChild(details);
            historyItem.appendChild(copyButton);

            historyList.appendChild(historyItem);
        });
    }

    // Clear history
    function clearHistory() {
        if (historyData.length === 0) {
            return;
        }

        const confirmed = window.confirm(
            "Are you sure you want to clear calculator history?"
        );

        if (!confirmed) {
            return;
        }

        historyData = [];

        saveHistory();
        renderHistory();
    }

    // Listen for calculator results
    window.addEventListener(
        "maddy:calculator-result",
        function (event) {
            if (!event.detail) {
                return;
            }

            addHistory(
                event.detail.expression,
                event.detail.result
            );
        }
    );

    // Clear button
    if (clearButton) {
        clearButton.addEventListener("click", clearHistory);
    }

    // Public API
    window.MADDYCalculatorHistory = {
        getHistory: function () {
            return historyData.slice();
        },

        addHistory: addHistory,

        clearHistory: function () {
            historyData = [];
            saveHistory();
            renderHistory();
        },

        renderHistory: renderHistory
    };

    // Initialize
    loadHistory();

})();