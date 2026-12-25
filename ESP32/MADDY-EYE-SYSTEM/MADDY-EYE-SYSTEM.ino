#include <Arduino.h>
#include <Wire.h>
#include <WiFi.h>
#include <WiFiManager.h>
#include <WebSocketsClient.h>
#include <ArduinoJson.h>
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>
#include "driver/i2s.h"
#include <math.h>

// =====================================================
// MADDY AI - COMPLETE ESP32 SYSTEM
// OLED + INMP441 + WIFI + WEBSOCKET
// =====================================================

// ---------------- OLED ----------------

#define SCREEN_WIDTH 128
#define SCREEN_HEIGHT 64
#define OLED_RESET -1
#define OLED_ADDRESS 0x3C

Adafruit_SSD1306 display(
  SCREEN_WIDTH,
  SCREEN_HEIGHT,
  &Wire,
  OLED_RESET
);

// ---------------- MICROPHONE ----------------

#define I2S_PORT I2S_NUM_0

#define MIC_SCK 14
#define MIC_WS 15
#define MIC_SD 32

#define SAMPLE_RATE 16000

int32_t micBuffer[256];

float micLevel = 0;

bool microphoneReady = false;

// ---------------- WIFI ----------------

WiFiManager wifiManager;

bool wifiReady = false;

// ---------------- WEBSOCKET ----------------

WebSocketsClient webSocket;

const char* WS_HOST =
  "maddy-ai-backend.onrender.com";

const uint16_t WS_PORT = 443;

const char* WS_PATH =
  "/api/devices/robot";

bool socketConnected = false;

unsigned long lastBackendMessage = 0;

// =====================================================
// EXPRESSION MODES
// =====================================================

enum EyeMode {
  SMILE,
  NORMAL,
  HAPPY,
  ANGRY,
  BEAST,
  COOL,
  CYBER,
  SLEEPY,
  THINKING,
  WINK,
  SCAN,
  SURPRISED
};

EyeMode currentMode = SMILE;

unsigned long lastFrame = 0;
unsigned long lastMicUpdate = 0;

unsigned long nextBlinkTime = 0;
unsigned long blinkStartTime = 0;

bool blinking = false;

int blinkHeight = 32;

int lookX = 0;
int lookY = 0;

// =====================================================
// TEXT HELPERS
// =====================================================

void drawBoldText(
  const char* text,
  int x,
  int y,
  uint8_t size
) {

  display.setTextSize(size);
  display.setTextColor(SSD1306_WHITE);

  display.setCursor(x, y);
  display.print(text);

  display.setCursor(x + 1, y);
  display.print(text);

  display.setCursor(x, y + 1);
  display.print(text);

  display.setCursor(x + 1, y + 1);
  display.print(text);
}

// =====================================================
// BASIC MESSAGE
// =====================================================

void showMessage(String msg) {

  display.clearDisplay();

  display.setTextColor(SSD1306_WHITE);
  display.setTextSize(2);

  display.setCursor(5, 25);
  display.println(msg);

  display.display();
}

// =====================================================
// STARTUP SCREEN
// =====================================================

void startupScreen() {

  display.clearDisplay();

  drawBoldText("MADDY AI", 15, 22, 2);

  display.display();

  delay(2000);

  display.clearDisplay();

  drawBoldText("VIMAL MS", 15, 22, 2);

  display.display();

  delay(5000);

  display.clearDisplay();
  display.display();
}

// =====================================================
// MICROPHONE SETUP
// =====================================================

bool setupMicrophone() {

  i2s_config_t config = {};

  config.mode = (i2s_mode_t)(
    I2S_MODE_MASTER |
    I2S_MODE_RX
  );

  config.sample_rate = SAMPLE_RATE;

  config.bits_per_sample =
    I2S_BITS_PER_SAMPLE_32BIT;

  config.channel_format =
    I2S_CHANNEL_FMT_ONLY_LEFT;

  config.communication_format =
    I2S_COMM_FORMAT_STAND_I2S;

  config.intr_alloc_flags =
    ESP_INTR_FLAG_LEVEL1;

  config.dma_buf_count = 8;
  config.dma_buf_len = 256;

  config.use_apll = false;
  config.tx_desc_auto_clear = false;
  config.fixed_mclk = 0;

  esp_err_t result = i2s_driver_install(
    I2S_PORT,
    &config,
    0,
    NULL
  );

  if (result != ESP_OK) {

    Serial.println("I2S INSTALL FAILED");

    return false;
  }

  i2s_pin_config_t pinConfig = {};

  pinConfig.bck_io_num = MIC_SCK;
  pinConfig.ws_io_num = MIC_WS;

  pinConfig.data_out_num =
    I2S_PIN_NO_CHANGE;

  pinConfig.data_in_num = MIC_SD;

  result = i2s_set_pin(
    I2S_PORT,
    &pinConfig
  );

  if (result != ESP_OK) {

    Serial.println("I2S PIN ERROR");

    i2s_driver_uninstall(I2S_PORT);

    return false;
  }

  i2s_zero_dma_buffer(I2S_PORT);

  Serial.println("INMP441 READY");

  return true;
}

