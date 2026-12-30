---
title: T3-S3
show_source: false
tags: LoRa, ESP32-S3, OLED, IoT
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t3s3-v1-0?_pos=1&_psq=T3&_ss=e&_v=1.0" />
<SkuBadge sku="H594" />
<ImageGallery :columns="3" :images="[
  { src: '/products/t3-series/t3-s3/index/image/t3s3-1.jpg', alt: 'T3-S3 front view' },
  { src: '/products/t3-series/t3-s3/index/image/t3s3-2.jpg', alt: 'T3-S3 physical image' },
  { src: '/products/t3-series/t3-s3/index/image/t3s3-info.jpg', alt: 'T3-S3 component overview' }
]" />

## Overview

T3-S3 (LILYGO T3-S3 V1.2) is a compact development board integrating the **ESP32-S3FH4R2** microcontroller with multi-band LoRa communication. It can be optionally configured with **SX1262/SX1276/SX1278** (433/868/915 MHz) or **SX1280** (2.4 GHz) LoRa modules, supporting long-distance low-power communication. Features an onboard **0.96-inch SSD1306 OLED** (128 × 64) and MicroSD (TF) card slot. Power supply and programming via Type-C USB. Suitable for IoT sensor networks, environmental monitoring, and other low-power applications.

## Quick Start

> See the same-directory [Quick Start Guide](quick-start.md) for detailed steps.

<ProductFirmwareFlasher product-id="t3s3-v1-0" />

### Example Applications

