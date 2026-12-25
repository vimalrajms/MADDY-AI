#include "voice.h"
#include "microphone.h"

// =====================================
// AUDIO GLOBAL VARIABLES
// =====================================

uint8_t *audioBuffer = nullptr;

bool audioRecording = false;

bool audioReady = false;

// =====================================
// WAV HEADER HELPERS
// =====================================

static void write16(uint8_t* buffer, int offset, uint16_t value) {
  buffer[offset] = value & 0xFF;
  buffer[offset + 1] = (value >> 8) & 0xFF;
}

static void write32(uint8_t* buffer, int offset, uint32_t value) {
  buffer[offset] = value & 0xFF;
  buffer[offset + 1] = (value >> 8) & 0xFF;
  buffer[offset + 2] = (value >> 16) & 0xFF;
  buffer[offset + 3] = (value >> 24) & 0xFF;
}

// =====================================
// WAV HEADER
// =====================================

void writeWavHeader(uint8_t* buffer, uint32_t dataSize) {

  memcpy(buffer, "RIFF", 4);
  write32(buffer, 4, 36 + dataSize);

  memcpy(buffer + 8, "WAVE", 4);

  memcpy(buffer + 12, "fmt ", 4);
  write32(buffer, 16, 16);

  write16(buffer, 20, 1);
  write16(buffer, 22, AUDIO_CHANNELS);

  write32(buffer, 24, MADDY_AUDIO_SAMPLE_RATE);

  uint32_t byteRate =
    MADDY_AUDIO_SAMPLE_RATE *
    AUDIO_CHANNELS *
    AUDIO_BITS_PER_SAMPLE / 8;

  write32(buffer, 28, byteRate);

  write16(
    buffer,
    32,
    AUDIO_CHANNELS * AUDIO_BITS_PER_SAMPLE / 8
  );

  write16(buffer, 34, AUDIO_BITS_PER_SAMPLE);

  memcpy(buffer + 36, "data", 4);
  write32(buffer, 40, dataSize);
}

// =====================================
// RECORD AUDIO
// =====================================

bool recordAudio() {

  if (!microphoneReady) {
    Serial.println("MICROPHONE NOT READY");
    return false;
  }

  if (audioRecording) return false;

  audioRecording = true;
  audioReady = false;

  if (audioBuffer != nullptr) {
    free(audioBuffer);
    audioBuffer = nullptr;
  }

  audioBuffer = (uint8_t*)malloc(WAV_TOTAL_SIZE);

  if (audioBuffer == nullptr) {
    Serial.println("AUDIO MEMORY ERROR");
    audioRecording = false;
    return false;
  }

  Serial.println("RECORDING STARTED");

  uint32_t totalSamples = MADDY_AUDIO_SAMPLE_RATE * AUDIO_RECORD_SECONDS;
  uint32_t recordedSamples = 0;

  int32_t rawSamples[256];

  uint8_t* audioData = audioBuffer + WAV_HEADER_SIZE;

  while (recordedSamples < totalSamples) {

    size_t bytesRead = 0;

    esp_err_t result = i2s_read(
      I2S_PORT,
      rawSamples,
      sizeof(rawSamples),
      &bytesRead,
      pdMS_TO_TICKS(1000)
    );

    if (result != ESP_OK || bytesRead == 0) {
      Serial.println("MIC READ ERROR");
      free(audioBuffer);
      audioBuffer = nullptr;
      audioRecording = false;
      return false;
    }

    uint32_t samplesRead =
      bytesRead / sizeof(int32_t);

    for (uint32_t i = 0; i < samplesRead; i++) {

      if (recordedSamples >= totalSamples) {
        break;
      }

      int16_t sample =
        (int16_t)(rawSamples[i] >> 16);

      audioData[recordedSamples * 2] =
        sample & 0xFF;

      audioData[recordedSamples * 2 + 1] =
        (sample >> 8) & 0xFF;

      recordedSamples++;
    }
  }

  writeWavHeader(audioBuffer, AUDIO_DATA_SIZE);

  audioRecording = false;
  audioReady = true;

  Serial.println("RECORDING COMPLETE");
  Serial.println("WAV FILE READY");

  return true;
}

