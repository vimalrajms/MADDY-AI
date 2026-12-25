#ifndef MADDY_DISPLAY_H
#define MADDY_DISPLAY_H

#include "config.h"

// OLED object
extern Adafruit_SSD1306 display;

// Display functions
void drawBoldText(const char* text, int x, int y, uint8_t size);

void showMessage(String msg);

void startupScreen();

void showAIResponse(String reply);

extern unsigned long aiResponseHoldUntil;

#endif

