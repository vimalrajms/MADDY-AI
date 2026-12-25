#include "expressions.h"
#include "display.h"

// =====================================
// GLOBAL VARIABLES
// =====================================

EyeMode currentMode = SMILE;

unsigned long lastFrame = 0;
unsigned long nextBlinkTime = 0;
unsigned long blinkStartTime = 0;

bool blinking = false;

int blinkHeight = 32;

int lookX = 0;
int lookY = 0;

static uint8_t eyeVariant = 0;
static uint8_t animationVariant = 0;

// =====================================
// THICK CURVE
// =====================================

void drawThickCurve(
  int x1, int y1,
  int cx, int cy,
  int x2, int y2,
  int thickness
) {
  for (int i = 0; i <= 40; i++) {
    float t = i / 40.0f;
    float u = 1.0f - t;

    float x = u*u*x1 + 2*u*t*cx + t*t*x2;
    float y = u*u*y1 + 2*u*t*cy + t*t*y2;

    display.fillCircle(
      (int)x, (int)y,
      thickness,
      SSD1306_WHITE
    );
  }
}

// =====================================
// BASE EYES
// =====================================

void drawSmileEye(int x, int y) {
  drawThickCurve(x, y+18, x+21, y-8, x+42, y+18, 3);
  display.fillCircle(x+21, y+5, 2, SSD1306_WHITE);
}

void drawNormalEye(int x, int y, int pupilX, int pupilY) {
  display.fillRoundRect(x, y, 44, 32, 12, SSD1306_WHITE);

  display.fillCircle(
    x+22+pupilX,
    y+16+pupilY,
    7,
    SSD1306_BLACK
  );

  display.fillCircle(
    x+20+pupilX,
    y+13+pupilY,
    2,
    SSD1306_WHITE
  );
}

void drawAngryEye(int x, int y) {
  display.fillRoundRect(x, y+5, 44, 25, 7, SSD1306_WHITE);
  display.fillCircle(x+22, y+19, 7, SSD1306_BLACK);

  display.fillTriangle(
    x, y,
    x+44, y+12,
    x+44, y,
    SSD1306_WHITE
  );
}

void drawBeastEye(int x, int y) {
  display.fillRoundRect(x, y+5, 44, 26, 7, SSD1306_WHITE);

  display.fillTriangle(
    x, y+3,
    x+44, y+13,
    x+44, y+3,
    SSD1306_WHITE
  );

  display.fillCircle(x+22, y+19, 8, SSD1306_BLACK);
  display.drawLine(x+22, y+12, x+22, y+26, SSD1306_WHITE);
}

void drawSleepyEye(int x, int y) {
  display.fillRoundRect(x, y+10, 44, 15, 8, SSD1306_WHITE);
  display.fillRect(x, y+10, 44, 7, SSD1306_BLACK);
  display.drawLine(x+5, y+26, x+39, y+26, SSD1306_WHITE);
}

void drawCyberEye(int x, int y) {
  display.drawRoundRect(x, y+3, 44, 31, 8, SSD1306_WHITE);
  display.fillRoundRect(x+5, y+8, 34, 21, 5, SSD1306_WHITE);
  display.fillCircle(x+22, y+18, 8, SSD1306_BLACK);
  display.fillCircle(x+22, y+18, 3, SSD1306_WHITE);
}

void drawThinkingEye(int x, int y) {
  display.fillRoundRect(x, y+2, 44, 30, 12, SSD1306_WHITE);
  display.fillCircle(x+31, y+9, 7, SSD1306_BLACK);
  display.fillCircle(x+29, y+7, 2, SSD1306_WHITE);
}

void drawCoolEye(int x, int y) {
  display.fillRoundRect(x, y+7, 44, 23, 5, SSD1306_WHITE);
  display.fillRect(x, y+7, 44, 8, SSD1306_BLACK);
  display.fillCircle(x+22, y+20, 6, SSD1306_BLACK);
}

void drawSurprisedEye(int x, int y) {
  display.fillCircle(x+22, y+17, 16, SSD1306_WHITE);
  display.fillCircle(x+22, y+17, 8, SSD1306_BLACK);
  display.fillCircle(x+19, y+14, 2, SSD1306_WHITE);
}

// =====================================
// LOVE EYES
// =====================================

void drawHeartEye(int x, int y, int pulse) {
  int r = 9 + pulse;

  display.fillCircle(x+12, y+10, r, SSD1306_WHITE);
  display.fillCircle(x+30, y+10, r, SSD1306_WHITE);

  display.fillTriangle(
    x+2, y+13,
    x+40, y+13,
    x+21, y+38+pulse,
    SSD1306_WHITE
  );
}

