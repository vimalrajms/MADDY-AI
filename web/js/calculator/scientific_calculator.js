"use strict";

(() => {
    const display = document.getElementById("calculator-display");
    const expressionDisplay = document.getElementById("calculator-history-display");
    const statusDisplay = document.getElementById("calculator-status");
    const buttons = document.querySelectorAll(".calc-btn");

    const degreeButton = document.getElementById("angle-mode");
    const radianButton = document.getElementById("rad-mode");

    if (!display) {
        console.error("MADDY Calculator: Display element not found.");
        return;
    }

    let expression = "";
    let answer = 0;
    let angleMode = "DEG";
    let justCalculated = false;

    const MAX_LENGTH = 250;

    function updateDisplay() {
        display.value = expression || "0";
    }

    function updateStatus(message) {
        if (statusDisplay) {
            statusDisplay.textContent = message;
        }
    }

    function updateExpressionDisplay(message) {
        if (expressionDisplay) {
            expressionDisplay.textContent = message;
        }
    }

    function setAngleMode(mode) {
        angleMode = mode;

        degreeButton?.classList.toggle("active", mode === "DEG");
        radianButton?.classList.toggle("active", mode === "RAD");

        updateStatus("ANGLE MODE: " + mode);
    }

    function appendValue(value) {
        if (justCalculated) {
            const isOperator = ["+", "-", "*", "/", "^", "%", "!"].includes(value);

            if (!isOperator && value !== "Ans") {
                expression = "";
            }

            justCalculated = false;
        }

        if (expression.length >= MAX_LENGTH) {
            updateStatus("Maximum expression length reached.");
            return;
        }

        if (value === "Ans") {
            expression += String(answer);
        } else {
            expression += value;
        }

        updateDisplay();
        updateStatus("CALCULATOR READY");
    }

    function clearCalculator() {
        expression = "";
        justCalculated = false;

        updateDisplay();
        updateExpressionDisplay("MADDY SCIENTIFIC");
        updateStatus("CLEARED");
    }

    function deleteLast() {
        if (justCalculated) {
            expression = "";
            justCalculated = false;
        } else {
            expression = expression.slice(0, -1);
        }

        updateDisplay();
        updateStatus("EDITING");
    }

    function insertFunction(name) {
        if (justCalculated) {
            expression = "";
            justCalculated = false;
        }

        if (!["sin", "cos", "tan", "log", "ln", "sqrt"].includes(name)) {
            return;
        }

        expression += name + "(";

        updateDisplay();
        updateStatus("FUNCTION: " + name.toUpperCase());
    }

    function applySquare() {
        if (!expression) return;

        if (justCalculated) {
            justCalculated = false;
        }

        expression = "(" + expression + ")^2";

        updateDisplay();
        updateStatus("SQUARE APPLIED");
    }

    function applyPower() {
        if (!expression) return;

        justCalculated = false;
        expression += "^";

        updateDisplay();
        updateStatus("POWER");
    }

    function applySign() {
        if (!expression) {
            expression = "-";
        } else {
            expression = "-(" + expression + ")";
        }

        justCalculated = false;
        updateDisplay();
    }

    function applyFactorial() {
        if (!expression) return;

        justCalculated = false;
        expression += "!";

        updateDisplay();
    }

    function applyPercent() {
        if (!expression) return;

        justCalculated = false;
        expression += "%";

        updateDisplay();
    }

    function factorial(value) {
        if (!Number.isInteger(value) || value < 0 || value > 170) {
            throw new Error("Factorial requires an integer from 0 to 170.");
        }

        let result = 1;

        for (let i = 2; i <= value; i++) {
            result *= i;
        }

        return result;
    }

    function tokenize(input) {
        const tokens = [];
        let index = 0;

        while (index < input.length) {
            const remaining = input.slice(index);

            if (/^\s+/.test(remaining)) {
                index += remaining.match(/^\s+/)[0].length;
                continue;
            }

            const numberMatch = remaining.match(
                /^(?:\d+\.?\d*|\.\d+)(?:e[+-]?\d+)?/i
            );

            if (numberMatch) {
                tokens.push({
                    type: "number",
                    value: Number(numberMatch[0])
                });

                index += numberMatch[0].length;
                continue;
            }

            const identifierMatch = remaining.match(/^[a-zA-Z]+/);

            if (identifierMatch) {
                const name = identifierMatch[0].toLowerCase();

                if (!["sin", "cos", "tan", "log", "ln", "sqrt", "pi", "e"].includes(name)) {
                    throw new Error("Unknown function or constant: " + name);
                }

                tokens.push({
                    type: "identifier",
                    value: name
                });

                index += identifierMatch[0].length;
                continue;
            }

            const character = input[index];

            if ("+-*/^()%!".includes(character)) {
                tokens.push({
                    type: "operator",
                    value: character
                });

                index++;
                continue;
            }

            throw new Error("Invalid character: " + character);
        }

        return tokens;
    }

    function parseExpression(input) {
        const tokens = tokenize(input);
        let position = 0;

        function peek() {
            return tokens[position];
        }

        function consume(value) {
            if (peek() && peek().value === value) {
                position++;
                return true;
            }

            return false;
        }

        function parsePrimary() {
            const token = peek();

            if (!token) {
                throw new Error("Incomplete expression.");
            }

            if (consume("(")) {
                const value = parseAdditive();

                if (!consume(")")) {
                    throw new Error("Missing closing bracket.");
                }

                return value;
            }

            if (token.type === "number") {
                position++;
                return token.value;
            }

            if (token.type === "identifier") {
                position++;

                if (token.value === "pi") return Math.PI;
                if (token.value === "e") return Math.E;

                const functionName = token.value;

                if (!consume("(")) {
                    throw new Error("Function requires parentheses.");
                }

                const argument = parseAdditive();

                if (!consume(")")) {
                    throw new Error("Missing function closing bracket.");
                }

                return applyFunction(functionName, argument);
            }

            throw new Error("Unexpected expression.");
        }

        function parsePostfix() {
            let value = parsePrimary();

            while (true) {
                if (consume("!")) {
                    value = factorial(value);
                } else if (consume("%")) {
                    value /= 100;
                } else {
                    break;
                }
            }

            return value;
        }

        function parsePower() {
            const left = parsePostfix();

            if (consume("^")) {
                const right = parseUnary();
                return Math.pow(left, right);
            }

            return left;
        }

        function parseUnary() {
            if (consume("+")) return parseUnary();
            if (consume("-")) return -parseUnary();

            return parsePower();
        }

        function parseMultiplicative() {
            let value = parseUnary();

            while (true) {
                if (consume("*")) {
                    value *= parseUnary();
                } else if (consume("/")) {
                    const divisor = parseUnary();

                    if (divisor === 0) {
                        throw new Error("Division by zero.");
                    }

                    value /= divisor;
                } else {
                    break;
                }
            }

            return value;
        }

        function parseAdditive() {
            let value = parseMultiplicative();

            while (true) {
                if (consume("+")) {
                    value += parseMultiplicative();
                } else if (consume("-")) {
                    value -= parseMultiplicative();
                } else {
                    break;
                }
            }

            return value;
        }

        const result = parseAdditive();

        if (position < tokens.length) {
            throw new Error("Invalid expression.");
        }

        if (!Number.isFinite(result)) {
            throw new Error("Result is outside the supported range.");
        }

        return result;
    }

    function applyFunction(name, value) {
        const angle = angleMode === "DEG"
            ? value * Math.PI / 180
            : value;

        switch (name) {
            case "sin":
                return Math.sin(angle);

            case "cos":
                return Math.cos(angle);

            case "tan":
                if (Math.abs(Math.cos(angle)) < 1e-12) {
                    throw new Error("Tangent is undefined at this angle.");
                }

                return Math.tan(angle);

            case "log":
                if (value <= 0) {
                    throw new Error("Log requires a positive number.");
                }

                return Math.log10(value);

            case "ln":
                if (value <= 0) {
                    throw new Error("Natural log requires a positive number.");
                }

                return Math.log(value);

            case "sqrt":
                if (value < 0) {
                    throw new Error("Square root of a negative number is not real.");
                }

                return Math.sqrt(value);

            default:
                throw new Error("Unsupported function.");
        }
    }

    function formatResult(value) {
        if (Object.is(value, -0)) {
            value = 0;
        }

        return Number(value.toPrecision(12)).toString();
    }

    function calculate() {
        if (!expression.trim()) {
            updateStatus("ENTER AN EXPRESSION");
            return;
        }

        const originalExpression = expression;

        try {
            const result = parseExpression(originalExpression);
            const formattedResult = formatResult(result);

            answer = result;

            updateExpressionDisplay(originalExpression + " =");

            expression = formattedResult;
            updateDisplay();

            updateStatus("CALCULATION SUCCESSFUL");

            justCalculated = true;

            window.dispatchEvent(
                new CustomEvent("maddy:calculator-result", {
                    detail: {
                        expression: originalExpression,
                        result: formattedResult,
                        timestamp: new Date().toISOString()
                    }
                })
            );

        } catch (error) {
            updateStatus(error.message || "CALCULATION ERROR");
            console.error("MADDY Calculator:", error);
        }
    }

    buttons.forEach(button => {
        button.addEventListener("click", () => {
            const value = button.dataset.value;
            const action = button.dataset.action;

            if (value !== undefined) {
                appendValue(value);
                return;
            }

            switch (action) {
                case "clear":
                    clearCalculator();
                    break;

                case "delete":
                    deleteLast();
                    break;

                case "sin":
                case "cos":
                case "tan":
                case "log":
                case "ln":
                case "sqrt":
                    insertFunction(action);
                    break;

                case "square":
                    applySquare();
                    break;

                case "power":
                    applyPower();
                    break;

                case "pi":
                    appendValue("pi");
                    break;

                case "e":
                    appendValue("e");
                    break;

                case "open":
                    appendValue("(");
                    break;

                case "close":
                    appendValue(")");
                    break;

                case "factorial":
                    applyFactorial();
                    break;

                case "percent":
                    applyPercent();
                    break;

                case "sign":
                    applySign();
                    break;

                case "calculate":
                    calculate();
                    break;
            }
        });
    });

    degreeButton?.addEventListener("click", () => setAngleMode("DEG"));
    radianButton?.addEventListener("click", () => setAngleMode("RAD"));

    document.addEventListener("keydown", event => {
        const target = event.target;

        if (
            target &&
            (target.tagName === "INPUT" || target.tagName === "TEXTAREA") &&
            target.id !== "calculator-display"
        ) {
            return;
        }

        if (/^[0-9.]$/.test(event.key)) {
            appendValue(event.key);
        } else if (["+", "-", "*", "/", "(", ")", "^", "%", "!"].includes(event.key)) {
            appendValue(event.key);
        } else if (event.key === "Enter" || event.key === "=") {
            event.preventDefault();
            calculate();
        } else if (event.key === "Backspace") {
            deleteLast();
        } else if (event.key === "Escape") {
            clearCalculator();
        }
    });

    setAngleMode("DEG");
    updateDisplay();
    updateStatus("CALCULATOR READY");

    window.MADDYCalculator = {
        calculate,
        clear: clearCalculator,
        getAnswer: () => answer,
        getExpression: () => expression,
        setAngleMode
    };
})();