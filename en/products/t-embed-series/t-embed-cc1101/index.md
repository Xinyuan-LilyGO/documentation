---
title: T-Embed CC1101
show_source: false
tags: ESP32-S3, CC1101, Sub-GHz, NFC, PN532, IoT
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t-embed" />
<SkuBadge sku="K230" />

<ImageGallery :columns="3" :images="[
  { src: '/products/t-embed-series/t-embed-cc1101/index/image/t-embed-cc1101-1.jpg', alt: 'T-Embed CC1101 front view' },
  { src: '/products/t-embed-series/t-embed-cc1101/index/image/t-embed-cc1101-2.jpg', alt: 'T-Embed CC1101 appearance' },
  { src: '/products/t-embed-series/t-embed-cc1101/index/image/t-embed-cc1101-en.jpg', alt: 'T-Embed CC1101 pin diagram' }
]" />

## Overview

LILYGO T-Embed CC1101 is a highly integrated IoT development board based on **ESP32-S3** (dual-core LX7). Integrates **Sub-GHz CC1101** wireless, **NFC PN532**, infrared remote control, Wi-Fi/Bluetooth 5.0, a **1.9-inch ST7789V IPS TFT** (320 × 170), rotary encoder, **8 programmable WS2812 RGB LEDs**, microphone, speaker, TF card, and BQ25896/BQ27220 battery management. Ideal for smart home control centers, environmental monitoring, and educational IoT prototyping with a compact, multi-protocol design.

## Quick Start

> See the same-directory [Quick Start Guide](quick-start.md) for detailed steps.

<ProductFirmwareFlasher product-id="t-embed-cc1101" />

### Example Applications