// =====================================================
// MICROPHONE READING
// =====================================================

void readMicrophone() {

  if (!microphoneReady) return;

  size_t bytesRead = 0;

  esp_err_t result = i2s_read(
    I2S_PORT,
    micBuffer,
    sizeof(micBuffer),
    &bytesRead,
    0
  );

  if (result != ESP_OK || bytesRead == 0) {
    return;
  }

  int count = bytesRead / sizeof(int32_t);

  double total = 0;

  for (int i = 0; i < count; i++) {

    int32_t sample = micBuffer[i] >> 14;

    total +=
      (double)sample * (double)sample;
  }

  if (count > 0) {

    float rms = sqrt(total / count);

    micLevel =
      micLevel * 0.75f +
      rms * 0.25f;
  }

  if (millis() - lastMicUpdate >= 500) {

    Serial.print("MIC LEVEL: ");
    Serial.println(micLevel);

    lastMicUpdate = millis();
  }
}

// =====================================================
// THICK CURVE
// =====================================================

void drawThickCurve(
  int x1,
  int y1,
  int cx,
  int cy,
  int x2,
  int y2,
  int thickness
) {

  for (int i = 0; i <= 40; i++) {

    float t = i / 40.0f;

    float u = 1.0f - t;

    float x =
      u * u * x1 +
      2 * u * t * cx +
      t * t * x2;

    float y =
      u * u * y1 +
      2 * u * t * cy +
      t * t * y2;

    display.fillCircle(
      (int)x,
      (int)y,
      thickness,
      SSD1306_WHITE
    );
  }
}

// =====================================================
// SMILE EYE
// =====================================================

void drawSmileEye(int x, int y) {

  drawThickCurve(
    x,
    y + 18,
    x + 21,
    y - 8,
    x + 42,
    y + 18,
    3
  );

  display.fillCircle(
    x + 21,
    y + 5,
    2,
    SSD1306_WHITE
  );
}

// =====================================================
// NORMAL EYE
// =====================================================

void drawNormalEye(
  int x,
  int y,
  int pupilX,
  int pupilY
) {

  display.fillRoundRect(
    x, y, 44, 32, 12, SSD1306_WHITE
  );

  display.fillCircle(
    x + 22 + pupilX,
    y + 16 + pupilY,
    7,
    SSD1306_BLACK
  );

  display.fillCircle(
    x + 20 + pupilX,
    y + 13 + pupilY,
    2,
    SSD1306_WHITE
  );
}

// =====================================================
// ANGRY EYE
// =====================================================

void drawAngryEye(int x, int y) {

  display.fillRoundRect(
    x, y + 5, 44, 25, 7, SSD1306_WHITE
  );

  display.fillCircle(
    x + 22, y + 19, 7, SSD1306_BLACK
  );

  display.fillTriangle(
    x, y,
    x + 44, y + 12,
    x + 44, y,
    SSD1306_WHITE
  );
}

// =====================================================
// BEAST EYE
// =====================================================

void drawBeastEye(int x, int y) {

  display.fillRoundRect(
    x, y + 5, 44, 26, 7, SSD1306_WHITE
  );

  display.fillTriangle(
    x, y + 3,
    x + 44, y + 13,
    x + 44, y + 3,
    SSD1306_WHITE
  );

  display.fillCircle(
    x + 22, y + 19, 8, SSD1306_BLACK
  );

  display.drawLine(
    x + 22, y + 12,
    x + 22, y + 26,
    SSD1306_WHITE
  );
}

// =====================================================
// SLEEPY EYE
// =====================================================

