#include "display.h"

// =====================================
// BOLD TEXT
// =====================================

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

// =====================================
// BASIC MESSAGE
// =====================================

void showMessage(String msg) {
  display.clearDisplay();

  display.setTextColor(SSD1306_WHITE);
  display.setTextSize(2);

  display.setCursor(5, 25);
  display.println(msg);

  display.display();
}

// =====================================
// STARTUP SCREEN
// =====================================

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

// =====================================
// AI RESPONSE DISPLAY
// =====================================

void showAIResponse(String reply) {
  display.clearDisplay();

  display.setTextColor(SSD1306_WHITE);
  display.setTextSize(1);

  display.setCursor(0, 0);
  display.println("MADDY AI");

  display.drawLine(0, 10, 127, 10, SSD1306_WHITE);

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

          display.drawLine(0, 10, 127, 10, SSD1306_WHITE);

          y = 15;
        }
      }

      if (c == ' ') {
        line += c;
      }
    } else {
      line += c;
    }

    display.setCursor(0, y);
    display.print(line);
    display.display();

    delay(25);
  }

  if (line.length() > 0) {
    display.setCursor(0, y);
    display.println(line);
    display.display();
  }
  aiResponseHoldUntil = millis() + 5000;
}