void drawLove() {
  int pulse = (sin(millis()/180.0) + 1.0) * 2;

  drawHeartEye(8, 12, pulse);
  drawHeartEye(80, 12, pulse);
}

void drawShy() {
  drawNormalEye(12, 20, 0, 7);
  drawNormalEye(72, 20, 0, 7);
  display.drawLine(17,54,29,54,SSD1306_WHITE);
  display.drawLine(99,54,111,54,SSD1306_WHITE);
}

void drawBlush() {
  drawSmileEye(12,18);
  drawSmileEye(72,18);

  display.drawLine(5,49,15,53,SSD1306_WHITE);
  display.drawLine(18,49,28,53,SSD1306_WHITE);
  display.drawLine(100,49,110,53,SSD1306_WHITE);
  display.drawLine(113,49,123,53,SSD1306_WHITE);
}

void drawExcited() {
  drawSurprisedEye(12,17);
  drawSurprisedEye(72,17);

  display.drawLine(27,0,27,5,SSD1306_WHITE);
  display.drawLine(101,0,101,5,SSD1306_WHITE);
}

void drawLaugh() {
  drawThickCurve(10,40,32,8,56,40,4);
  drawThickCurve(72,40,96,8,118,40,4);
}

void drawConfused() {
  drawNormalEye(12,20,-7,-3);
  drawNormalEye(72,20,7,3);

  display.drawLine(12,12,52,5,SSD1306_WHITE);
  display.drawLine(76,5,116,12,SSD1306_WHITE);
}

void drawCurious() {
  drawNormalEye(12,17,0,-6);
  drawNormalEye(72,17,0,-6);
}

void drawProud() {
  drawCoolEye(12,17);
  drawCoolEye(72,17);
}

void drawListening() {
  drawNormalEye(12,18,0,0);
  drawNormalEye(72,18,0,0);
  display.drawCircle(64,32,3,SSD1306_WHITE);
}

void drawAlert() {
  drawCyberEye(12,17);
  drawCyberEye(72,17);
  display.drawRect(2,5,124,54,SSD1306_WHITE);
}

void drawWink() {
  drawNormalEye(10,20,lookX,lookY);
  drawThickCurve(75,40,96,25,117,40,3);
}

// =====================================
// BLINK SYSTEM
// =====================================

void updateBlink() {
  if (currentMode == LOVE) {
    blinking = false;
    blinkHeight = 32;
    return;
  }

  unsigned long now = millis();

  if (nextBlinkTime == 0) {
    nextBlinkTime = now + random(3000,5000);
  }

  if (!blinking && now >= nextBlinkTime) {
    blinking = true;
    blinkStartTime = now;
  }

  if (blinking) {
    unsigned long elapsed = now - blinkStartTime;

    if (elapsed < 100) {
      blinkHeight = map(elapsed,0,100,32,2);
    }
    else if (elapsed < 150) {
      blinkHeight = 2;
    }
    else if (elapsed < 250) {
      blinkHeight = map(elapsed,150,250,2,32);
    }
    else {
      blinking = false;
      blinkHeight = 32;
      nextBlinkTime = now + random(3000,5000);
    }
  }
}

void drawBlinkEyes() {
  display.fillRect(8,14,52,40,SSD1306_BLACK);
  display.fillRect(68,14,52,40,SSD1306_BLACK);

  display.fillRoundRect(
    12,33-blinkHeight/2,44,blinkHeight,5,SSD1306_WHITE
  );

  display.fillRoundRect(
    72,33-blinkHeight/2,44,blinkHeight,5,SSD1306_WHITE
  );
}

// =====================================
// 25 EYE VARIATIONS
// =====================================

void applyEyeVariant(int x, int y, int variant) {
  int px = 0;
  int py = 0;

  switch (variant % 25) {
    case 0: px=0; py=0; break;
    case 1: px=-4; py=0; break;
    case 2: px=4; py=0; break;
    case 3: px=0; py=-4; break;
    case 4: px=0; py=4; break;
    case 5: px=-3; py=-3; break;
    case 6: px=3; py=-3; break;
    case 7: px=-3; py=3; break;
    case 8: px=3; py=3; break;
    case 9: px=-6; py=0; break;
    case 10: px=6; py=0; break;
    case 11: px=0; py=-6; break;
    case 12: px=0; py=6; break;
    case 13: px=-5; py=-2; break;
    case 14: px=5; py=-2; break;
    case 15: px=-5; py=2; break;
    case 16: px=5; py=2; break;
    case 17: px=-2; py=-5; break;
    case 18: px=2; py=-5; break;
    case 19: px=-2; py=5; break;
    case 20: px=2; py=5; break;
    case 21: px=-7; py=-2; break;
    case 22: px=7; py=-2; break;
    case 23: px=-7; py=2; break;
    case 24: px=7; py=2; break;
  }

  drawNormalEye(x,y,px,py);
}

