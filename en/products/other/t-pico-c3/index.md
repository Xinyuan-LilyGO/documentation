---
title: LILYGO T-Pico C3
show_source: false
tags: RP2040, ESP32-C3, LCD, Wi-Fi, Bluetooth
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t-pico?variant=42295946641589" />
<SkuBadge sku="H553" />

<ImageGallery :columns="3" :images="[
  { src: '/products/other/t-pico-c3/index/image/t-pico-c3-1.jpg', alt: 'T-Pico C3' }
]" />

## Overview

T-Pico C3 is an independent hardware variant in the T-Pico family. It combines an RP2040 with an ESP32-C3 and uses a 1.14-inch ST7789V LCD. Its MCU, display, and memory configuration differ from T-Pico 2350 and T-Pico Pro. Use the firmware and pin definitions for SKU `H553` when working with this board.

## Quick Start

<ProductFirmwareFlasher />

### Example Applications

- [T-PicoC3 examples](https://github.com/Xinyuan-LilyGO/T-PicoC3)

### PlatformIO

Clone [T-PicoC3](https://github.com/Xinyuan-LilyGO/T-PicoC3), then build and upload with the project configuration.

### Arduino

Install [Arduino IDE](https://www.arduino.cc/en/software), add the RP2040 and ESP32-C3 board packages, and select the target port as described in the repository.

### Development Platforms

1. [PlatformIO](https://platformio.org/)
2. [Arduino IDE](https://www.arduino.cc/en/software)
3. [ESP-IDF](https://docs.espressif.com/projects/esp-idf/en/latest/esp32c3/)

### New User Guide

1. Connect USB-C on the RP2040 side or ESP32-C3 side to program the corresponding MCU.
2. Hold BOOT while connecting USB-C to enter the RP2040 download mode.
3. Use the matching ESP32-C3 Arduino or ESP-IDF board configuration for the ESP32-C3 side.


## Related Videos

<!-- Pending verification. Add authoritative product videos here. -->

## Key Features

- RP2040 + ESP32-C3 dual-MCU design
- 1.14-inch ST7789V LCD, 135 × 240 resolution
- 4 MB Flash
- 2.4 GHz Wi-Fi and Bluetooth 5 LE
- Reversible USB-C for independent programming of both MCUs

## Specifications

| Component | Specification |
| :-- | :-- |
| MCUs | RP2040 + ESP32-C3 |
| Display | 1.14-inch ST7789V |
| Resolution | 135 × 240 |
| Touch | Not supported |
| Flash | 4 MB |
| Wireless | 2.4 GHz Wi-Fi, Bluetooth 5 LE |
| Dimensions | Approx. 36 × 72 × 12 mm |
| Charging input | 5 V / 500 mA |

## Pinout

<img src="/products/other/t-pico-c3/index/image/t-pico-c3-1.jpg" alt="T-Pico C3 board silkscreen labels" width=100%>

### Pin Mapping

The board edge labels GPIO9, GPIO8, GPIO2 and RST for the ESP32-C3. The RP2040 also exposes GPIO29, GPIO28, GPIO27, GPIO24, GPIO23, GPIO21, GPIO12, GPIO13, GPIO14, GPIO15, GPIO16, GPIO17, GPIO18, GPIO19 and GPIO20. The debug header carries SWCLK and SWDIO. Power pins are labeled 3V3, 5V and GND.

#### Interprocessor UART

| UART     | TX    | RX    | CTS    | RTS    |
| :------: | :---: | :---: | :----: | :----: |
| RP2040   | GPIO8 | GPIO9 | GPIO10 | GPIO11 |
| ESP32-C3 | MTCK  | MTDO  | MTMS   | MTDI   |

The signal names refer to the RP2040 side. The ESP32-C3 row uses the pad names on the schematic.

#### Display

| ST7789V | MOSI  | SCLK  | CS    | DC    | RST   | BL    |
| :-----: | :---: | :---: | :---: | :---: | :---: | :---: |
| RP2040  | GPIO3 | GPIO2 | GPIO5 | GPIO1 | GPIO0 | GPIO4 |

#### Buttons

| Button | BTN1  | BTN2  |
| :----: | :---: | :---: |
| RP2040 | GPIO6 | GPIO7 |

#### Red LED

| LED    | RED    |
| :----: | :----: |
| RP2040 | GPIO25 |

#### Power and Battery Measurement

| Power  | PWR_ON | BAT_ADC |
| :----: | :----: | :-----: |
| RP2040 | GPIO22 | GPIO26  |

## Dimensions

<!-- Pending verification. Add the authoritative T-Pico C3 dimensions. -->

## Package Contents

- 1 × T-Pico C3
- See the current store option for the included accessories.

## Schematic

- [T-PicoC3 Schematic](/products/other/t-pico-c3/index/hardware/T-PicoC3.pdf)

## Datasheets

- [RP2040 Datasheet](/datasheet/rp2040-datasheet.pdf)
- [ESP32-C3 Datasheet](/datasheet/esp32-c3_datasheet_en.pdf)
- [ST7789V Datasheet](/datasheet/ST7789V.pdf)

## Software Development

- [T-PicoC3 GitHub repository](https://github.com/Xinyuan-LilyGO/T-PicoC3)

### Dependencies

Use the `lib` directory and project configuration in the repository as the dependency reference.

## FAQ

* **Q. Can T-Pico 2350 or T-Pico Pro firmware be used on T-Pico C3?**<br>
  A. No. The MCUs, display, and memory configuration differ. Use the T-Pico C3 repository and board configuration.

* **Q. How can I tell which MCU is connected?**<br>
  A. The USB-C orientation selects the MCU. The RP2040 download mode normally appears as a USB mass-storage drive.

## Changelog

| Version | Release Date | Update Description |
| :-- | :-- | :-- |
| T-Pico C3 | — | Independent RP2040 + ESP32-C3 version with a 1.14-inch display |
