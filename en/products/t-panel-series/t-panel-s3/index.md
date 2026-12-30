---
title: T-Panel S3
show_source: false
tags: ESP32-S3, ESP32-H2, RS485, CAN, Touch Screen
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t-panel-s3?variant=43906149318837" />
<SkuBadge sku="H719" />

<ImageGallery :columns="3" :images="[
  { src: '/products/t-panel-series/t-panel-s3/index/image/t-panel-s3-1.jpg', alt: 'T-Panel S3 front' },
  { src: '/products/t-panel-series/t-panel-s3/index/image/t-panel-s3-2.jpg', alt: 'T-Panel S3 back' },
]" />

## Overview

T-Panel S3 is a compact smart-home control panel built around a dual-MCU architecture: the ESP32-S3 serves as the primary application processor while the ESP32-H2 provides IEEE 802.15.4 / Thread / Zigbee wireless coprocessor capability. This H719 page documents the RS485 sales version with a 4.0-inch 480×480 IPS RGB touchscreen, SD card storage, and a 16-bit I2C IO expander (XL9535). See the separate T-Panel S3 CANFD page for H720.

## Quick Start

> See the same-directory [Quick Start Guide](quick-start.md) for detailed steps.

<ProductFirmwareFlasher product-id="t-panel-s3" />

### Hardware Assembly

<!-- Soldering headers, installing antennas, etc. -->

### Example Applications

<!-- Pending verification: add authoritative examples or mark this platform not applicable. -->

### PlatformIO

<!-- Pending verification: add the PlatformIO configuration or mark this platform not applicable. -->

### Arduino

<!-- Link to or embed the Arduino setup guide. -->

### Development Platforms

<!-- Pending verification: list supported development platforms or mark them not applicable. -->

### ESP-IDF

Requires ESP-IDF ≥ v5.5.4. Clone the repository and open any example under `project/`:

```bash
git clone https://github.com/Xinyuan-LilyGO/T-Panel.git
cd T-Panel
idf.py set-target esp32s3
idf.py build flash monitor
```

## Related Videos

<!-- Product promo videos and tutorial videos. -->

## Key Features

- 4.0" 480×480 IPS LCD with SPI init + RGB parallel data bus (ST7701S controller)
- Dual-MCU: ESP32-S3 (16 MB Flash, 8 MB PSRAM) + ESP32-H2 (4 MB Flash)
- Wi-Fi 2.4 GHz + Bluetooth 5 LE (ESP32-S3) and IEEE 802.15.4 + Bluetooth 5 LE (ESP32-H2)
- Capacitive touch via CST3240 (I2C)
- MicroSD card slot (SPI interface)
- 16-bit IO expander via XL9535 (I2C, address 0x20)
- RS485 (500 kbps) field-bus transceiver module (H719)
- Input voltage range: 7–24 V
- Compatible with Arduino, PlatformIO, and ESP-IDF

## Specifications

| Parameter | Value |
| --- | --- |
| SOC | ESP32-S3 |
| Flash | 16 MB |
| PSRAM | 8 MB |
| Co-processor | ESP32-H2-MINI-1 (4 MB Flash) |
| Display | 4.0" 480×480 IPS, ST7701S, SPI+RGB |
| Touch | CST3240, I2C |
| Wireless | Wi-Fi 2.4 GHz, BT 5 LE (S3); IEEE 802.15.4, BT 5 LE (H2) |
| IO Expander | XL9535, 16-bit, I2C |
| Field-bus | RS485 (H719) |
| Input Voltage | 7–24 V |
| Weight | <!-- g --> |
| Package size | <!-- mm --> |

## Pinout

<img src="/products/t-panel-series/t-panel-s3/index/image/t-panel-s3-pinout.jpg" alt="pin diagram" width=100%>

### Pin Mapping

#### Display

