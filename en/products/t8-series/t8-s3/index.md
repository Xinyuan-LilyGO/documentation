---
title: T8-S3
show_source: false
tags: ESP32-S3, PSRAM, Wi-Fi, Bluetooth, MicroPython, TF card
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t8-c3" />
<SkuBadge sku="H669" />

<ImageGallery :columns="3" :images="[
  { src: '/products/t8-series/t8-s3/index/image/t8-s3-1.jpg', alt: 'T8-S3 front view' },
  { src: '/products/t8-series/t8-s3/index/image/t8-s3-2.jpg', alt: 'T8-S3 side view' },
  { src: '/products/t8-series/t8-s3/index/image/t8-s3-dimensions.jpg', alt: 'T8-S3 dimensions' },
]" />

## Overview

LILYGO T8-S3 is a high-resource development board based on ESP32-S3 with 16 MB Flash and 8 MB PSRAM. It provides 2.4 GHz Wi-Fi, Bluetooth 5, a TF card slot, USB Type-C, a Li-Po battery connector, a programmable LED, and a 3D antenna. It is suitable for image processing, MicroPython, and data-intensive IoT applications.

T8-S3 and T8-C3 are different hardware designs. The T8-S3 pinout, TF card SPI configuration, and memory resources must not be used with T8-C3.

## Quick Start

