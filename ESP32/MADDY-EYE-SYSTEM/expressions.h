#ifndef MADDY_EXPRESSIONS_H
#define MADDY_EXPRESSIONS_H

#include "config.h"

// Avoid library macro conflict
#ifdef NORMAL
#undef NORMAL
#endif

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
  SURPRISED,
  LOVE,
  SHY,
  BLUSH,
  EXCITED,
  LAUGH,
  CONFUSED,
  CURIOUS,
  PROUD,
  LISTENING,
  ALERT
};

extern EyeMode currentMode;

extern unsigned long lastFrame;
extern unsigned long nextBlinkTime;
extern unsigned long blinkStartTime;

extern bool blinking;
extern int blinkHeight;
extern int lookX;
extern int lookY;

void drawThickCurve(int x1, int y1, int cx, int cy, int x2, int y2, int thickness);

void drawSmileEye(int x, int y);
void drawNormalEye(int x, int y, int pupilX, int pupilY);
void drawAngryEye(int x, int y);
void drawBeastEye(int x, int y);
void drawSleepyEye(int x, int y);
void drawCyberEye(int x, int y);
void drawThinkingEye(int x, int y);
void drawCoolEye(int x, int y);
void drawSurprisedEye(int x, int y);
void drawHeartEye(int x, int y, int pulse);

void drawLove();
void drawShy();
void drawBlush();
void drawExcited();
void drawLaugh();
void drawConfused();
void drawCurious();
void drawProud();
void drawListening();
void drawAlert();
void drawWink();

void updateBlink();
void drawBlinkEyes();
void drawEyes();
void setExpression(String command);

#endif
