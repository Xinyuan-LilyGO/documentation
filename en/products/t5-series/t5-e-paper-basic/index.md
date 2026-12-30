---
title: T5-E-Paper-Basic
show_source: false
tags: ESP32-S3, E-Paper, 4.7-inch, AXP2602, XL9555, M5GFX, Wi-Fi, Bluetooth LE, TF Card
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t5-e-paper-basic?variant=53532550430901" />
<SkuBadge sku="H822" />

<ImageGallery :columns="3" :images="[
  { src: '/products/t5-series/t5-e-paper-basic/index/image/t5-e-paper-basic-1.jpg', alt: 'T5-E-Paper-Basic front and back views' },
  { src: '/products/t5-series/t5-e-paper-basic/index/image/t5-e-paper-basic-2.jpg', alt: 'T5-E-Paper-Basic angled views' },
]" />

## Overview

LILYGO T5 e-Paper Basic is an ESP32-S3 development board for a large-format parallel e-paper display. The official repository contains PlatformIO examples for the display, XL9555 I/O expander, SD card, Wi-Fi, AXP2602 battery gauge, factory testing, and an employee badge application. The repository version table lists a 4.7-inch-class 960 x 540 e-paper display. The factory-test application also contains a 1216 x 684 panel configuration selected with `FACTORY_TEST_PANEL_1216X684`.

## Quick Start

[Open the T5-E-Paper-Basic Quick Start guide](./quick-start)

| Example repository | PlatformIO | Arduino IDE | Description |
| :---: | :---: | :---: | :--- |
| [T5-E-Paper-Basic](https://github.com/Xinyuan-LilyGO/T5-E-Paper-Basic) | Yes | Manual setup | Display, SD card, Wi-Fi, AXP2602, factory-test, and employee-badge examples |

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

<!-- Product and tutorial videos will be added when available. -->

## Key Features

- ESP32-S3 MCU with 16 MB Flash
- 8-bit parallel EPD bus
- 960 x 540 standard display configuration
- Optional 1216 x 684 factory-test display configuration
- AXP2602 battery gauge and XL9555 I/O expander on I2C
- TF / SD card through SPI
- 2.4 GHz Wi-Fi and Bluetooth LE provided by ESP32-S3
- USB-C, USB CDC, and download interface
- USB-C and single-cell lithium battery power interfaces

## Specifications

| Parameter | Value |
| --- | --- |
| MCU | ESP32-S3 |
| Flash | 16 MB |
| Display bus | 8-bit parallel EPD |
| Standard display configuration | 960 x 540 |
| Factory-test display configuration | 1216 x 684 (optional) |
| I2C devices | AXP2602 battery gauge, XL9555 I/O expander |
| Storage | TF / SD card through SPI |
| Wireless | 2.4 GHz Wi-Fi and Bluetooth LE provided by ESP32-S3 |
| USB | USB-C, USB CDC and download interface |
| Board power | USB-C and single-cell lithium battery interface |

## Pinout

<!-- Pending verification: add the authoritative pin diagram. -->

### Pin Mapping

#### I/O Expander

| XL9555   | SDA   | SCL   | INT   |
| :------: | :---: | :---: | :---: |
| ESP32-S3 | GPIO3 | GPIO2 | GPIO1 |

#### Fuel Gauge

| AXP2602  | SDA   | SCL   | INT    |
| :------: | :---: | :---: | :----: |
| ESP32-S3 | GPIO3 | GPIO2 | GPIO21 |

The XL9555, AXP2602 and external I2C devices share GPIO3 and GPIO2.

#### E-Paper Display

| EPD      | D0    | D1     | D2    | D3     | D4    | D5     | D6    | D7     | XSTL   | XLE    | XCL    | SPV    | CKV    | EPD_PWR | BST_EN |
| :------: | :---: | :----: | :---: | :----: | :---: | :----: | :---: | :----: | :----: | :----: | :----: | :----: | :----: | :-----: | :----: |
| ESP32-S3 | GPIO6 | GPIO14 | GPIO7 | GPIO12 | GPIO9 | GPIO11 | GPIO8 | GPIO10 | GPIO13 | GPIO15 | GPIO16 | GPIO17 | GPIO18 | GPIO45  | GPIO46 |

GPIO45 controls the panel logic supply. GPIO46 enables the boost converter.

#### TF Card

| TF       | MOSI   | SCK    | MISO   | CS     | Card Detect |
| :------: | :----: | :----: | :----: | :----: | :---------: |
| ESP32-S3 | GPIO38 | GPIO39 | GPIO40 | GPIO47 |             |
| XL9555   |        |        |        |        | P05         |

#### Buttons

| Button   | BOOT  | KEY6    | KEY7  | KEY1  | KEY2  | KEY3  | KEY4  | KEY5  |
| :------: | :---: | :-----: | :---: | :---: | :---: | :---: | :---: | :---: |
| ESP32-S3 | GPIO0 | CHIP_PU | GPIO1 |       |       |       |       |       |
| XL9555   |       |         |       | P00   | P01   | P02   | P03   | P04   |

KEY6 resets the board. KEY7 shares GPIO1 with the XL9555 interrupt. P00 through P05 are XL9555 ports.

## Dimensions

<img src="/products/t5-series/t5-e-paper-basic/index/image/t5-e-paper-basic-3.jpg" alt="T5-E-Paper-Basic dimensions" width=100%>

## Package Contents


> **Pending verification:** No package list is recorded in this repository snapshot.

## Schematic

- [T5-E-Paper-Basic schematic](/products/t5-series/t5-e-paper-basic/index/hardware/T5-e-Paper-Basic.pdf)

## Datasheets

- [E0470A03-AF-S panel datasheet](/datasheet/E0470A03-AF-S_RevA.pdf)
- [E0470A01-AF-CF panel datasheet](/datasheet/E0470A01-AF-CF_A.pdf)
- [AXP2602 design guide](/datasheet/AXP2602_Design_Guide_V1.0.pdf)

## Software Development

- [T5-E-Paper-Basic GitHub repository](https://github.com/Xinyuan-LilyGO/T5-E-Paper-Basic)
- [M5GFX](https://github.com/m5stack/M5GFX)
- [SensorLib](https://github.com/lewisxhe/SensorLib)
- [Precompiled factory firmware](https://github.com/Xinyuan-LilyGO/T5-E-Paper-Basic/tree/master/firmware)

## FAQ

* **Q. What should I check when the display is blank?**<br>
  A. Confirm the EPD cable, USB power, board definition, and panel resolution configuration.

* **Q. What should I do when the display has lines or severe ghosting?**<br>
  A. Power-cycle the board, check the panel cable, and allow the full refresh to finish.

* **Q. Why is the SD card not detected?**<br>
  A. Use a FAT32 card and check MOSI `GPIO38`, SCK `GPIO39`, MISO `GPIO40`, CS `GPIO47`, and XL9555 `P05` card detect.

* **Q. Why does Wi-Fi find no network?**<br>
  A. Use a 2.4 GHz access point. ESP32-S3 does not scan 5 GHz-only networks.

* **Q. Why do the buttons not respond?**<br>
  A. Check I2C on GPIO2/GPIO3 and the XL9555 connections on `P00` to `P04`.

* **Q. What should I do if uploading fails?**<br>
  A. Enter download mode manually and retry with a data-capable USB cable.

## Changelog

<!-- The GitHub repository does not provide release-history entries. -->
| Version | Release Date | Update Description |
| :-----: | :----------: | :----------------: |
| — | — | Pending verification against authoritative product information. |