| ST7701S  | BL     | VSYNC  | HSYNC  | PCLK   | R0     | R1     | R2     | R3     | R4     | G0    | G1    | G2    | G3    | G4     | G5     | B0    | B1    | B2    | B3    | B4    | SPI CS | SPI SCLK | SPI MOSI | RESET |
| :------: | :----: | :----: | :----: | :----: | :----: | :----: | :----: | :----: | :----: | :---: | :---: | :---: | :---: | :----: | :----: | :---: | :---: | :---: | :---: | :---: | :----: | :------: | :------: | :---: |
| ESP32-S3 | GPIO14 | GPIO40 | GPIO39 | GPIO41 | GPIO12 | GPIO13 | GPIO42 | GPIO46 | GPIO45 | GPIO6 | GPIO7 | GPIO8 | GPIO9 | GPIO10 | GPIO11 | GPIO1 | GPIO2 | GPIO3 | GPIO4 | GPIO5 |        |          |          |       |
| XL9535   |        |        |        |        |        |        |        |        |        |       |       |       |       |        |        |       |       |       |       |       | P17    | P15      | P16      | P05   |

The ESP32-S3 drives the RGB bus and backlight. The XL9535 handles display reset and SPI initialization.

#### Touch Panel

| CST3240  | SDA    | SCL    | INT    | RESET |
| :------: | :----: | :----: | :----: | :---: |
| ESP32-S3 | GPIO17 | GPIO18 | GPIO21 |       |
| XL9535   |        |        |        | P04   |

The V1.2 schematic and driver connect touch reset to XL9535 P04. The diagram above labels it P03, which connects to ESP32-H2 GPIO5 on V1.2.

#### SD Card

| SD       | CS     | SCK    | MOSI   | MISO   |
| :------: | :----: | :----: | :----: | :----: |
| ESP32-S3 | GPIO38 | GPIO36 | GPIO35 | GPIO37 |

#### I/O Expander

| XL9535   | SDA    | SCL    |
| :------: | :----: | :----: |
| ESP32-S3 | GPIO17 | GPIO18 |

The XL9535 uses address 0x20 on the I2C bus shared with the touch panel.

#### RS485 / CAN

| RS485 / CAN | TX     | RX     | RS485 CON |
| :---------: | :----: | :----: | :-------: |
| ESP32-S3    | GPIO16 | GPIO15 |           |
| XL9535      |        |        | P07       |

#### ESP32-H2 Coprocessor

| ESP32-H2 | TX     | RX     | EN     | BOOT   | GPIO12 | GPIO4 | GPIO5 |
| :------: | :----: | :----: | :----: | :----: | :----: | :---: | :---: |
| ESP32-S3 | GPIO48 | GPIO47 | GPIO34 | GPIO33 |        |       |       |
| XL9535   |        |        |        |        | P01    | P02   | P03   |

## Dimensions

<img src="/products/t-panel-series/t-panel-s3/index/image/t-panel-s3-3.jpg" alt="dimensions" width=100%>

## Package Contents


> **Pending verification:** No package list is recorded in this repository snapshot.

## Schematic

[T-Panel V1.2 Schematic (PDF)](/products/t-panel-series/t-panel-s3/index/hardware/T-Panel_V1.2.pdf)

## Datasheets

- [ST7701S Display Controller](/datasheet/ST7701S_SPEC_V1.4.pdf)
- [YDP395BT001 Display Panel](/datasheet/YDP395BT001-V2.pdf)
- [CST3240 Touch Controller](/datasheet/HYNITRON-CST3240_V1.0.pdf)
- [XL9535 IO Expander](/datasheet/XL9535.pdf)
- [ESP32-H2-MINI-1](/datasheet/esp32-h2-mini-1_mini-1u_datasheet_en.pdf)

## Software Development

- [T-Panel GitHub Repository](https://github.com/Xinyuan-LilyGO/T-Panel)

## FAQ

## Changelog

| Version | Date | Notes |
| --- | --- | --- |
| V1.2 | | Latest hardware revision |
| V1.0 | | Initial release |
