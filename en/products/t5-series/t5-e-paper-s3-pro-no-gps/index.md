---
title: LILYGO T5 E-Paper S3 Pro Without GPS
show_source: false
tags: E-Paper, ESP32-S3, LoRa, No GPS, Magsafe
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t5-e-paper-s3-pro?variant=52458433806517" />
<SkuBadge sku="H752-A" />
<SkuBadge sku="H752-B" />
<SkuBadge sku="H752-D" />
<SkuBadge sku="H752-C" />

<ImageGallery :columns="3" :images="[
  { src: '/products/t5-series/t5-e-paper-s3-pro-no-gps/index/image/t5-e-paper-s3-pro-no-gps-1.jpg', alt: 'T5 E-Paper S3 Pro without GPS' }
]" />

## Overview

T5 E-Paper S3 Pro Without GPS is an independent hardware configuration of T5-4.7-S3 E-Paper Pro. It retains the 4.7-inch E-Paper display, GT911 touch, SX1262 LoRa, PCF85063 RTC, TPS65185, and battery management, while omitting the MIA-M10Q GPS module. H752-A/B/C/D share this page because they differ only by LoRa frequency. See the T5 E-Paper S3 Pro page for GPS versions H752-01/02/03/04.

| Radio version | SKU |
| :-- | :-- |
| 868 MHz | `H752-A` |
| 915 MHz | `H752-B` |
| 433 MHz | `H752-D` |
| 920 MHz | `H752-C` |

## Quick Start

<ProductFirmwareFlasher />

### Example Applications

- [T5S3-4.7-e-paper-PRO examples](https://github.com/Xinyuan-LilyGO/T5S3-4.7-e-paper-PRO)

### PlatformIO

Clone the repository, select the no-GPS configuration in `platformio.ini`, then build and upload.

### Arduino

Install [Arduino IDE](https://www.arduino.cc/en/software) and the ESP32 Arduino package. Select ESP32S3 Dev Module.

### Development Platforms

1. [PlatformIO](https://platformio.org/)
2. [Arduino IDE](https://www.arduino.cc/en/software)


## Related Videos

<!-- Pending verification. Add authoritative product videos here. -->

## Key Features

- ESP32-S3-WROOM-1, 16 MB Flash, 8 MB PSRAM
- 4.7-inch ED047TC1 E-Paper display (960 × 540) and GT911 capacitive touch
- SX1262 LoRa, sold as H752-A/B/C/D frequency options
- No MIA-M10Q GPS, with MagSafe, USB, TF card, and QWIIC

## Specifications

| Component | Specification |
| :-- | :-- |
| MCU | ESP32-S3-WROOM-1 |
| Display | 4.7-inch ED047TC1, 960 × 540 |
| Touch | GT911, two-point |
| LoRa | SX1262, 433/868/915/920 MHz by SKU |
| GPS | Not installed |
| RTC | PCF85063 |
| Storage | TF card |
| Charging | MagSafe + USB |

## Pinout

<img src="/products/t5-series/t5-e-paper-s3-pro/index/image/t5-e-paper-s3-pro-en.jpg" alt="T5 E-Paper S3 Pro without-GPS pin diagram" width=100%>

### Pin Mapping

H752-A/B/C/D boards omit GPS. Ignore the optional GPS interface in the diagram.

#### E-Paper Display (Pin Diagram)

| ED047TC1 | D7     | D6     | D5     | D4     | D3     | D2     | D1     | D0     | BL              | STH   | CKH    | CKV    | CFG_CLK | CFG_STR | CFG_DATA |
| :------: | :----: | :----: | :----: | :----: | :----: | :----: | :----: | :----: | :-------------: | :---: | :----: | :----: | :-----: | :-----: | :------: |
| ESP32-S3 | GPIO38 | GPIO45 | GPIO47 | GPIO21 | GPIO14 | GPIO13 | GPIO12 | GPIO11 | GPIO40 / GPIO11 | GPIO9 | GPIO10 | GPIO39 | GPIO42  | GPIO1   | GPIO2    |

The Chinese diagram labels BL as GPIO40 and the English diagram labels it as GPIO11. Several display pins overlap touch, LoRa and TF card signals in the diagram. Check the hardware revision before wiring.

#### LoRa (Pin Diagram)

| SX1262   | MISO  | MOSI   | SCLK   | CS     | IRQ    | RST   | BUSY   |
| :------: | :---: | :----: | :----: | :----: | :----: | :---: | :----: |
| ESP32-S3 | GPIO8 | GPIO17 | GPIO18 | GPIO46 | GPIO10 | GPIO1 | GPIO47 |

#### Touch Panel

| GT911    | RST   | INT   | SCL    | SDA    |
| :------: | :---: | :---: | :----: | :----: |
| ESP32-S3 | GPIO9 | GPIO3 | GPIO40 | GPIO39 |

#### Real-Time Clock

| PCF85063 | SDA    | SCL    | INT   |
| :------: | :----: | :----: | :---: |
| ESP32-S3 | GPIO39 | GPIO40 | GPIO2 |

The touch panel and RTC share I2C.

#### TF Card

| TF       | CS     | SCLK   | MOSI   | MISO   |
| :------: | :----: | :----: | :----: | :----: |
| ESP32-S3 | GPIO12 | GPIO14 | GPIO13 | GPIO21 |

## Dimensions

<!-- Pending verification. Add the no-GPS dimensions. -->

## Package Contents

- 1 × T5 E-Paper S3 Pro without GPS
- Antenna and accessories depend on the current store SKU

## Schematic

- [T5 E-Paper S3 Pro V1.0 reference schematic](/products/t5-series/t5-e-paper-s3-pro/index/hardware/T5-E-paper-S3-Pro-V1.0-24-12-24.pdf)

The MIA-M10Q GPS module shown in the schematic is omitted on the no-GPS version.

## Datasheets

- [ESP32-S3 Datasheet](/datasheet/esp32-s3_datasheet_en.pdf)
- [SX1262 Datasheet](/datasheet/DS_SX1261_SX1262.pdf)

## Software Development

- [T5S3-4.7-e-paper-PRO GitHub repository](https://github.com/Xinyuan-LilyGO/T5S3-4.7-e-paper-PRO)

### Dependencies

Use the project configuration in the repository as the reference.

## FAQ

* **Q. Can the no-GPS version run the GPS example?**<br>
  A. No. H752-A/B/C/D do not include an MIA-M10Q GPS module.

## Changelog

| Version | Release Date | Update Description |
| :-- | :-- | :-- |
| H752-A/B/C/D | — | No-GPS hardware version sold by LoRa frequency |
