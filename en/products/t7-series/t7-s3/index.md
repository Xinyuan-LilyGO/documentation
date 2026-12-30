---
title: T7-S3
show_source: false
tags: ESP32-S3, Wi-Fi, Bluetooth, PSRAM, Qwiic, IoT, General Purpose
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t7-s3" />
<SkuBadge sku="H582" />

<ImageGallery :columns="3" :images="[
  { src: '/products/t7-series/t7-s3/index/image/t7-s3-1.jpg', alt: 'T7-S3 front view' },
  { src: '/products/t7-series/t7-s3/index/image/t7-s3-2.jpg', alt: 'T7-S3 back view' },
  { src: '/products/t7-series/t7-s3/index/image/t7-s3-3.jpg', alt: 'T7-S3 dimensions' },
]" />

## Overview

LILYGO T7-S3 is a compact general-purpose development board based on the **ESP32-S3-WROOM-1** module with 16 MB Flash, 8 MB PSRAM, USB-C, and Bluetooth 5.0. It features a STEMMA QT / Qwiic JST-SH connector for easy I2C expansion, Li-Po battery support, and a 3.9 × 3.1 cm footprint. Suitable for IoT prototyping, sensor hubs, and any project benefiting from the ESP32-S3's dual-core LX7 performance and USB OTG capability.

## Quick Start

> See the same-directory [Quick Start Guide](quick-start.md) for detailed steps.

<ProductFirmwareFlasher product-id="t7-s3" />

### Example Applications

| Example | PlatformIO/Arduino | ESP-IDF | Description |
| :-----: | :----------------: | :-----: | :---------: |
| [LilyGo-T7-S3](https://github.com/Xinyuan-LilyGO/T7-S3) | ✓ | | GPIO, PSRAM, Wi-Fi, sensor examples |

### PlatformIO

<!-- Pending verification: add the PlatformIO configuration or mark this platform not applicable. -->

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

<!-- Pending verification. Add authoritative product information here. -->

## Key Features

- ESP32-S3-WROOM-1, dual-core LX7 @ 240 MHz, Wi-Fi + Bluetooth 5.0
- 16 MB Flash, 8 MB PSRAM
- USB-C (power, programming, USB OTG)
- STEMMA QT / Qwiic JST-SH I2C connector
- Li-Po battery support with charging
- Compact 39 × 31 mm board

## Specifications

| Parameter | Value |
| --- | --- |
| SOC | ESP32-S3-WROOM-1, Dual-core LX7 @ 240 MHz |
| Flash | 16 MB |
| PSRAM | 8 MB |
| Wireless | Wi-Fi 2.4 GHz 802.11 b/g/n, Bluetooth 5.0 |
| USB | 1 × USB-C (OTG capable) |
| Expansion | Qwiic / STEMMA QT (I2C) |
| Dimensions | 39 × 31 mm |

![T7-S3 Specifications](/products/t7-series/t7-s3/index/image/t7-s3-info.jpg)

## Pinout

<img src="/products/t7-series/t7-s3/index/image/t7-s3-pinout.jpg" alt="T7-S3 pinout" width=100%>

### Pin Mapping

#### Battery Measurement

| Battery  | ADC   |
| :------: | :---: |
| ESP32-S3 | GPIO2 |

#### Onboard LED

| LED      | LED    |
| :------: | :----: |
| ESP32-S3 | GPIO17 |

#### UART0

| UART0    | TXD    | RXD    | U0RTS  | U0CTS  |
| :------: | :----: | :----: | :----: | :----: |
| ESP32-S3 | GPIO43 | GPIO44 | GPIO15 | GPIO16 |

#### UART1

| UART1    | U1TXD  | U1RXD  |
| :------: | :----: | :----: |
| ESP32-S3 | GPIO17 | GPIO18 |

GPIO17 also drives the onboard LED.

#### Touch Channels

| Touch    | TOUCH01 | TOUCH02 | TOUCH03 | TOUCH04 | TOUCH05 | TOUCH06 | TOUCH07 | TOUCH08 | TOUCH09 | TOUCH10 | TOUCH11 | TOUCH12 | TOUCH13 | TOUCH14 |
| :------: | :-----: | :-----: | :-----: | :-----: | :-----: | :-----: | :-----: | :-----: | :-----: | :-----: | :-----: | :-----: | :-----: | :-----: |
| ESP32-S3 | GPIO1   | GPIO2   | GPIO3   | GPIO4   | GPIO5   | GPIO6   | GPIO7   | GPIO8   | GPIO9   | GPIO10  | GPIO11  | GPIO12  | GPIO13  | GPIO14  |

TOUCH denotes ESP32-S3 capacitive touch channels. The diagram shows no INT, SDA, SCL or RST assignments for a separate touch controller.

#### ADC1

| ADC1     | CH0   | CH1   | CH2   | CH4           | CH6   | CH7   | CH8   | CH9    |
| :------: | :---: | :---: | :---: | :-----------: | :---: | :---: | :---: | :----: |
| ESP32-S3 | GPIO1 | GPIO2 | GPIO3 | GPIO4 / GPIO5 | GPIO7 | GPIO8 | GPIO9 | GPIO10 |

#### ADC2

| ADC2     | CH0    | CH1    | CH2    | CH3            | CH4    | CH5    | CH6    | CH7    |
| :------: | :----: | :----: | :----: | :------------: | :----: | :----: | :----: | :----: |
| ESP32-S3 | GPIO11 | GPIO12 | GPIO13 | GPIO6 / GPIO14 | GPIO15 | GPIO16 | GPIO17 | GPIO18 |

The diagram labels two GPIOs each for ADC1_CH4 and ADC2_CH3. A slash in the ADC tables separates conflicting labels. The actual channel assignments remain pending verification.

#### FSPI

| FSPI     | CLK    | WP              | Q      | CS0    | HD    | D      |
| :------: | :----: | :-------------: | :----: | :----: | :---: | :----: |
| ESP32-S3 | GPIO12 | GPIO14 / GPIO38 | GPIO13 | GPIO10 | GPIO9 | GPIO11 |

#### JTAG

| JTAG     | TDO    | TDI    | TCK    | TMS    |
| :------: | :----: | :----: | :----: | :----: |
| ESP32-S3 | GPIO40 | GPIO41 | GPIO39 | GPIO42 |

#### Clock Outputs

| Clock    | CLK_OUT1 | CLK_OUT2 |
| :------: | :------: | :------: |
| ESP32-S3 | GPIO43   | GPIO44   |

#### STEMMA QT / QWIIC

The four-pin connector at the lower left is labeled GND, 3V3, 14 and 13. The diagram does not identify which signal is SDA or SCL.

## Dimensions

<!-- Pending verification. Add authoritative product information here. -->

## Package Contents

- 1 × T7-S3 V1.1
- 2 × 2.54 mm male pin headers (1 × 10P)
- 2 × 2.54 mm long female pin headers (1 × 10P)
- 2 × 2.54 mm short female pin headers (1 × 10P)
- 1 × JST 1.25 mm 2P connector

![T7-S3 package contents](/products/t7-series/t7-s3/index/image/t7-s3-package.jpg)


## Schematic

<!-- Pending verification. Add authoritative product information here. -->

## Datasheets

<!-- Pending verification. Add authoritative product information here. -->

## Software Development

* [LilyGo-T7-S3 GitHub Repository](https://github.com/Xinyuan-LilyGO/T7-S3)

## FAQ

## Changelog

| Version | Date | Notes |
| --- | --- | --- |
| V1.0 | | Initial release |
