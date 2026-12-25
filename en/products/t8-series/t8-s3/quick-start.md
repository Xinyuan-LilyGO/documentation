---
title: Quick Start
show_source: false
---

# T8-S3 Quick Start

## PlatformIO

1. Install [VS Code](https://code.visualstudio.com/) and the PlatformIO IDE extension.
2. Clone the [T8-S3 repository](https://github.com/Xinyuan-LilyGO/T8-S3):
   ```bash
   git clone https://github.com/Xinyuan-LilyGO/T8-S3.git
   ```
3. Use `esp32s3_flash_16MB` in `platformio.ini`, with `BOARD_HAS_PSRAM` and external QSPI PSRAM enabled.
4. Uncomment the required `default_envs`, then build and upload over USB Type-C.

## Arduino IDE

1. Install [Arduino IDE](https://www.arduino.cc/en/software) and add Arduino-ESP32 board support.
2. Select **dfrobot_firebeetle2_esp32s3** under **Tools → Board**.
3. Copy the `libraries` directory from the T8-S3 repository into the Arduino libraries directory.
4. Select the port and upload an example.

## MicroPython

Download firmware from the [MicroPython ESP32-S3 downloads](https://micropython.org/download/ESP32_GENERIC_S3/) page. Use address `0x0` when flashing it with esptool.

## TF card example

T8-S3 uses SPI for the TF card with CS=GPIO10, MOSI=GPIO11, SCK=GPIO12, and MISO=GPIO13. Set GPIO21 high first to enable peripheral power.

```cpp
#include <SD.h>
#include <SPI.h>

void setup() {
  Serial.begin(115200);
  pinMode(21, OUTPUT);
  digitalWrite(21, HIGH);
  SPI.begin(12, 13, 11, 10);
  if (!SD.begin(10, SPI)) Serial.println("TF init failed");
}
void loop() {}
```

## PSRAM example

```cpp
void setup() {
  Serial.begin(115200);
  if (psramFound()) {
    Serial.printf("PSRAM: %u bytes free\\n", ESP.getFreePsram());
  }
}
void loop() {}
```

## Notes

- T8-S3 uses 16 MB Flash and 8 MB external PSRAM. Do not use the T8-C3 `ESP32C3 Dev Module` configuration.
- The on-board LED is on GPIO48.
- Check battery polarity before connecting the JST-PH 1.25 mm 2-pin battery connector.