// =====================================
// MAIN EYE RENDERER
// =====================================

void drawEyes() {
  display.clearDisplay();

  int x1=12;
  int x2=72;
  int y=17;

  switch (currentMode) {
    case SMILE:
    case HAPPY:
      drawSmileEye(x1,y);
      drawSmileEye(x2,y);
      break;

    case NORMAL:
      applyEyeVariant(x1,y,eyeVariant);
      applyEyeVariant(x2,y,eyeVariant);
      break;

    case ANGRY:
      drawAngryEye(x1,y);
      drawAngryEye(x2,y);
      break;

    case BEAST:
      drawBeastEye(x1,y);
      drawBeastEye(x2,y);
      break;

    case COOL:
      drawCoolEye(x1,y);
      drawCoolEye(x2,y);
      break;

    case CYBER:
      drawCyberEye(x1,y);
      drawCyberEye(x2,y);
      break;

    case SLEEPY:
      drawSleepyEye(x1,y);
      drawSleepyEye(x2,y);
      break;

    case THINKING:
      drawThinkingEye(x1,y);
      drawThinkingEye(x2,y);
      break;

    case WINK:
      drawWink();
      break;

    case SCAN:
      applyEyeVariant(x1,y,eyeVariant);
      applyEyeVariant(x2,y,eyeVariant);
      display.drawFastVLine((millis()/20)%128,5,52,SSD1306_WHITE);
      break;

    case SURPRISED:
      drawSurprisedEye(x1,y);
      drawSurprisedEye(x2,y);
      break;

    case LOVE: drawLove(); break;
    case SHY: drawShy(); break;
    case BLUSH: drawBlush(); break;
    case EXCITED: drawExcited(); break;
    case LAUGH: drawLaugh(); break;
    case CONFUSED: drawConfused(); break;
    case CURIOUS: drawCurious(); break;
    case PROUD: drawProud(); break;
    case LISTENING: drawListening(); break;
    case ALERT: drawAlert(); break;
  }

  if (blinking && currentMode != LOVE) {
    drawBlinkEyes();
  }

  display.display();
}

// =====================================
// EXPRESSION COMMAND
// =====================================

void setExpression(String command) {
  command.trim();
  command.toUpperCase();

  if (command == "SMILE") currentMode=SMILE;
  else if (command == "NORMAL") currentMode=NORMAL;
  else if (command == "HAPPY") currentMode=HAPPY;
  else if (command == "ANGRY") currentMode=ANGRY;
  else if (command == "BEAST") currentMode=BEAST;
  else if (command == "COOL") currentMode=COOL;
  else if (command == "CYBER") currentMode=CYBER;
  else if (command == "SLEEPY") currentMode=SLEEPY;
  else if (command == "THINKING") currentMode=THINKING;
  else if (command == "WINK") currentMode=WINK;
  else if (command == "SCAN") currentMode=SCAN;
  else if (command == "SURPRISED") currentMode=SURPRISED;
  else if (command == "LOVE") currentMode=LOVE;
  else if (command == "SHY") currentMode=SHY;
  else if (command == "BLUSH") currentMode=BLUSH;
  else if (command == "EXCITED") currentMode=EXCITED;
  else if (command == "LAUGH") currentMode=LAUGH;
  else if (command == "CONFUSED") currentMode=CONFUSED;
  else if (command == "CURIOUS") currentMode=CURIOUS;
  else if (command == "PROUD") currentMode=PROUD;
  else if (command == "LISTENING") currentMode=LISTENING;
  else if (command == "ALERT") currentMode=ALERT;
  else if (command.startsWith("VARIANT ")) {
    eyeVariant = command.substring(8).toInt() % 25;
    currentMode = NORMAL;
  }
  else if (command.startsWith("ANIMATION ")) {
    animationVariant = command.substring(10).toInt() % 25;
    currentMode = NORMAL;
    lookX = (animationVariant % 5 - 2) * 2;
    lookY = (animationVariant / 5 - 2) * 2;
  }
  else {
    Serial.println("UNKNOWN EXPRESSION");
    return;
  }

  blinking = false;
  nextBlinkTime = millis() + random(3000,5000);

  drawEyes();

  Serial.print("MADDY MODE: ");
  Serial.println(command);
}
