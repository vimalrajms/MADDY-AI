#ifndef MADDY_MICROPHONE_H
#define MADDY_MICROPHONE_H

#include "config.h"

// =====================================
// MICROPHONE GLOBAL VARIABLES
// =====================================

extern int32_t micBuffer[256];

extern float micLevel;

extern bool microphoneReady;

extern unsigned long lastMicUpdate;

// =====================================
// MICROPHONE FUNCTIONS
// =====================================

bool setupMicrophone();

void readMicrophone();

#endif