- PlatformIO: clone the [T8-S3 GitHub repository](https://github.com/Xinyuan-LilyGO/T8-S3) and use its `esp32s3_flash_16MB` board definition.
- Arduino IDE: select **dfrobot_firebeetle2_esp32s3** and copy the repository `libraries` directory into the Arduino libraries directory.
- Enable external PSRAM and configure Flash as 16 MB.
- Use the T8-S3 pin table on this page for the TF card and on-board LED.

See the [Quick Start](./quick-start) page for detailed steps.

<ProductFirmwareFlasher />

### Example Applications

<!-- Pending verification: add authoritative examples or mark this platform not applicable. -->

### PlatformIO

<!-- Pending verification: add the PlatformIO configuration or mark this platform not applicable. -->

### Arduino

<!-- Pending verification: add the Arduino configuration or mark this platform not applicable. -->

### Development Platforms

<!-- Pending verification: list supported development platforms or mark them not applicable. -->


## Related Videos

<!-- Pending verification. Add an authoritative T8-S3 video link. -->

## Key Features

- ESP32-S3 dual-core Xtensa LX7 up to 240 MHz
- 16 MB Flash and 8 MB external PSRAM
- 2.4 GHz Wi-Fi 802.11 b/g/n and Bluetooth 5 LE
- TF card slot with SPI on GPIO10, GPIO11, GPIO12, and GPIO13
- On-board LED on GPIO48 and peripheral power enable on GPIO21
- USB Type-C, BOOT/RESET buttons, and JST-PH 1.25 mm 2-pin battery connector
- On-board 3D Wi-Fi antenna with an option for an IPEX external antenna
- MicroPython, Arduino, and ESP-IDF support

## Specifications

| Parameter | Value |
| --- | --- |
| SoC | ESP32-S3, dual-core Xtensa LX7, up to 240 MHz |
| Flash | 16 MB |
| PSRAM | 8 MB external QSPI PSRAM |
| Wireless | 2.4 GHz Wi-Fi 802.11 b/g/n, Bluetooth 5 LE |
| Storage | TF card slot in SPI mode |
| USB | 1 × USB Type-C |
| On-board LED | GPIO48 |
| Peripheral power enable | GPIO21 |
| Battery connector | JST-PH 1.25 mm, 2-pin |
| Dimensions | Approximately 63 × 26 × 7 mm |

![T8-S3 specifications](/products/t8-series/t8-s3/index/image/t8-s3-info.jpg)

## Pinout

<img src="/products/t8-series/t8-s3/index/image/t8-s3-pinout.jpg" alt="T8-S3 pinout" width=100%>

### Pin Mapping

#### TF Card

| TF       | CS     | MOSI   | SCK    | MISO   |
| :------: | :----: | :----: | :----: | :----: |
| ESP32-S3 | GPIO10 | GPIO11 | GPIO12 | GPIO13 |

#### Peripheral Power

| Power    | EN         |
| :------: | :--------: |
| ESP32-S3 | **GPIO21** |

Set `Power_Enable_Pin` (**GPIO21**) **high** before initializing the TF card.

#### Onboard LED

| LED      | LED_Pin |
| :------: | :-----: |
| ESP32-S3 | GPIO48  |

GPIO48 is not exposed on the headers.

#### Battery Measurement (V1.2)

| Battery  | BAT_ADC |
| :------: | :-----: |
| ESP32-S3 | GPIO4   |

#### UART

| UART     | TX     | RX     | U0RTS  | U0CTS  | U1TXD  | U1RXD  |
| :------: | :----: | :----: | :----: | :----: | :----: | :----: |
| ESP32-S3 | GPIO43 | GPIO44 | GPIO15 | GPIO16 | GPIO17 | GPIO18 |

#### JTAG

| JTAG     | MTMS   | MTDI   | MTDO   | MTCK   |
| :------: | :----: | :----: | :----: | :----: |
| ESP32-S3 | GPIO42 | GPIO41 | GPIO40 | GPIO39 |

#### FSPI

| FSPI     | WP     | Q      | CLK    | D      | CS0    | HD     |
| :------: | :----: | :----: | :----: | :----: | :----: | :----: |
| ESP32-S3 | GPIO38 | GPIO37 | GPIO36 | GPIO35 | GPIO34 | GPIO33 |

#### Touch Channels

| Touch    | TOUCH01 | TOUCH02 | TOUCH03 | TOUCH05 | TOUCH06 | TOUCH07 | TOUCH08 | TOUCH09 |
| :------: | :-----: | :-----: | :-----: | :-----: | :-----: | :-----: | :-----: | :-----: |
| ESP32-S3 | GPIO1   | GPIO2   | GPIO3   | GPIO5   | GPIO6   | GPIO7   | GPIO8   | GPIO9   |

#### ADC1

| ADC1     | CH1   | CH2   | CH3   | CH5   | CH6   | CH7   | CH8   | CH9   |
| :------: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| ESP32-S3 | GPIO1 | GPIO2 | GPIO3 | GPIO5 | GPIO6 | GPIO7 | GPIO8 | GPIO9 |

#### ADC2

| ADC2     | CH3    | CH4    | CH5    | CH6    | CH7    |
| :------: | :----: | :----: | :----: | :----: | :----: |
| ESP32-S3 | GPIO14 | GPIO15 | GPIO16 | GPIO17 | GPIO18 |

#### Expansion Connectors

In the orientation shown above, the left header exposes GPIO1, GPIO2, GPIO3, GPIO5 through GPIO9, GPIO14 through GPIO18, GPIO32 and GND. The right header exposes GPIO21, GPIO33 through GPIO42, GND, 3V3 and 5V. Check the silkscreen and schematic for your board revision before using the STEMMA QT/QWIIC connector.

## Dimensions

![T8-S3 dimensions](/products/t8-series/t8-s3/index/image/t8-s3-dimensions.jpg)

## Package Contents

- T8-S3 board
- Two 1×15-pin header strips with 2.6 mm pitch
- One power cable
- One 130 mm flexible LED light strip

![T8-S3 package contents](/products/t8-series/t8-s3/index/image/t8-s3-package.jpg)

## Schematic

- [T8-S3 V1.2 schematic](/products/t8-series/t8-s3/index/hardware/T8-S3_v1.2.pdf)

## Datasheets

- [ESP32-S3 datasheet](/datasheet/esp32-s3_datasheet_en.pdf)

## Software Development

- [T8-S3 examples](https://github.com/Xinyuan-LilyGO/T8-S3)
- [Arduino-ESP32 documentation](https://docs.espressif.com/projects/arduino-esp32/en/latest/)
- [ESP-IDF documentation](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)
- [MicroPython ESP32-S3 downloads](https://micropython.org/download/ESP32_GENERIC_S3/)

## FAQ

- **Q. How do I enable PSRAM on T8-S3?**<br>
  A. Use the repository's 16 MB board definition and keep `BOARD_HAS_PSRAM` with the external QSPI PSRAM configuration. Arduino IDE must use an ESP32-S3 configuration that supports PSRAM.
- **Q. Why does TF card initialization fail?**<br>
  A. Use SPI with CS=GPIO10, MOSI=GPIO11, SCK=GPIO12, and MISO=GPIO13. Set GPIO21 high first to enable peripheral power.
- **Q. Can I flash a T8-C3 program directly to T8-S3?**<br>
  A. No. The chips, Flash/PSRAM resources, and pin mappings differ. Use the repository and board definition for the model you have.

## Changelog

| Version | Date | Notes |
| --- | --- | --- |
| V1.0–V1.1 | | Early hardware revisions |
| V1.2 | 2023-08 | Current publicly available schematic and pin-label revision |
