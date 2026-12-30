---
title: T-TWR-Plus
show_source: false
tags: ESP32-S3, SA868, VHF, UHF, Walkie-Talkie, GPS, OLED, Radio, APRS
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/en-us/products/t-twr-plus" />
<SkuBadge sku="H632" />
<SkuBadge sku="H633" />
<SkuBadge sku="H645" />
<SkuBadge sku="H646" />

<ImageGallery :columns="3" :images="[
  { src: '/products/t-twr-series/t-twr-plus/index/image/t-twr-plus-1.jpg', alt: 'T-TWR-Plus front view' },
  { src: '/products/t-twr-series/t-twr-plus/index/image/t-twr-plus-2.jpg', alt: 'T-TWR-Plus back view' },
  { src: '/products/t-twr-series/t-twr-plus/index/image/t-twr-plus-3.jpg', alt: 'T-TWR-Plus dimensions' },
  { src: '/products/t-twr-series/t-twr-plus/index/image/t-twr-plus-info.jpg', alt: 'T-TWR-Plus specifications' },
]" />

## Overview

LILYGO T-TWR-Plus is a programmable walkie-talkie development board based on **ESP32-S3-WROOM-1** (dual-core LX7, 16 MB Flash, 8 MB PSRAM) with an integrated **SA868 UHF radio module** (400–480 MHz). It features a **1.3-inch SH1106 OLED**, **L76K GNSS** receiver, PTT button, speaker, microphone, TF card slot, and a 21700 battery holder. Compatible with OpenRTX and APRS, it supports fully custom radio applications over Wi-Fi and Bluetooth 5.0.

## Quick Start

> See the same-directory [Quick Start Guide](quick-start.md) for detailed steps.

<ProductFirmwareFlasher product-id="t-twr-plus" />

### Example Applications