// =====================================
// SEND ALL DATA
// =====================================

static bool sendAll(
  WiFiClientSecure& client,
  const uint8_t* data,
  size_t length
) {

  size_t sent = 0;

  while (sent < length) {

    size_t chunk = length - sent;

    if (chunk > 1024) {
      chunk = 1024;
    }

    size_t written = client.write(
      data + sent,
      chunk
    );

    if (written == 0) {
      return false;
    }

    sent += written;

    delay(1);
  }

  return true;
}

// =====================================
// UPLOAD AUDIO TO MADDY BACKEND
// =====================================

bool uploadAudio() {

  if (!audioReady || audioBuffer == nullptr) {
    Serial.println("NO AUDIO AVAILABLE");
    return false;
  }

  if (WiFi.status() != WL_CONNECTED) {
    Serial.println("WIFI NOT CONNECTED");
    return false;
  }

  Serial.println("CONNECTING TO MADDY SERVER");

  WiFiClientSecure client;

  // Prototype only: production TLS certificate validation
  // should replace this setting.
  client.setInsecure();

  client.setTimeout(15000);

  if (!client.connect(
    MADDY_BACKEND_HOST,
    MADDY_BACKEND_PORT
  )) {

    Serial.println("SERVER CONNECTION FAILED");
    client.stop();
    return false;
  }

  String boundary = "----MADDYBoundary2026";

  String bodyStart =
    "--" + boundary + "\r\n"
    "Content-Disposition: form-data; name=\"session_id\"\r\n\r\n"
    "local-user\r\n"
    "--" + boundary + "\r\n"
    "Content-Disposition: form-data; name=\"audio\"; filename=\"recording.wav\"\r\n"
    "Content-Type: audio/wav\r\n\r\n";

  String bodyEnd =
    "\r\n--" + boundary + "--\r\n";

  uint32_t contentLength =
    bodyStart.length() +
    WAV_TOTAL_SIZE +
    bodyEnd.length();

  // HTTP request headers
  client.print(
    String("POST ") +
    MADDY_VOICE_PATH +
    " HTTP/1.1\r\n"
  );

  client.print(
    String("Host: ") +
    MADDY_BACKEND_HOST +
    "\r\n"
  );

  client.print(
    String("Content-Type: multipart/form-data; boundary=") +
    boundary +
    "\r\n"
  );

  client.print(
    String("Content-Length: ") +
    String(contentLength) +
    "\r\n"
  );

  client.print("Connection: close\r\n\r\n");

  // Multipart body
  client.print(bodyStart);

  bool sent = sendAll(
    client,
    audioBuffer,
    WAV_TOTAL_SIZE
  );

  if (sent) {
    client.print(bodyEnd);
  }

  if (!sent) {

    Serial.println("AUDIO UPLOAD FAILED");

    client.stop();

    return false;
  }

  Serial.println("AUDIO SENT");
  Serial.println("WAITING FOR AI RESPONSE");

  // Read HTTP response
  String statusLine = "";

  unsigned long startTime = millis();

  while (
    millis() - startTime < 30000 &&
    client.connected()
  ) {

    while (client.available()) {

      char c = client.read();

      if (c == '\n') {
        statusLine.trim();
        break;
      }

      statusLine += c;
    }

    if (statusLine.length() > 0) {
      break;
    }

    delay(10);
  }

  Serial.print("SERVER RESPONSE: ");
  Serial.println(statusLine);

  bool success =
    statusLine.indexOf("200") >= 0;

  // Print remaining response
  unsigned long responseStart = millis();

  while (
    millis() - responseStart < 5000 &&
    (client.connected() || client.available())
  ) {

    while (client.available()) {
      Serial.write(client.read());
    }

    delay(10);
  }

  client.stop();

  if (success) {

    Serial.println("\nMADDY UPLOAD SUCCESS");

    free(audioBuffer);
    audioBuffer = nullptr;

    audioReady = false;

    return true;
  }

  Serial.println("\nMADDY UPLOAD FAILED");

  return false;
}
