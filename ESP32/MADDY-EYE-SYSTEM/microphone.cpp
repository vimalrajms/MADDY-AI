#include "microphone.h"

// =====================================
// MICROPHONE GLOBAL VARIABLES
// =====================================

int32_t micBuffer[256];

float micLevel = 0;

bool microphoneReady = false;

unsigned long lastMicUpdate = 0;

// =====================================
// MICROPHONE SETUP
// =====================================

bool setupMicrophone() {

  i2s_config_t config = {};

  config.mode = (i2s_mode_t)(
    I2S_MODE_MASTER |
    I2S_MODE_RX
  );

  config.sample_rate = SAMPLE_RATE;

  config.bits_per_sample =
    I2S_BITS_PER_SAMPLE_32BIT;

  config.channel_format =
    I2S_CHANNEL_FMT_ONLY_LEFT;

  config.communication_format =
    I2S_COMM_FORMAT_STAND_I2S;

  config.intr_alloc_flags =
    ESP_INTR_FLAG_LEVEL1;

  config.dma_buf_count = 8;
  config.dma_buf_len = 256;

  config.use_apll = false;
  config.tx_desc_auto_clear = false;
  config.fixed_mclk = 0;

  esp_err_t result = i2s_driver_install(
    I2S_PORT,
    &config,
    0,
    NULL
  );

  if (result != ESP_OK) {
    Serial.println("I2S INSTALL FAILED");
    return false;
  }

  i2s_pin_config_t pinConfig = {};

  pinConfig.bck_io_num = MIC_SCK;
  pinConfig.ws_io_num = MIC_WS;

  pinConfig.data_out_num =
    I2S_PIN_NO_CHANGE;

  pinConfig.data_in_num = MIC_SD;

  result = i2s_set_pin(
    I2S_PORT,
    &pinConfig
  );

  if (result != ESP_OK) {
    Serial.println("I2S PIN ERROR");

    i2s_driver_uninstall(I2S_PORT);

    return false;
  }

  i2s_zero_dma_buffer(I2S_PORT);

  Serial.println("INMP441 READY");

  return true;
}

// =====================================
// MICROPHONE READING
// =====================================

void readMicrophone() {

  if (!microphoneReady) return;

  size_t bytesRead = 0;

  esp_err_t result = i2s_read(
    I2S_PORT,
    micBuffer,
    sizeof(micBuffer),
    &bytesRead,
    0
  );

  if (result != ESP_OK || bytesRead == 0) {
    return;
  }

  int count = bytesRead / sizeof(int32_t);

  double total = 0;

  for (int i = 0; i < count; i++) {

    int32_t sample = micBuffer[i] >> 14;

    total +=
      (double)sample * (double)sample;
  }

  if (count > 0) {

    float rms = sqrt(total / count);

    micLevel =
      micLevel * 0.75f +
      rms * 0.25f;
  }

  if (millis() - lastMicUpdate >= 500) {

    Serial.print("MIC LEVEL: ");
    Serial.println(micLevel);

    lastMicUpdate = millis();
  }
}
