#include "MaddyNetwork.h"
#include "display.h"
#include "expressions.h"

// =====================================
// NETWORK GLOBAL VARIABLES
// =====================================

WebSocketsClient webSocket;

bool wifiReady = false;

bool backendConnected = false;

// =====================================
// WIFI CONNECTION
// =====================================

void connectWiFi() {

  Serial.println();
  Serial.println("MADDY WIFI CONNECTING");

  showMessage("WIFI CONNECT");

  WiFi.mode(WIFI_STA);
  WiFi.setAutoReconnect(true);

  WiFiManager wifiManager;

  wifiManager.setConfigPortalTimeout(180);

  bool connected = wifiManager.autoConnect(
    "MADDY-SETUP"
  );

  if (connected && WiFi.status() == WL_CONNECTED) {

    wifiReady = true;

    Serial.println("WIFI CONNECTED");

    Serial.print("IP ADDRESS: ");
    Serial.println(WiFi.localIP());

    showMessage("WIFI READY");

    delay(1000);

  } else {

    wifiReady = false;

    Serial.println("WIFI CONNECTION FAILED");

    showMessage("WIFI FAILED");

    delay(1000);
  }
}

// =====================================
// WEBSOCKET EVENT
// =====================================

void webSocketEvent(
  WStype_t type,
  uint8_t* payload,
  size_t length
) {

  switch (type) {

    case WStype_DISCONNECTED:

      backendConnected = false;

      Serial.println("MADDY SERVER DISCONNECTED");

      break;

    case WStype_CONNECTED:

      backendConnected = true;

      Serial.println("MADDY SERVER CONNECTED");

      Serial.println(
        (const char*)payload
      );

      break;

    case WStype_TEXT: {

      Serial.println();
      Serial.println("SERVER MESSAGE:");

      String message;

      for (size_t i = 0; i < length; i++) {
        message += (char)payload[i];
      }

      Serial.println(message);

      JsonDocument doc;

      DeserializationError error =
        deserializeJson(doc, message);

      if (error) {

        Serial.println("JSON PARSE ERROR");

        break;
      }

      String messageType =
        doc["type"] | "";

      if (messageType == "expression") {

        String expression =
          doc["expression"] | "NORMAL";

        setExpression(expression);

        Serial.print("EXPRESSION: ");
        Serial.println(expression);
      }

      else if (messageType == "ai_response") {

        String reply =
          doc["reply"] | "No response received";

        Serial.println("AI RESPONSE:");

        Serial.println(reply);

        showAIResponse(reply);
      }

      else if (messageType == "ack") {

        Serial.println("SERVER ACKNOWLEDGED");
      }

      else if (messageType == "command") {

        String command =
          doc["command"] | "";

        if (command.length() > 0) {
          setExpression(command);
        }
      }

      break;
    }

    case WStype_ERROR:

      Serial.println("WEBSOCKET ERROR");

      backendConnected = false;

      break;

    case WStype_PING:

      Serial.println("SERVER PING");

      break;

    case WStype_PONG:

      Serial.println("SERVER PONG");

      break;

    default:

      break;
  }
}

// =====================================
// BACKEND CONNECTION
// =====================================

void connectBackend() {

  if (WiFi.status() != WL_CONNECTED) {

    wifiReady = false;
    backendConnected = false;

    Serial.println("WIFI REQUIRED");

    return;
  }

  wifiReady = true;

  Serial.println("CONNECTING MADDY BACKEND");

  showMessage("MADDY CLOUD");

  webSocket.disconnect();

  webSocket.beginSSL(
    MADDY_BACKEND_HOST,
    MADDY_BACKEND_PORT,
    MADDY_WEBSOCKET_PATH
  );

  webSocket.onEvent(webSocketEvent);

  webSocket.setReconnectInterval(5000);

  webSocket.enableHeartbeat(
    15000,
    3000,
    2
  );

  Serial.println("WEBSOCKET INITIALIZED");
}

// =====================================
// HANDLE WEBSOCKET
// =====================================

void handleWebSocket() {

  if (WiFi.status() != WL_CONNECTED) {

    wifiReady = false;
    backendConnected = false;

    return;
  }

  wifiReady = true;

  webSocket.loop();
}

// =====================================
// NETWORK STATUS
// =====================================

bool isWiFiConnected() {

  return WiFi.status() == WL_CONNECTED;
}

bool isBackendConnected() {

  return backendConnected;
}

