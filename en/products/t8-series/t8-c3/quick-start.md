---
title: Quick Start
show_source: false
---

# T8-C3 Quick Start

## PlatformIO

1. Install [VS Code](https://code.visualstudio.com/) and the PlatformIO IDE extension.
2. Clone the [T8-C3 repository](https://github.com/Xinyuan-LilyGO/T8-C3):
   ```bash
   git clone https://github.com/Xinyuan-LilyGO/T8-C3.git
   ```
3. Open the repository and use the `esp32-c3-devkitm-1` environment.
4. Connect the board over USB Type-C, then build and upload an example.

## Arduino IDE

1. Install [Arduino IDE](https://www.arduino.cc/en/software) and add Arduino-ESP32 board support.
2. Select **ESP32C3 Dev Module** under **Tools → Board**.
3. Select the USB port and upload a sketch.

## MicroPython

1. Download firmware from the [MicroPython ESP32-C3 downloads](https://micropython.org/download/esp32c3/) page.
2. Erase the device and flash the firmware at address `0x0`:
   ```bash
   esptool --chip esp32c3 erase_flash
   esptool --chip esp32c3 write_flash 0x0 firmware.bin
   ```

## TF card example

T8-C3 uses SPI for the TF card with CS=GPIO6, SCK=GPIO4, MISO=GPIO5, and MOSI=GPIO7. The official image labels MISO as GPIO2, but the schematic and repository example use GPIO5. Do not use the T8-S3 GPIO10–13 configuration.

```cpp
#include <SD.h>
#include <SPI.h>

SPIClass spi(FSPI);
void setup() {
  Serial.begin(115200);
  spi.begin(4, 5, 7, 6);
  if (!SD.begin(6, spi)) Serial.println("TF init failed");
}
void loop() {}
```

## Notes

- T8-C3 has no PSRAM. Do not select an ESP32 Wrover or ESP32-S3 board configuration.
- GPIO18/19 are native USB D−/D+, while GPIO20/21 are UART0.
- Check battery polarity and the JST-PH 1.25 mm connector before connecting a battery.
