#ifndef MADDY_VOICE_H
#define MADDY_VOICE_H

#include "config.h"

// Audio buffer
extern uint8_t *audioBuffer;

// Audio recording status
extern bool audioRecording;
extern bool audioReady;

// WAV functions
void writeWavHeader(uint8_t* buffer, uint32_t dataSize);

// Recording
bool recordAudio();

// Backend upload
bool uploadAudio();

#endif
