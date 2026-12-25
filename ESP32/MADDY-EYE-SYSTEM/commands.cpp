#include "commands.h"
#include "MaddyNetwork.h"
#include "voice.h"
#include "display.h"
#include "expressions.h"
#include "microphone.h"

// =====================================
// CHECK COMMANDS
// =====================================

void checkCommands() {
  handleSerialCommands();
}

// =====================================
// SERIAL COMMAND INPUT
// =====================================

void handleSerialCommands() {

  if (!Serial.available()) return;

  String command = Serial.readStringUntil('\n');

  command.trim();
  command.toUpperCase();

  if (command.length() == 0) return;

  Serial.print("COMMAND RECEIVED: ");
  Serial.println(command);

  processCommand(command);
}

// =====================================
// PROCESS COMMAND
// =====================================

void processCommand(String command) {

  command.trim();
  command.toUpperCase();

  executeCommand(command);
}

// =====================================
// EXECUTE COMMAND
// =====================================

void executeCommand(String command) {

  // WIFI RESET
  if (command == "WIFI_RESET") {

    Serial.println("RESETTING WIFI");

    WiFiManager wifiManager;
    wifiManager.resetSettings();

    showMessage("WIFI RESET");

    delay(1000);

    ESP.restart();

    return;
  }

  // WIFI STATUS
  if (command == "WIFI_STATUS") {

    if (isWiFiConnected()) {
      showMessage("WIFI CONNECTED");
    } else {
      showMessage("WIFI OFFLINE");
    }

    return;
  }

  // BACKEND STATUS
  if (command == "BACKEND_STATUS") {

    if (isBackendConnected()) {
      showMessage("SERVER ONLINE");
    } else {
      showMessage("SERVER OFFLINE");
    }

    return;
  }

  // RECORD AUDIO
  if (command == "RECORD") {

    Serial.println("VOICE RECORD REQUESTED");

    if (recordAudio()) {

      Serial.println("AUDIO READY");

      uploadAudio();

    } else {

      Serial.println("RECORDING FAILED");

      showMessage("MIC ERROR");
    }

    return;
  }

  // EXPRESSION
  if (command.startsWith("EXPRESSION ")) {

    String expression =
      command.substring(11);

    setExpression(expression);

    return;
  }

  // VARIANT
  if (command.startsWith("VARIANT ")) {

    setExpression(command);

    return;
  }

  // ANIMATION
  if (command.startsWith("ANIMATION ")) {

    setExpression(command);

    return;
  }

  // LISTENING MODE
  if (command == "LISTEN") {

    setExpression("LISTENING");

    return;
  }

  // NORMAL MODE
  if (command == "NORMAL") {

    setExpression("NORMAL");

    return;
  }

  // ROBOT COMMAND
  handleRobotCommand(command);
}

// =====================================
// ROBOT COMMAND HANDLER
// =====================================

void handleRobotCommand(String command) {

  setExpression(command);

  Serial.print("ROBOT MODE: ");
  Serial.println(command);
}

