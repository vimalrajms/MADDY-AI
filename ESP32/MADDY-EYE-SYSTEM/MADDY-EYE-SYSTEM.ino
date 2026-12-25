#include "config.h"
#include "display.h"
#include "expressions.h"
#include "microphone.h"
#include "voice.h"
#include "MaddyNetwork.h"
#include "commands.h"

// =====================================
// OLED DISPLAY OBJECT
// =====================================

Adafruit_SSD1306 display(
  SCREEN_WIDTH,
  SCREEN_HEIGHT,
  &Wire,
  OLED_RESET
);

// =====================================
// DISPLAY RESPONSE CONTROL
// =====================================

unsigned long aiResponseHoldUntil = 0;

// =====================================
// SETUP
// =====================================

void setup() {

  Serial.begin(115200);

  delay(500);

  Serial.println();
  Serial.println("================================");
  Serial.println("       MADDY ROBOT SYSTEM");
  Serial.println("================================");

  // OLED INITIALIZATION
  Wire.begin(OLED_SDA, OLED_SCL);

  if (!display.begin(
    SSD1306_SWITCHCAPVCC,
    OLED_ADDRESS
  )) {

    Serial.println("OLED INITIALIZATION FAILED");

    while (true) {
      delay(100);
    }
  }

  display.clearDisplay();
  display.display();

  // STARTUP SCREEN
  startupScreen();

  // MICROPHONE INITIALIZATION
  microphoneReady = setupMicrophone();

  if (microphoneReady) {
    Serial.println("MICROPHONE READY");
  } else {
    Serial.println("MICROPHONE FAILED");
  }

  // WIFI CONNECTION
  connectWiFi();

  // BACKEND CONNECTION
  if (wifiReady) {
    connectBackend();
  }

  // INITIAL EXPRESSION
  setExpression("SMILE");

  Serial.println();
  Serial.println("MADDY INITIALIZATION COMPLETE");
}

// =====================================
// MAIN LOOP
// =====================================

void loop() {

  // WEBSOCKET
  handleWebSocket();

  // SERIAL COMMANDS
  checkCommands();

  // MICROPHONE LEVEL
  readMicrophone();

  // EYE BLINK ANIMATION
  updateBlink();

  // EYE RENDERING
  if (
    millis() - lastFrame >= DISPLAY_FRAME_INTERVAL &&
    millis() >= aiResponseHoldUntil
  ) {

    drawEyes();

    lastFrame = millis();
  }

  // SMALL LOOP DELAY
  delay(2);
}