| Example | PlatformIO/Arduino | ESP-IDF | Description |
| :-----: | :----------------: | :-----: | :---------: |
| [T-Embed-CC1101](https://github.com/Xinyuan-LilyGO/T-Embed-CC1101) | ✓ | | CC1101, NFC, IR, display, audio examples |

### PlatformIO

1. Install [Visual Studio Code](https://code.visualstudio.com/) and [Python](https://www.python.org/)
2. Search for and install the **PlatformIO IDE** extension in VS Code
3. Open the `T-Embed-CC1101` project folder
4. Open `platformio.ini` and select your example
5. Click **✓** to compile, connect via USB-C, click **→** to upload

### Arduino

1. Install [Arduino IDE](https://www.arduino.cc/en/software)
2. Install [Arduino ESP32](https://docs.espressif.com/projects/arduino-esp32/en/latest/)
3. In **Tools** → **Board**, configure:

| Arduino IDE Setting | Value |
| :-----------------: | :---: |
| Board | **ESP32S3 Dev Module** |
| Port | Your port |
| USB CDC On Boot | Enable |
| CPU Frequency | 240 MHz (WiFi) |
| Core Debug Level | None |
| USB DFU On Boot | Disable |
| Erase All Flash Before Sketch Upload | Disable |
| Events Run On | Core1 |
| Flash Mode | **QIO 80 MHz** |
| Flash Size | **16MB (128Mb)** |
| Arduino Runs On | Core1 |
| USB Firmware MSC On Boot | Disable |
| Partition Scheme | **16M Flash (3MB APP/9.9MB FATFS)** |
| PSRAM | **OPI PSRAM** |
| Upload Mode | **UART0/Hardware CDC** |
| Upload Speed | 921600 |
| USB Mode | **CDC and JTAG** |

4. Click **Upload**

### Development Platforms

1. [ESP-IDF](https://www.espressif.com/en/products/sdks/esp-idf)
2. [Arduino IDE](https://www.arduino.cc/en/software)


## Related Videos

- [Getting started with T-Embed CC1101](https://www.youtube.com/watch?v=U06XI1wtp4U)
- [How to flash Bruce firmware on T-Embed CC1101](https://www.youtube.com/watch?v=xu8ZPNcjuuM)
- [T-Embed CC1101 power consumption test after shutdown](https://www.youtube.com/watch?v=8J03Y1oc6NE)
- [T-Embed CC1101 screen replacement](https://www.youtube.com/watch?v=CTUad0YVT5Y)
- [External antenna modification for T-Embed CC1101 Plus](https://www.youtube.com/watch?v=Gcck92icI88)

## Key Features

- ESP32-S3 dual-core LX7 @ 240 MHz, Wi-Fi + Bluetooth 5.0
- CC1101 Sub-GHz wireless module
- PN532 NFC module
- Infrared remote control
- 1.9-inch ST7789V IPS TFT (320 × 170), LVGL UI
- Rotary encoder, 8 × WS2812 RGB LEDs
- Microphone + speaker, TF card slot
- BQ25896 + BQ27220 battery management, 1300 mAh Li-Po
- 2 × QWIIC interfaces

## Specifications

| Feature | Specification |
| :------------------------------: | :------------------------------: |
| MCU | ESP32-S3 @ Dual-core LX7, 240 MHz |
| Flash | 16 MB |
| PSRAM | 8 MB |
| Wi-Fi | 2.4 GHz 802.11 b/g/n |
| Bluetooth | Bluetooth 5.0 LE |
| Sub-GHz | CC1101 |
| NFC | PN532 |
| Display | 1.9-inch ST7789V IPS TFT, 320 × 170 |
| RGB LED | WS2812 × 8 |
| Battery IC | BQ25896 + BQ27220 |
| Battery | 3.7 V 1300 mAh |
| Storage | TF card slot |
| USB | 1 × Type-C |
| Expansion | 2 × QWIIC |
| Dimensions | 97.5 × 39 × 31 mm |

## Pinout

<img src="/products/t-embed-series/t-embed-cc1101/index/image/t-embed-cc1101-en.jpg" alt="T-Embed CC1101 pin diagram" width=100%>

### Pin Mapping

#### Radio Transceiver

| CC1101   | CS     | SCK    | MOSI  | MISO   | LORA_GPIO2 | LORA_GPIO0 | SW1    | SW0    |
| :------: | :----: | :----: | :---: | :----: | :--------: | :--------: | :----: | :----: |
| ESP32-S3 | GPIO12 | GPIO11 | GPIO9 | GPIO10 | GPIO38     | GPIO3      | GPIO47 | GPIO48 |

#### Display

| ST7789V  | BL     | DC     | CS     | CLK    | MOSI  | RES    |
| :------: | :----: | :----: | :----: | :----: | :---: | :----: |
| ESP32-S3 | GPIO21 | GPIO16 | GPIO41 | GPIO11 | GPIO9 | GPIO40 |

#### TF Card

| TF       | CS     | SCK    | MOSI  | MISO   |
| :------: | :----: | :----: | :---: | :----: |
| ESP32-S3 | GPIO13 | GPIO11 | GPIO9 | GPIO10 |

The CC1101, display and TF card share the SPI clock and MOSI. Their CS pins are GPIO12, GPIO41 and GPIO13 respectively. The LORA prefix in the diagram labels CC1101 signals.

#### RGB LED

| WS2812   | DATA   |
| :------: | :----: |
| ESP32-S3 | GPIO14 |

#### Infrared

| IR       | EN    | RX    |
| :------: | :---: | :---: |
| ESP32-S3 | GPIO2 | GPIO1 |

#### Microphone

| Microphone | DATA   | CLK    |
| :--------: | :----: | :----: |
| ESP32-S3   | GPIO42 | GPIO39 |

#### Speaker

| I2S      | BCLK   | WCLK   | DOUT  |
| :------: | :----: | :----: | :---: |
| ESP32-S3 | GPIO46 | GPIO40 | GPIO7 |

The diagram labels GPIO40 as both display RES and speaker WCLK. Check the wiring on your revision before using both.

#### Rotary Encoder

| Encoder  | A     | B     | Button / BOOT |
| :------: | :---: | :---: | :-----------: |
| ESP32-S3 | GPIO4 | GPIO5 | GPIO0         |

#### Button

| Button   | Key   |
| :------: | :---: |
| ESP32-S3 | GPIO6 |

#### NFC

| PN532    | SDA   | SCL    | RF_RES | IRQ    |
| :------: | :---: | :----: | :----: | :----: |
| ESP32-S3 | GPIO8 | GPIO18 | GPIO45 | GPIO17 |

#### QWIIC (I2C)

| QWIIC    | SDA   | SCL    |
| :------: | :---: | :----: |
| ESP32-S3 | GPIO8 | GPIO18 |

This connector shares the I2C bus with the PN532.

#### QWIIC (UART)

| QWIIC    | TX     | RX     |
| :------: | :----: | :----: |
| ESP32-S3 | GPIO43 | GPIO44 |

## Dimensions

<!-- Pending verification. Add authoritative product information here. -->

## Package Contents


> **Pending verification:** No package list is recorded in this repository snapshot.

## Schematic

* [T-Embed-CC1101 V1.0 Schematic](/products/t-embed-series/t-embed-cc1101/index/hardware/T-Embed-CC1101-V1.0-24-07-29.pdf)

## Datasheets

* [PN532](/datasheet/PN532_C1.pdf)
* [BQ25896](/datasheet/bq25896.pdf)
* [BQ27220](/datasheet/bq27220_datasheet.pdf)
* [CC1101](/datasheet/cc1101.pdf)

## Software Development

* [T-Embed-CC1101 GitHub Repository](https://github.com/Xinyuan-LilyGO/T-Embed-CC1101)

### Dependent Libraries

* [RadioLib](https://github.com/jgromes/RadioLib)
* [PN532](https://github.com/Seeed-Studio/PN532)
* [XPowersLib](https://github.com/lewisxhe/XPowersLib)
* [RotaryEncoder](http://www.mathertel.de/Arduino/RotaryEncoderLibrary.aspx)
* [FastLED](https://github.com/FastLED/FastLED)
* [IRremoteESP8266](https://github.com/crankyoldgit/IRremoteESP8266)
* [ESP32-audioI2S](https://github.com/schreibfaul1/ESP32-audioI2S)
* [LVGL](https://github.com/lvgl/lvgl/tree/v8.4.0)

## FAQ

## Changelog

| Version | Release Date | Update Description |
| :-----: | :----------: | :----------------: |
| T-Embed CC1101 V1.0 | 2024-07-29 | Initial version |