void drawSleepyEye(int x, int y) {

  display.fillRoundRect(
    x, y + 10, 44, 15, 8, SSD1306_WHITE
  );

  display.fillRect(
    x, y + 10, 44, 7, SSD1306_BLACK
  );

  display.drawLine(
    x + 5, y + 26,
    x + 39, y + 26,
    SSD1306_WHITE
  );
}

// =====================================================
// CYBER EYE
// =====================================================

void drawCyberEye(int x, int y) {

  display.drawRoundRect(
    x, y + 3, 44, 31, 8, SSD1306_WHITE
  );

  display.fillRoundRect(
    x + 5, y + 8, 34, 21, 5, SSD1306_WHITE
  );

  display.fillCircle(
    x + 22, y + 18, 8, SSD1306_BLACK
  );

  display.fillCircle(
    x + 22, y + 18, 3, SSD1306_WHITE
  );
}

// =====================================================
// THINKING EYE
// =====================================================

void drawThinkingEye(int x, int y) {

  display.fillRoundRect(
    x, y + 2, 44, 30, 12, SSD1306_WHITE
  );

  display.fillCircle(
    x + 31, y + 9, 7, SSD1306_BLACK
  );

  display.fillCircle(
    x + 29, y + 7, 2, SSD1306_WHITE
  );
}

// =====================================================
// COOL EYE
// =====================================================

void drawCoolEye(int x, int y) {

  display.fillRoundRect(
    x, y + 7, 44, 23, 5, SSD1306_WHITE
  );

  display.fillRect(
    x, y + 7, 44, 8, SSD1306_BLACK
  );

  display.fillCircle(
    x + 22, y + 20, 6, SSD1306_BLACK
  );
}

// =====================================================
// SURPRISED EYE
// =====================================================

void drawSurprisedEye(int x, int y) {

  display.fillCircle(
    x + 22, y + 17, 16, SSD1306_WHITE
  );

  display.fillCircle(
    x + 22, y + 17, 8, SSD1306_BLACK
  );

  display.fillCircle(
    x + 19, y + 14, 2, SSD1306_WHITE
  );
}

// =====================================================
// WINK
// =====================================================

void drawWink() {

  drawNormalEye(
    10, 20, lookX, lookY
  );

  drawThickCurve(
    75, 40,
    96, 25,
    117, 40,
    3
  );
}

// =====================================================
// BLINK ANIMATION
// =====================================================

void updateBlink() {

  unsigned long now = millis();

  if (nextBlinkTime == 0) {

    nextBlinkTime =
      now + random(3000, 5000);
  }

  if (!blinking && now >= nextBlinkTime) {

    blinking = true;

    blinkStartTime = now;
  }

  if (blinking) {

    unsigned long elapsed =
      now - blinkStartTime;

    if (elapsed < 100) {

      blinkHeight = map(
        elapsed, 0, 100, 32, 2
      );
    }

    else if (elapsed < 150) {

      blinkHeight = 2;
    }

    else if (elapsed < 250) {

      blinkHeight = map(
        elapsed, 150, 250, 2, 32
      );
    }

    else {

      blinking = false;

      blinkHeight = 32;

      nextBlinkTime =
        now + random(3000, 5000);
    }
  }
}

// =====================================================
// BLINK DRAWING
// =====================================================

void drawBlinkEyes() {

  int eyeHeight = blinkHeight;

  display.fillRect(
    8, 14, 52, 40, SSD1306_BLACK
  );

  display.fillRect(
    68, 14, 52, 40, SSD1306_BLACK
  );

  display.fillRoundRect(
    12,
    33 - eyeHeight / 2,
    44,
    eyeHeight,
    5,
    SSD1306_WHITE
  );

  display.fillRoundRect(
    72,
    33 - eyeHeight / 2,
    44,
    eyeHeight,
    5,
    SSD1306_WHITE
  );
}

// =====================================================
// EYE RENDERER
// =====================================================

