---
title: T7
show_source: false
tags: ESP32, WROVER, Wi-Fi, Bluetooth, MicroPython, IoT, General Purpose
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/en-us/products/t7-v1-3-mini-32-esp32" />
<SkuBadge sku="H201" />

<ImageGallery :columns="3" :images="[
  { src: '/products/t7-series/t7/index/image/t7-1.jpg', alt: 'T7 front view' },
  { src: '/products/t7-series/t7/index/image/t7-2.jpg', alt: 'T7 back view' },
  { src: '/products/t7-series/t7/index/image/t7-3.jpg', alt: 'T7 dimensions' },
]" />

## Overview

LILYGO T7 (Mini32) is a compact general-purpose ESP32-WROVER development board. Based on the **ESP32-WROVER-E** module with 4–16 MB Flash, 8 MB PSRAM, Wi-Fi, and Bluetooth 4.2 + BLE, it is WROVER-compatible and supports MicroPython, Arduino, and ESP-IDF. Features CH9102 USB-to-UART, STEMMA QT/Qwiic JST connectors, and a compact form factor suitable for prototyping and production.

## Quick Start

> See the same-directory [Quick Start Guide](quick-start.md) for detailed steps.

<ProductFirmwareFlasher />

### Example Applications

| Example | PlatformIO/Arduino | ESP-IDF | Description |
| :-----: | :----------------: | :-----: | :---------: |
| [TTGO-T7-Demo](https://github.com/LilyGO/TTGO-T7-Demo) | ✓ | | GPIO, PSRAM, Wi-Fi examples |

### PlatformIO

<!-- Pending verification: add the PlatformIO configuration or mark this platform not applicable. -->

### Arduino

1. Install [Arduino IDE](https://www.arduino.cc/en/software) and [Arduino ESP32](https://docs.espressif.com/projects/arduino-esp32/en/latest/)
2. In **Tools → Board**, configure:

| Arduino IDE Setting | Value |
| :-----------------: | :---: |
| Board | **ESP32 Wrover Module** |
| Upload Speed | 921600 |
| Flash Size | **4MB (32Mb)** or **16MB (128Mb)** |
| Partition Scheme | **Huge APP (3MB No OTA/1MB SPIFFS)** |
| PSRAM | **Enabled** |

### Development Platforms

<!-- Pending verification: list supported development platforms or mark them not applicable. -->


## Related Videos

<!-- Pending verification. Add authoritative product information here. -->

## Key Features

- ESP32-WROVER-E (Xtensa dual-core LX6 @ 240 MHz), Wi-Fi + Bluetooth 4.2 + BLE
- 4 or 16 MB Flash, 8 MB PSRAM
- CH9102 USB-to-UART
- STEMMA QT / Qwiic JST-SH connector
- Compact Mini32 form factor (40 × 31 mm)
- MicroPython support
- Battery support (Li-Po with charging)

## Specifications

| Parameter | Value |
| --- | --- |
| SOC | ESP32-WROVER-E, Dual-core LX6 @ 240 MHz |
| Flash | 4 MB or 16 MB |
| PSRAM | 8 MB |
| Wireless | Wi-Fi 2.4 GHz 802.11 b/g/n, Bluetooth 4.2 + BLE |
| USB Serial | CH9102 |
| Dimensions | 40 × 31 mm |

## Pinout

<img src="/products/t7-series/t7/index/image/t7-1.jpg" alt="T7 V1.3 board silkscreen pin labels" width=100%>

### Pin Mapping

Orient V1.3 as in the front view, with USB at the bottom. Read each column from top to bottom. Numbers on the silkscreen are shown as GPIO numbers. Other labels follow the silkscreen, with NC indicating an unconnected pin.

#### Left Header (Outer Column)

| Left outer | 1     | 2     | 3     | 4      | 5      | 6      | 7     | 8     | 9     | 10    |
| :--------: | :---: | :---: | :---: | :----: | :----: | :----: | :---: | :---: | :---: | :---: |
| ESP32      | GND   | NC    | VN    | GPIO35 | GPIO33 | GPIO34 | TMS   | NC    | SD2   | CMD   |

#### Left Header (Inner Column)

| Left inner | 1     | 2     | 3      | 4      | 5      | 6      | 7     | 8     | 9     | 10    |
| :--------: | :---: | :---: | :----: | :----: | :----: | :----: | :---: | :---: | :---: | :---: |
| ESP32      | RST   | VP    | GPIO26 | GPIO18 | GPIO19 | GPIO23 | GPIO5 | 3V3   | TCK   | SD3   |

#### Right Header (Inner Column)

| Right inner | 1     | 2     | 3      | 4      | 5      | 6      | 7     | 8     | 9     | 10    |
| :---------: | :---: | :---: | :----: | :----: | :----: | :----: | :---: | :---: | :---: | :---: |
| ESP32       | TXD   | RXD   | GPIO22 | GPIO21 | GPIO17 | GPIO16 | GND   | 5V    | TDO   | SD0   |

#### Right Header (Outer Column)

| Right outer | 1     | 2      | 3      | 4      | 5     | 6     | 7     | 8     | 9     | 10    |
| :---------: | :---: | :----: | :----: | :----: | :---: | :---: | :---: | :---: | :---: | :---: |
| ESP32       | GND   | GPIO27 | GPIO25 | GPIO32 | TDI   | GPIO4 | GPIO0 | GPIO2 | SD1   | CLK   |

## Dimensions

<!-- Pending verification. Add authoritative product information here. -->

## Package Contents

- 1 × TTGOT7 Mini32 V1.3 Development Board
- 2 × Long female pins
- 4 × Short female pins
- 2 × pins

![T7 V1.3 Mini32 package contents](/products/t7-series/t7/index/image/t7-package.jpg)


## Schematic

<!-- Pending verification. Add authoritative product information here. -->

## Datasheets

<!-- Pending verification. Add authoritative product information here. -->

## Software Development

* [TTGO-T7-Demo GitHub Repository](https://github.com/LilyGO/TTGO-T7-Demo)

## FAQ

## Changelog

| Version | Date | Notes |
| --- | --- | --- |
| V1.3 | | Initial release |
| V1.5 | | Added PSRAM |