| Example | PlatformIO/Arduino | ESP-IDF | Description |
| :-----: | :----------------: | :-----: | :---------: |
| [T-TWR](https://github.com/Xinyuan-LilyGO/T-TWR) | ✓ | | SA868 radio, GPS, OLED, audio examples |

### PlatformIO

1. Install [Visual Studio Code](https://code.visualstudio.com/) and [Python](https://www.python.org/)
2. Install **PlatformIO IDE** extension
3. Open the `T-TWR` project folder
4. Open `platformio.ini`, select the T-TWR-Plus environment
5. Click **✓** to compile, connect via USB-C, click **→** to upload

### Arduino

1. Install [Arduino IDE](https://www.arduino.cc/en/software) and [Arduino ESP32](https://docs.espressif.com/projects/arduino-esp32/en/latest/)
2. In **Tools → Board**, configure:

| Arduino IDE Setting | Value |
| :-----------------: | :---: |
| Board | **ESP32S3 Dev Module** |
| USB CDC On Boot | Enable |
| Flash Size | **16MB (128Mb)** |
| Partition Scheme | **16M Flash (3MB APP/9.9MB FATFS)** |
| PSRAM | **OPI PSRAM** |
| Upload Speed | 921600 |
| USB Mode | **CDC and JTAG** |

### Development Platforms

<!-- Pending verification: list supported development platforms or mark them not applicable. -->


## Related Videos

- [T-TWR Plus on the production line](https://www.youtube.com/watch?v=NAwmVrDkx2Q)

## Key Features

- ESP32-S3-WROOM-1, dual-core LX7 @ 240 MHz, Wi-Fi + Bluetooth 5.0
- SA868 UHF radio module, 400–480 MHz (VHF 136–174 MHz optional)
- 16 MB Flash, 8 MB PSRAM
- 1.3-inch SH1106 OLED (128 × 64, I2C)
- L76K GNSS (GPS/BeiDou/GLONASS)
- PTT button, speaker, microphone
- TF card slot
- 21700 battery holder with charging
- Compatible with OpenRTX, APRS

## Specifications

| Parameter | Value |
| --- | --- |
| SOC | ESP32-S3-WROOM-1, Dual-core LX7 @ 240 MHz |
| Flash | 16 MB |
| PSRAM | 8 MB |
| Wireless | Wi-Fi 2.4 GHz 802.11 b/g/n, Bluetooth 5.0 |
| Radio | SA868 UHF 400–480 MHz (or VHF 136–174 MHz) |
| Display | 1.3-inch SH1106 OLED, 128 × 64 |
| GNSS | L76K |
| Storage | TF card slot |
| Battery | 21700 Li-Ion holder |
| USB | 1 × USB-C |

![T-TWR-Plus Specifications](/products/t-twr-series/t-twr-plus/index/image/t-twr-plus-info.jpg)

## Pinout

<img src="/products/t-twr-series/t-twr-plus/index/image/t-twr-plus-pinout.jpg" alt="T-TWR-Plus pin diagram" width=100%>

### Pin Mapping

#### PTT Button

| Button   | PTT   |
| :------: | :---: |
| ESP32-S3 | GPIO3 |

#### Radio Module

| SA868    | TX     | RX     | PTT    | PD     | RF     | AU    |
| :------: | :----: | :----: | :----: | :----: | :----: | :---: |
| ESP32-S3 | GPIO39 | GPIO48 | GPIO41 | GPIO40 | GPIO38 | GPIO1 |

The board view labels RF as **GPIO38**. The module view at the top right labels RF as **GPIO39**, which it also labels TX. Check the schematic for your revision before use.

#### Microphone

| Microphone | MIC    |
| :--------: | :----: |
| ESP32-S3   | GPIO18 |

#### SPI

| SPI      | MOSI   | MISO   | SCK    | CS     |
| :------: | :----: | :----: | :----: | :----: |
| ESP32-S3 | GPIO11 | GPIO13 | GPIO12 | GPIO10 |

#### OLED Display

| SH1106   | SDA   | SCL   |
| :------: | :---: | :---: |
| ESP32-S3 | GPIO8 | GPIO9 |

#### Power Management

| AXP2102  | SDA   | SCL   | IRQ   |
| :------: | :---: | :---: | :---: |
| ESP32-S3 | GPIO8 | GPIO9 | GPIO4 |

#### QWIIC (I2C)

| QWIIC    | SDA   | SCL   |
| :------: | :---: | :---: |
| ESP32-S3 | GPIO8 | GPIO9 |

The OLED, power management IC and QWIIC connector share the I2C bus. LDO1, LDO2, LDO3, DC1 and DC5 are power outputs.

#### GNSS

| L76K     | TX    | RX    | PPS   |
| :------: | :---: | :---: | :---: |
| ESP32-S3 | GPIO6 | GPIO5 | GPIO7 |

#### Battery Measurement

| Battery  | ADC    |
| :------: | :----: |
| ESP32-S3 | GPIO15 |

#### Rotary Encoder

| Encoder  | A      | B      | OK     |
| :------: | :----: | :----: | :----: |
| ESP32-S3 | GPIO47 | GPIO46 | GPIO21 |

#### RGB LED

| WS2812   | DATA   |
| :------: | :----: |
| ESP32-S3 | GPIO42 |

#### Clock Outputs

| Clock    | CLK_OUT1 | CLK_OUT2 |
| :------: | :------: | :------: |
| ESP32-S3 | GPIO43   | GPIO44   |

#### UART

| UART     | U0CTS  | U0RTS  |
| :------: | :----: | :----: |
| ESP32-S3 | GPIO16 | GPIO15 |

GPIO15 is labeled both BAT ADC and U0RTS. Account for this when using UART hardware flow control.

The expansion header also exposes GPIO2, GPIO11, GPIO12, GPIO13, GPIO14 and GPIO45.

## Dimensions

<!-- PCB and enclosure dimension diagrams. -->

## Package Contents


> **Pending verification:** No package list is recorded in this repository snapshot.

## Schematic

* [T-TWR-Plus Rev2.0 Schematic](/products/t-twr-series/t-twr-plus/index/hardware/T-TWR-Plus_Rev2.0.pdf)
* [T-TWR-Plus Rev2.1 Schematic](/products/t-twr-series/t-twr-plus/index/hardware/T-TWR-Plus_Rev2.1.pdf)

## Datasheets

* [ESP32-S3 Datasheet](/datasheet/esp32-s3_datasheet_en.pdf)


## Software Development

* [T-TWR GitHub Repository](https://github.com/Xinyuan-LilyGO/T-TWR)

### Compatible Firmware

* [OpenRTX](https://github.com/OpenRTX/OpenRTX) — open-source radio firmware
* [ESP32APRS T-TWR](https://github.com/nakhonthai/ESP32APRS_T-TWR) — APRS support

## FAQ

* **Q. What frequencies does it support?**
  A. The standard T-TWR-Plus uses the SA868 UHF module (400–480 MHz). A VHF version (136–174 MHz) is also available.

* **Q. Can it transmit on amateur radio frequencies?**
  A. The SA868 module is capable of FM voice transmission. Ensure you have the appropriate amateur radio license for your region.

## Changelog

| Version | Date | Notes |
| --- | --- | --- |
| V1.0 | | Initial release |


## Power Consumption Reference

| Hardware | Mode / Test Firmware | Current |
| :-- | :-- | :-- |
| T-TWR Rev2.1 | Deep sleep / `Factory` example | About 680 µA |

> Reference measurement published in the [official T-TWR repository](https://github.com/Xinyuan-LilyGO/T-TWR#faq). Radio transmit current is substantially higher and depends on the selected power level; use a battery capable of supplying the required peak current.