void drawEyes() {

  display.clearDisplay();

  int leftX = 12;
  int rightX = 72;
  int eyeY = 17;

  if (currentMode == WINK) {

    drawWink();
  }

  else if (
    currentMode == SMILE ||
    currentMode == HAPPY
  ) {

    drawSmileEye(leftX, eyeY);
    drawSmileEye(rightX, eyeY);
  }

  else if (currentMode == NORMAL) {

    drawNormalEye(
      leftX, eyeY, lookX, lookY
    );

    drawNormalEye(
      rightX, eyeY, lookX, lookY
    );
  }

  else if (currentMode == ANGRY) {

    drawAngryEye(leftX, eyeY);
    drawAngryEye(rightX, eyeY);
  }

  else if (currentMode == BEAST) {

    drawBeastEye(leftX, eyeY);
    drawBeastEye(rightX, eyeY);
  }

  else if (currentMode == SLEEPY) {

    drawSleepyEye(leftX, eyeY);
    drawSleepyEye(rightX, eyeY);
  }

  else if (currentMode == CYBER) {

    drawCyberEye(leftX, eyeY);
    drawCyberEye(rightX, eyeY);
  }

  else if (currentMode == COOL) {

    drawCoolEye(leftX, eyeY);
    drawCoolEye(rightX, eyeY);
  }

  else if (currentMode == THINKING) {

    drawThinkingEye(leftX, eyeY);
    drawThinkingEye(rightX, eyeY);
  }

  else if (currentMode == SURPRISED) {

    drawSurprisedEye(leftX, eyeY);
    drawSurprisedEye(rightX, eyeY);
  }

  else if (currentMode == SCAN) {

    drawNormalEye(
      leftX, eyeY, lookX, 0
    );

    drawNormalEye(
      rightX, eyeY, lookX, 0
    );

    int scanX = (millis() / 20) % 120;

    display.drawFastVLine(
      scanX, 5, 52, SSD1306_WHITE
    );
  }

  if (blinking) {
    drawBlinkEyes();
  }

  display.display();
}

// =====================================================
// EXPRESSION COMMAND
// =====================================================

void setExpression(String command) {

  command.trim();
  command.toUpperCase();

  if (command == "SMILE") currentMode = SMILE;

  else if (command == "NORMAL") currentMode = NORMAL;

  else if (command == "HAPPY") currentMode = HAPPY;

  else if (command == "ANGRY") currentMode = ANGRY;

  else if (command == "BEAST") currentMode = BEAST;

  else if (command == "COOL") currentMode = COOL;

  else if (command == "CYBER") currentMode = CYBER;

  else if (command == "SLEEPY") currentMode = SLEEPY;

  else if (command == "THINKING") currentMode = THINKING;

  else if (command == "WINK") currentMode = WINK;

  else if (command == "SCAN") currentMode = SCAN;

  else if (command == "SURPRISED") currentMode = SURPRISED;

  else {

    Serial.println("UNKNOWN EXPRESSION");

    return;
  }

  blinking = false;

  nextBlinkTime = millis() + random(3000, 5000);

  drawEyes();

  Serial.print("MADDY MODE: ");
  Serial.println(command);
}

// =====================================================
// AI RESPONSE DISPLAY
// =====================================================

void showAIResponse(String reply) {

  currentMode = THINKING;

  blinking = false;

  display.clearDisplay();

  display.setTextColor(SSD1306_WHITE);
  display.setTextSize(1);

  display.setCursor(0, 0);
  display.println("MADDY AI");

  display.drawLine(
    0, 10, 127, 10, SSD1306_WHITE
  );

  int y = 15;

  String line = "";

  for (int i = 0; i < reply.length(); i++) {

    char c = reply[i];

    if (c == '\n' || c == ' ') {

      if (line.length() >= 20 || c == '\n') {

        display.setCursor(0, y);
        display.println(line);

        y += 9;

        line = "";

        if (y > 55) {

          display.display();

          delay(600);

          display.clearDisplay();

          display.setCursor(0, 0);
          display.println("MADDY AI");

          display.drawLine(
            0, 10, 127, 10, SSD1306_WHITE
          );

          y = 15;
        }
      }

      if (c == ' ') {
        line += c;
      }
    }

    else {

      line += c;
    }

    display.setCursor(0, y);
    display.print(line);

    display.display();

    webSocket.loop();

    delay(25);
  }

  if (line.length() > 0) {

    display.setCursor(0, y);
    display.println(line);

    display.display();
  }

  lastBackendMessage = millis();
}

// =====================================================
// WEBSOCKET MESSAGE HANDLER
// =====================================================

