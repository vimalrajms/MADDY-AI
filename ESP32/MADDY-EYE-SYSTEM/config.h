#ifndef MADDY_CONFIG_H
#define MADDY_CONFIG_H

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
#include <HTTPClient.h>
#include <WiFiClientSecure.h>

// =====================================
// OLED CONFIGURATION
// =====================================

#define SCREEN_WIDTH 128
#define SCREEN_HEIGHT 64
#define OLED_RESET -1
#define OLED_ADDRESS 0x3C

#define OLED_SDA 21
#define OLED_SCL 22

// =====================================
// MICROPHONE CONFIGURATION
// =====================================

#define I2S_PORT I2S_NUM_0

#define MIC_SCK 14
#define MIC_WS 15
#define MIC_SD 32

#define SAMPLE_RATE 16000

// =====================================
// AUDIO RECORDING CONFIGURATION
// =====================================

#define AUDIO_RECORD_SECONDS 3
#define MADDY_AUDIO_SAMPLE_RATE 16000

#define AUDIO_BITS_PER_SAMPLE 16
#define AUDIO_CHANNELS 1

#define AUDIO_DATA_SIZE (MADDY_AUDIO_SAMPLE_RATE * AUDIO_RECORD_SECONDS * 2)

#define WAV_HEADER_SIZE 44

#define WAV_TOTAL_SIZE (WAV_HEADER_SIZE + AUDIO_DATA_SIZE)

// =====================================
// BACKEND CONFIGURATION
// =====================================

#define MADDY_BACKEND_HOST "maddy-ai-backend.onrender.com"

#define MADDY_BACKEND_PORT 443

#define MADDY_WEBSOCKET_PATH "/api/devices/robot"

#define MADDY_VOICE_PATH "/api/voice/ask"

// =====================================
// DISPLAY CONFIGURATION
// =====================================

#define DISPLAY_FRAME_INTERVAL 80

#endif