| Example | PlatformIO/Arduino | ESP-IDF | Description |
| :-----: | :----------------: | :-----: | :---------: |
| [LilyGo-LoRa-Series](https://github.com/Xinyuan-LilyGO/LilyGo-LoRa-Series) | ✓ | | LoRa, OLED, SD Card, LoRaWAN examples |

<details>
<summary>Available examples</summary>

```
./examples/
├── ArduinoLoRa          # SX1276/SX1278 only
├── GPS                  # T-Beam GPS examples
├── LoRaWAN              # LMIC_Library_OTTA, RadioLib_OTAA
├── OLED                 # SSD1306/SH1106 display examples
├── RadioLibExamples     # SX1276/78/62/80 Transmit/Receive
├── T3S3Factory          # T3-S3 factory test
└── Factory              # Factory test examples
```

</details>

### PlatformIO

1. Install [Visual Studio Code](https://code.visualstudio.com/) and [Python](https://www.python.org/)
2. Search for and install the **PlatformIO IDE** extension in VS Code
3. Open the `LilyGo-LoRa-Series` project folder
4. Open `platformio.ini`, under `default_envs` uncomment your board name
5. Click **✓** to compile, connect via USB-C, click **→** to upload

### Arduino

1. Install [Arduino IDE](https://www.arduino.cc/en/software)
2. Install [Arduino ESP32](https://docs.espressif.com/projects/arduino-esp32/en/latest/)
3. Copy all folders from the `lib` directory to your Arduino libraries folder:
   - Windows: `C:\Users\{Username}\Documents\Arduino`
   - macOS: `/Users/{Username}/Documents/Arduino`
   - Linux: `/home/{Username}/Arduino`
4. Open the example `.ino` file from the `examples` directory
5. In **Tools** → **Board**, configure:

| Arduino IDE Setting | Value |
| :-----------------: | :---: |
| Board | **LilyGo T3-S3** |
| Port | Your port |
| USB CDC On Boot | Enable |
| CPU Frequency | 240 MHz (WiFi) |
| Core Debug Level | None |
| USB DFU On Boot | Disable |
| Erase All Flash Before Sketch Upload | Disable |
| Events Run On | Core1 |
| Arduino Runs On | Core1 |
| USB Firmware MSC On Boot | Disable |
| Partition Scheme | **Default 4MB with spiffs (1.2MB APP/1.5MB SPIFFS)** |
| PSRAM | **QSPI PSRAM** |
| Board Revision | Select per your actual model |
| Upload Mode | **UART0/Hardware CDC** |
| Upload Speed | 921600 |
| USB Mode | **CDC and JTAG** |
| Programmer | **Esptool** |

6. Click **Upload**

> If upload fails: hold **BOOT**, press **RST**, release RST, then click Upload.

### Development Platforms

1. [Arduino IDE](https://www.arduino.cc/en/software)
2. [PlatformIO](https://platformio.org/)
3. [ESP-IDF](https://www.espressif.com/en/products/sdks/esp-idf)
4. [MicroPython](https://micropython.org/)


## Related Videos

<!-- Pending verification. Add authoritative product information here. -->

## Key Features

- ESP32-S3FH4R2 dual-core LX7 @ 240 MHz, Wi-Fi + Bluetooth 5.0
- SX1262 / SX1276 / SX1278 (433/868/915 MHz) or SX1280 (2.4 GHz) — optional
- 0.96-inch SSD1306 OLED (128 × 64), I2C
- 4 MB Flash + 2 MB QSPI PSRAM + TF card slot
- USB-C power and programming
- 2 × QWIIC interfaces, 2.54mm 2×13 GPIO expansion

## Specifications

| Feature | Specification |
| :------------------------------: | :------------------------------: |
| MCU | ESP32-S3FH4R2 @ Dual-core LX7, 240 MHz |
| Flash | 4 MB (Quad-SPI) |
| PSRAM | 2 MB (Quad-SPI) |
| Wi-Fi | 2.4 GHz 802.11 b/g/n |
| Bluetooth | Bluetooth 5.0 |
| LoRa | SX1262 / SX1276 / SX1278 (433/868/915 MHz) or SX1280 (2.4 GHz) |
| Display | 0.96-inch SSD1306 OLED, 128 × 64, I2C |
| Storage | TF card slot (SPI) |
| USB | 1 × Type-C |
| Expansion | 2 × QWIIC, 2.54mm 2×13 GPIO |
| Buttons | RESET + BOOT |
| Mounting Holes | 2 × M2 |
| Dimensions | 66 × 36 × 14 mm |

## Pinout

<img src="/products/t3-series/t3-s3/index/image/t3s3-pin.jpg" alt="T3-S3 pin diagram" width=100%>

### Pin Mapping

#### OLED Display

| SSD1306  | SDA    | SCL    |
| :------: | :----: | :----: |
| ESP32-S3 | GPIO18 | GPIO17 |

#### TF Card

| TF       | CS     | MOSI   | MISO  | SCK    |
| :------: | :----: | :----: | :---: | :----: |
| ESP32-S3 | GPIO13 | GPIO11 | GPIO2 | GPIO14 |

#### QWIIC (UART)

| QWIIC    | TX     | RX     |
| :------: | :----: | :----: |
| ESP32-S3 | GPIO43 | GPIO44 |

Both QWIIC connectors provide 3V3 and GND. To use **GPIO10 and GPIO21** on the other connector, first remove the two resistors shown above. On SX1276 and SX1278 boards, these pins connect to DIO4 and DIO3 respectively.

#### LoRa (SX1262)

| SX1262   | SCK   | MISO  | MOSI  | RST   | DIO1   | BUSY   | CS    |
| :------: | :---: | :---: | :---: | :---: | :----: | :----: | :---: |
| ESP32-S3 | GPIO5 | GPIO3 | GPIO6 | GPIO8 | GPIO33 | GPIO34 | GPIO7 |

#### LoRa (SX1276 / SX1278)

| SX1276 / SX1278 | SCK   | MISO  | MOSI  | RST   | DIO0  | DIO1   | DIO2   | DIO3   | DIO4   | DIO5   | CS    |
| :-------------: | :---: | :---: | :---: | :---: | :---: | :----: | :----: | :----: | :----: | :----: | :---: |
| ESP32-S3        | GPIO5 | GPIO3 | GPIO6 | GPIO8 | GPIO9 | GPIO33 | GPIO34 | GPIO21 | GPIO10 | GPIO36 | GPIO7 |

#### LoRa (SX1280)

| SX1280   | SCK   | MISO  | MOSI  | RST   | DIO1  | BUSY   | CS    |
| :------: | :---: | :---: | :---: | :---: | :---: | :----: | :---: |
| ESP32-S3 | GPIO5 | GPIO3 | GPIO6 | GPIO8 | GPIO9 | GPIO36 | GPIO7 |

#### Button

| Button   | BOOT  |
| :------: | :---: |
| ESP32-S3 | GPIO0 |

#### Battery Measurement

| Battery  | ADC   |
| :------: | :---: |
| ESP32-S3 | GPIO1 |

#### Onboard LED

| LED      | LED    |
| :------: | :----: |
| ESP32-S3 | GPIO37 |

## Dimensions

<!-- Pending verification. Add authoritative product information here. -->

## Package Contents

- 1 × T3-S3
- 2 × pins
- 1 × antenna


![Packaging contents image 1](/products/t3-series/t3-s3/index/image/package-contents-1.jpg)

## Schematic

* [T3-S3 V1.3 Schematic](/products/t3-series/t3-s3-v1.3/index/hardware/T3_S3_V1.3.pdf)

## Datasheets

* [ESP32-S3 Datasheet](/datasheet/esp32-s3_datasheet_en.pdf)
* [SX1262 Datasheet](/datasheet/DS_SX1261_SX1262.pdf)
* [SSD1306 Datasheet](/datasheet/SSD1306.pdf)

## Software Development

* [LilyGo-LoRa-Series GitHub Repository](https://github.com/Xinyuan-LilyGO/LilyGo-LoRa-Series)

### Dependent Libraries

* [RadioLib](https://github.com/jgromes/RadioLib)
* [U8g2](https://github.com/olikraus/u8g2)
* [Arduino_GFX](https://github.com/moononournation/Arduino_GFX)
* [SD](https://github.com/esp8266/Arduino/tree/master/libraries/SD)

## FAQ

* **Q. How to choose LoRa module version?**
  A. SX1262/SX1276 are suitable for Sub-1GHz bands (433/868/915 MHz) with longer communication distance; SX1280 is suitable for the 2.4 GHz band with higher data rate.

* **Q. OLED screen not displaying?**
  A. Check the I2C address configuration (SSD1306 default is 0x3C). Confirm SDA = GPIO18, SCL = GPIO17.

* **Q. SD card not recognized?**
  A. Ensure the SD card is formatted as FAT32, check that it is properly inserted, and try a different card.

* **Q. Upload fails?**
  A. Hold **BOOT**, press and release **RST**, then click Upload.

## Changelog

| Version | Release Date | Update Description |
| :-----: | :----------: | :----------------: |
| T3S3_V1.2 | — | Initial version: ESP32-S3 with multi-band LoRa |
| T3S3_V1.3 | — | Hardware optimization update |