void webSocketEvent(
  WStype_t type,
  uint8_t* payload,
  size_t length
) {

  switch (type) {

    case WStype_CONNECTED:

      socketConnected = true;

      Serial.println("MADDY BACKEND CONNECTED");

      showMessage("ONLINE");

      delay(700);

      drawEyes();

      break;

    case WStype_DISCONNECTED:

      socketConnected = false;

      Serial.println("BACKEND DISCONNECTED");

      showMessage("OFFLINE");

      break;

    case WStype_TEXT: {

      Serial.println("SERVER MESSAGE:");

      Serial.write(payload, length);

      Serial.println();

      StaticJsonDocument<2048> doc;

      DeserializationError error =
        deserializeJson(doc, payload, length);

      if (error) {

        Serial.println("JSON ERROR");

        break;
      }

      String messageType =
        doc["type"] | "";

      if (messageType == "expression") {

        String command =
          doc["command"] | "NORMAL";

        setExpression(command);
      }

      else if (messageType == "ai_response") {

        String reply =
          doc["reply"] | "";

        if (reply.length() > 0) {

          showAIResponse(reply);
        }
      }

      else if (messageType == "ack") {

        Serial.println("BACKEND ACK RECEIVED");
      }

      break;
    }

    default:
      break;
  }
}

// =====================================================
// WIFI CONNECTION
// =====================================================

void connectWiFi() {

  showMessage("WIFI");

  wifiManager.setConfigPortalTimeout(180);

  wifiManager.setConnectTimeout(30);

  bool connected = wifiManager.autoConnect(
    "MADDY-SETUP"
  );

  if (!connected) {

    Serial.println("WIFI CONNECTION FAILED");

    showMessage("WIFI ERROR");

    delay(2000);

    ESP.restart();
  }

  wifiReady = true;

  Serial.println("WIFI CONNECTED");

  Serial.print("IP ADDRESS: ");

  Serial.println(WiFi.localIP());

  showMessage("WIFI OK");

  delay(1000);
}

// =====================================================
// WEBSOCKET CONNECTION
// =====================================================

void connectBackend() {

  if (!wifiReady) return;

  Serial.println("CONNECTING TO MADDY BACKEND");

  showMessage("AI LINK");

  webSocket.beginSSL(
    WS_HOST,
    WS_PORT,
    WS_PATH
  );

  // Prototype configuration only.
  // Certificate validation must be enabled
  // before production deployment.



  webSocket.onEvent(webSocketEvent);

  webSocket.setReconnectInterval(5000);

}

// =====================================================
// SERIAL COMMANDS
// =====================================================

void checkCommands() {

  if (!Serial.available()) return;

  String command =
    Serial.readStringUntil('\n');

  command.trim();
  command.toUpperCase();

  if (command == "WIFI_RESET") {

    Serial.println("RESETTING WIFI SETTINGS");

    wifiManager.resetSettings();

    delay(500);

    ESP.restart();

    return;
  }

  setExpression(command);
}

// =====================================================
// SETUP
// =====================================================

void setup() {

  Serial.begin(115200);

  Serial.setTimeout(50);

  randomSeed(esp_random());

  Wire.begin(21, 22);

  if (!display.begin(
    SSD1306_SWITCHCAPVCC,
    OLED_ADDRESS
  )) {

    Serial.println("OLED ERROR");

    while (true) {
      delay(100);
    }
  }

  display.clearDisplay();
  display.display();

  // STARTUP

  startupScreen();

  // WIFI

  connectWiFi();

  // WEBSOCKET

  connectBackend();

  // MICROPHONE

  microphoneReady = setupMicrophone();

  if (!microphoneReady) {

    Serial.println("MICROPHONE NOT READY");
  }

  // DEFAULT EYES

  currentMode = SMILE;

  nextBlinkTime = millis() + random(3000, 5000);

  Serial.println();
  Serial.println("================================");
  Serial.println("       MADDY AI READY");
  Serial.println("================================");

  Serial.println("WIFI READY");
  Serial.println("WEBSOCKET STARTED");

  Serial.println("SMILE");
  Serial.println("NORMAL");
  Serial.println("HAPPY");
  Serial.println("ANGRY");
  Serial.println("BEAST");
  Serial.println("COOL");
  Serial.println("CYBER");
  Serial.println("SLEEPY");
  Serial.println("THINKING");
  Serial.println("WINK");
  Serial.println("SCAN");
  Serial.println("SURPRISED");

  Serial.println("WIFI_RESET");

  Serial.println("================================");

  drawEyes();
}

// =====================================================
// MAIN LOOP
// =====================================================

void loop() {

  webSocket.loop();

  checkCommands();

  readMicrophone();

  updateBlink();

  if (millis() - lastFrame >= 80) {

    drawEyes();

    lastFrame = millis();
  }
}