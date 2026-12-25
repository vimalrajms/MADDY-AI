#ifndef MADDY_NETWORK_H
#define MADDY_NETWORK_H

#include "config.h"

// =====================================
// NETWORK GLOBAL VARIABLES
// =====================================

extern WebSocketsClient webSocket;

extern bool wifiReady;
extern bool backendConnected;

// =====================================
// WIFI FUNCTIONS
// =====================================

void connectWiFi();

// =====================================
// BACKEND FUNCTIONS
// =====================================

void connectBackend();

// =====================================
// WEBSOCKET FUNCTIONS
// =====================================

void webSocketEvent(
  WStype_t type,
  uint8_t* payload,
  size_t length
);

void handleWebSocket();

// =====================================
// NETWORK STATUS
// =====================================

bool isWiFiConnected();

bool isBackendConnected();

#endif
