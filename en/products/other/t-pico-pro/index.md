---
title: LILYGO T-Pico Pro
show_source: false
tags: RP2040, ESP32-C6, LCD, Touchscreen, Wi-Fi 6, Bluetooth
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t-pico?variant=43398803292341" />
<SkuBadge sku="K243" />

<ImageGallery :columns="3" :images="[
  { src: '/products/other/t-pico-pro/index/image/t-pico-pro-1.jpg', alt: 'T-Pico Pro' }
]" />

## Overview

T-Pico Pro is an independent hardware variant in the T-Pico family. It combines an RP2040 with an ESP32-C6 and uses a 2.33-inch ST7796 LCD with capacitive touch. The board has 16 MB Flash for the RP2040 and 4 MB Flash for the ESP32-C6. Its reversible USB-C design exposes separate USB ports for the two MCUs. T-Pico Pro has a different MCU and display combination from T-Pico 2350 and T-Pico C3, so use the documentation and examples for this SKU.

## Quick Start

<ProductFirmwareFlasher />

### Example Applications

- [LilyGo-T-PicoPro examples](https://github.com/Xinyuan-LilyGO/LilyGo-T-PicoPro)

### PlatformIO

Clone [LilyGo-T-PicoPro](https://github.com/Xinyuan-LilyGO/LilyGo-T-PicoPro), select an example from its `platformio.ini`, and upload it to the selected port.

### Arduino

Install [Arduino IDE](https://www.arduino.cc/en/software), add the RP2040 and ESP32-C6 board packages, and select the target port as described in the repository.

### Development Platforms

1. [PlatformIO](https://platformio.org/)
2. [Arduino IDE](https://www.arduino.cc/en/software)
3. [ESP-IDF](https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/)

### New User Guide

1. Connect USB-C on the RP2040 side or ESP32-C6 side to program the corresponding MCU.
2. Hold BOOT while connecting USB-C to enter the RP2040 download mode.
3. Use the matching ESP32-C6 Arduino or ESP-IDF board configuration for the ESP32-C6 side.


## Related Videos

<!-- Pending verification. Add authoritative product videos here. -->

## Key Features

- RP2040 + ESP32-C6 dual-MCU design
- 2.33-inch ST7796 LCD, 222 × 480 resolution, capacitive touch
- 16 MB RP2040 Flash and 4 MB ESP32-C6 Flash
- 2.4 GHz Wi-Fi 6, Bluetooth 5 LE, and IEEE 802.15.4
- Reversible USB-C for independent programming of both MCUs

## Specifications

| Component | Specification |
| :-- | :-- |
| MCUs | RP2040 + ESP32-C6 |
| Display | 2.33-inch ST7796 |
| Resolution | 222 × 480 |
| Touch | Supported |
| Flash | 16 MB RP2040 + 4 MB ESP32-C6 |
| Wireless | Wi-Fi 6, Bluetooth 5 LE, IEEE 802.15.4 |
| Dimensions | Approx. 36 × 72 × 12 mm |
| Charging input | 5 V / 500 mA |

## Pinout

<img src="/products/other/t-pico-pro/index/image/t-pico-pro-1.jpg" alt="T-Pico Pro interface and pin labels" width=100%>

### Pin Mapping

#### Interprocessor UART

| UART     | TX     | RX     | CTS    | RTS    | EN     | Reserved |
| :------: | :----: | :----: | :----: | :----: | :----: | :------: |
| RP2040   | GPIO12 | GPIO13 | GPIO14 | GPIO15 | GPIO25 | GPIO22   |
| ESP32-C6 | GPIO15 | GPIO18 | GPIO14 | GPIO6  | EN     | GPIO7    |

Each column shows one connection, labeled from the RP2040 side. TX connects to ESP32-C6 RX and vice versa. RP2040 GPIO25 drives ESP32-C6 EN.

#### Display

| ST7796 | MISO  | SCK   | MOSI  | CS    | DC    | BL     | RST    |
| :----: | :---: | :---: | :---: | :---: | :---: | :----: | :----: |
| RP2040 | GPIO4 | GPIO6 | GPIO7 | GPIO8 | GPIO9 | GPIO10 | GPIO16 |

#### Touch

| Touch  | SDA   | SCL   | RST    | INT    |
| :----: | :---: | :---: | :----: | :----: |
| RP2040 | GPIO0 | GPIO1 | GPIO17 | GPIO18 |

#### TF Card

| microSD | MISO  | SCK   | MOSI  | CS    |
| :-----: | :---: | :---: | :---: | :---: |
| RP2040  | GPIO4 | GPIO6 | GPIO7 | GPIO5 |

The display and TF card share the SPI bus. Their chip selects are GPIO8 and GPIO5, respectively.

#### QWIIC (I2C)

| QWIIC  | SDA   | SCL   |
| :----: | :---: | :---: |
| RP2040 | GPIO2 | GPIO3 |

#### QWIIC (UART)

| QWIIC  | TX     | RX     |
| :----: | :----: | :----: |
| RP2040 | GPIO20 | GPIO21 |

#### Buttons

| Button   | BTN1   | BTN2   | BOOT  |
| :------: | :----: | :----: | :---: |
| RP2040   | GPIO23 | GPIO24 |       |
| ESP32-C6 |        |        | GPIO9 |

BTN1 and BTN2 are the two user buttons on the side of the case. The Boot and Run controls in the image are for booting and resetting the RP2040.

## Dimensions

<!-- Pending verification. Add the authoritative T-Pico Pro dimensions. -->

## Package Contents

- 1 × T-Pico Pro
- 2 × 2.54 mm 13-pin headers
- 2 × 2.54 mm 13-pin female headers

## Schematic

- [T-Pico Pro Schematic](/products/other/t-pico-pro/index/hardware/T-Pico-Pro.pdf)

## Datasheets

- [RP2040 Datasheet](/datasheet/rp2040-datasheet.pdf)
- [ESP32-C6 Datasheet](/datasheet/esp32-c6-mini-1_mini-1u_datasheet_en.pdf)
- [ST7796 Datasheet](/datasheet/ST7796S-Sitronix.pdf)

## Software Development

- [LilyGo-T-PicoPro GitHub repository](https://github.com/Xinyuan-LilyGO/LilyGo-T-PicoPro)

### Dependencies

Use the `lib` directory and `platformio.ini` in the repository as the dependency reference.

## FAQ

* **Q. Can T-Pico 2350 firmware be used on T-Pico Pro?**<br>
  A. No. The MCUs and display are different. Use the T-Pico Pro repository and board configuration.

* **Q. How can I tell which MCU is connected?**<br>
  A. The USB-C orientation selects the MCU. The RP2040 download mode normally appears as a USB mass-storage drive.

## Changelog

| Version | Release Date | Update Description |
| :-- | :-- | :-- |
| T-Pico Pro | — | Independent RP2040 + ESP32-C6 version with a 2.33-inch touch display |
