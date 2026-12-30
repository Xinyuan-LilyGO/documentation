---
title: LILYGO T3-S3 E-Paper 2.4G
show_source: false
tags: ESP32-S3, E-Paper, SX1280, LoRa, 2.4GHz
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/ts-s3-epaper?variant=44611883827381" />
<SkuBadge sku="H730" />

<ImageGallery :columns="3" :images="[
  { src: '/products/t3-series/t3-s3-e-paper-2.4g/index/image/t3-s3-e-paper-2.4g-1.jpg', alt: 'T3-S3 E-Paper 2.4G' }
]" />

## Overview

T3-S3 E-Paper 2.4G is the independent SX1280 hardware version in the T3-S3 E-Paper family. It shares the display, MCU, and enclosure with H727/H729, while using a different radio device, frequency, and firmware configuration. Use the 2.4 GHz configuration on this page for H730.

## Quick Start

<ProductFirmwareFlasher />

### Example Applications

- [Lilygo-LoRa-Epaper-series](https://github.com/Xinyuan-LilyGO/Lilygo-LoRa-Epaper-series)

### PlatformIO

Clone the repository, select the SX1280/2.4 GHz example in `platformio.ini`, then build and upload.

### Arduino

Install [Arduino IDE](https://www.arduino.cc/en/software) and the ESP32 Arduino package. Select ESP32S3 Dev Module and follow the repository configuration.

### Development Platforms

1. [PlatformIO](https://platformio.org/)
2. [Arduino IDE](https://www.arduino.cc/en/software)


## Related Videos

<!-- Pending verification. Add authoritative product videos here. -->

## Key Features

- ESP32-S3FH4R2, 4 MB Flash, 2 MB PSRAM
- 2.13-inch DEPG0213BN E-Paper display (250 × 122)
- SX1280 2.4 GHz radio module, H730 SKU
- TF card, STEMMA QT/QWIIC, USB-C, and Li-Po battery power

## Specifications

| Component | Specification |
| :-- | :-- |
| MCU | ESP32-S3FH4R2 |
| Flash / PSRAM | 4 MB / 2 MB |
| Display | 2.13-inch DEPG0213BN, 250 × 122 |
| LoRa | SX1280, 2.4 GHz |
| Storage | TF card |
| Power | USB-C or 3.7 V Li-Po battery |

## Pinout

<img src="/products/t3-series/t3-s3-e-paper/index/image/t3-s3-e-paper-en.jpg" alt="T3-S3 E-Paper pin diagram" width=100%>

### Pin Mapping

#### E-Paper Display

| DEPG0213BN | DC     | CS     | CLK   | RST    | BUSY   | MOSI   |
| :--------: | :----: | :----: | :---: | :----: | :----: | :----: |
| ESP32-S3   | GPIO16 | GPIO15 | GPIO4 | GPIO47 | GPIO48 | GPIO11 |

#### LoRa

| SX1280   | MOSI  | SCLK  | CS    | DIO    | RST   | MISO  |
| :------: | :---: | :---: | :---: | :----: | :---: | :---: |
| ESP32-S3 | GPIO6 | GPIO5 | GPIO7 | GPIO33 | GPIO8 | GPIO3 |

#### TF Card

| TF       | CS     | MOSI   | SCK    | MISO  |
| :------: | :----: | :----: | :----: | :---: |
| ESP32-S3 | GPIO13 | GPIO11 | GPIO14 | GPIO2 |

The e-paper display and TF card share GPIO11 (MOSI) and use GPIO15 and GPIO13 respectively for chip select.

#### QWIIC (UART)

| QWIIC    | TXD    | RXD    |
| :------: | :----: | :----: |
| ESP32-S3 | GPIO43 | GPIO44 |

The QWIIC connector also carries GND and 3V3. The diagram does not label separate SDA or SCL pins.

#### UART (Header Functions)

| UART     | U0CTS  | U0RTS  | U1RXD  |
| :------: | :----: | :----: | :----: |
| ESP32-S3 | GPIO16 | GPIO15 | GPIO18 |

#### FSPI (Header Functions)

| FSPI     | TOUCH12 / CLK | HD     | CS0    | D      | CLK    | Q      |
| :------: | :-----------: | :----: | :----: | :----: | :----: | :----: |
| ESP32-S3 | GPIO12        | GPIO33 | GPIO34 | GPIO35 | GPIO36 | GPIO37 |

The headers also expose GPIO48, GPIO47, GPIO0, GPIO38, GPIO39, GPIO40, GPIO41, GPIO45, GPIO46 and GPIO42. GPIO16, GPIO15, GPIO47 and GPIO48 connect to the display. GPIO33 connects to the radio.

## Dimensions

<!-- Pending verification. Add the H730 dimensions. -->

## Package Contents

- 1 × T3-S3 E-Paper 2.4G
- Antenna and accessories depend on the current store SKU

## Schematic

- [T3-S3 E-Paper V1.0 (SX1280) Schematic](/products/t3-series/t3-s3-e-paper/index/hardware/T3S3_E-paper-V1.0-23-12-16.pdf)

## Datasheets

- [ESP32-S3 Datasheet](/datasheet/esp32-s3_datasheet_en.pdf)
- [SX1280 Datasheet](/datasheet/DS_SX1280-1_V3.3.pdf)

## Software Development

- [Lilygo-LoRa-Epaper-series GitHub repository](https://github.com/Xinyuan-LilyGO/Lilygo-LoRa-Epaper-series)

### Dependencies

Use the RadioLib and project configuration in the repository as the reference.

## FAQ

* **Q. Can H730 use the H727/H729 SX1262 configuration?**<br>
  A. No. H730 uses SX1280 and 2.4 GHz radio parameters. Use the matching board configuration.

## Changelog

| Version | Release Date | Update Description |
| :-- | :-- | :-- |
| H730 | — | Independent SX1280 2.4 GHz hardware version |
