#include <Wire.h>
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>
#include <driver/i2s.h>

#define OLED_ADDR 0x3C
#define MIC_SCK 14
#define MIC_WS 15
#define MIC_SD 32

Adafruit_SSD1306 display(128, 64, &Wire, -1);

int32_t inputSamples[256];
int16_t audioSamples[256];

String receivedText = "";

void showText(String text) {
  display.clearDisplay();
  display.setTextColor(SSD1306_WHITE);
  display.setTextSize(1);
  display.setCursor(0, 0);
  display.println("MADDY - YOU SAID:");
  display.println("----------------");

  int lineLength = 0;

  for (int i = 0; i < text.length(); i++) {
    display.write(text[i]);
    lineLength++;

    if (lineLength >= 21) {
      display.println();
      lineLength = 0;
    }
  }

  display.display();
}

void setup() {
  Serial.begin(921600);

  Wire.begin(21, 22);

  if (!display.begin(SSD1306_SWITCHCAPVCC, OLED_ADDR)) {
    while (true) delay(100);
  }

  showText("Starting microphone...");

  i2s_config_t config = {};

  config.mode = (i2s_mode_t)(
    I2S_MODE_MASTER | I2S_MODE_RX
  );

  config.sample_rate = 16000;
  config.bits_per_sample = I2S_BITS_PER_SAMPLE_32BIT;
  config.channel_format = I2S_CHANNEL_FMT_ONLY_LEFT;
  config.communication_format = I2S_COMM_FORMAT_I2S;
  config.intr_alloc_flags = 0;
  config.dma_buf_count = 4;
  config.dma_buf_len = 256;
  config.use_apll = false;
  config.tx_desc_auto_clear = false;
  config.fixed_mclk = 0;

  if (i2s_driver_install(I2S_NUM_0, &config, 0, NULL) != ESP_OK) {
    showText("I2S ERROR");
    while (true) delay(100);
  }

  i2s_pin_config_t pins = {};

  pins.bck_io_num = MIC_SCK;
  pins.ws_io_num = MIC_WS;
  pins.data_out_num = I2S_PIN_NO_CHANGE;
  pins.data_in_num = MIC_SD;

  if (i2s_set_pin(I2S_NUM_0, &pins) != ESP_OK) {
    showText("MIC PIN ERROR");
    while (true) delay(100);
  }

  showText("READY - SPEAK NOW");
}

void loop() {
  // Receive recognized text from PC
  while (Serial.available()) {
    char c = Serial.read();

    if (c == '\n') {
      if (receivedText.length() > 0) {
        showText(receivedText);
        receivedText = "";
      }
    }
    else if (c >= 32 && c <= 126) {
      if (receivedText.length() < 200) {
        receivedText += c;
      }
    }
  }

  // Capture microphone audio
  size_t bytesRead = 0;

  esp_err_t result = i2s_read(
    I2S_NUM_0,
    inputSamples,
    sizeof(inputSamples),
    &bytesRead,
    portMAX_DELAY
  );

  if (result == ESP_OK && bytesRead > 0) {
    int count = bytesRead / sizeof(int32_t);

    for (int i = 0; i < count; i++) {
      int32_t sample = inputSamples[i] >> 16;

      audioSamples[i] = (int16_t)sample;
    }

    // Send raw 16-bit PCM audio to PC
    Serial.write(
      (uint8_t*)audioSamples,
      count * sizeof(int16_t)
    );
  }
}