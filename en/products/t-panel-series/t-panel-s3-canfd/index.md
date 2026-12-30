---
title: T-Panel S3 CANFD
show_source: false
tags: ESP32-S3, ESP32-H2, CAN FD, Touch Screen, HMI
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t-panel-s3?variant=44273605509301" />
<SkuBadge sku="H720" />

<ImageGallery :columns="3" :images="[
  { src: '/products/t-panel-series/t-panel-s3-canfd/index/image/t-panel-s3-canfd-1.jpg', alt: 'T-Panel S3 CANFD' }
]" />

## Overview

T-Panel S3 CANFD is the independent CAN FD hardware version in the T-Panel S3 family. It uses an ESP32-S3 application MCU and an ESP32-H2 wireless coprocessor, with a 4.0-inch 480 × 480 IPS touch display, MicroSD, XL9535 IO expansion, and a CAN FD interface. H720 has a different field-bus configuration from the RS485 H719 version and the simplified H702 version. Use the documentation for the purchased SKU.

## Quick Start

<ProductFirmwareFlasher />

### Hardware Assembly

<!-- Pending verification. Add the CAN FD module assembly steps. -->

### Example Applications

<!-- Pending verification: add authoritative examples or mark this platform not applicable. -->

### PlatformIO

<!-- Pending verification: add the PlatformIO configuration or mark this platform not applicable. -->

### Arduino

<!-- Pending verification. Add the Arduino configuration. -->

### Development Platforms

<!-- Pending verification: list supported development platforms or mark them not applicable. -->

### ESP-IDF

Clone [T-Panel](https://github.com/Xinyuan-LilyGO/T-Panel) and select a CAN FD example under `project/`.

## Related Videos

<!-- Pending verification. Add authoritative product videos here. -->

## Key Features

- ESP32-S3 + ESP32-H2 dual-MCU design
- 4.0-inch 480 × 480 IPS touch display
- XL9535 16-bit IO expansion and MicroSD
- CAN FD field-bus interface
- Wi-Fi, Bluetooth LE, Thread, and Zigbee
- 7–24 V input with Arduino, PlatformIO, and ESP-IDF support

## Specifications

| Feature | Specification |
| :-- | :-- |
| Application MCU | ESP32-S3, 16 MB Flash, 8 MB PSRAM |
| Wireless coprocessor | ESP32-H2-MINI-1, 4 MB Flash |
| Display | 4.0-inch 480 × 480 IPS, ST7701S |
| Touch | CST3240, I2C |
| Field bus | CAN FD |
| IO expansion | XL9535, 16-bit, I2C |
| Input voltage | 7–24 V |

## Pinout

### Pin Mapping

> **Pending verification:** This repository has no authoritative H720 CAN FD pinout image or GPIO mapping. No inferred values are recorded.

## Dimensions

<!-- Pending verification. Add the H720 dimensions. -->

## Package Contents

- 1 × T-Panel S3 CANFD
- Antenna and CAN FD accessories depend on the current store SKU

## Schematic

- [T-Panel V1.2 schematic with the CAN module](/products/t-panel-series/t-panel-s3/index/hardware/T-Panel_V1.2.pdf)

## Datasheets

- [ST7701S display controller](/datasheet/ST7701S_SPEC_V1.4.pdf)
- [CST3240 touch controller](/datasheet/HYNITRON-CST3240_V1.0.pdf)
- [XL9535 IO expander](/datasheet/XL9535.pdf)
- [ESP32-H2-MINI-1](/datasheet/esp32-h2-mini-1_mini-1u_datasheet_en.pdf)

## Software Development

- [T-Panel GitHub repository](https://github.com/Xinyuan-LilyGO/T-Panel)

### Dependencies

Use the project configuration and library directory in the repository as the reference.

## FAQ

* **Q. Can H720 use the H719 RS485 configuration?**<br>
  A. Do not apply it directly. H720 uses CAN FD hardware and should use the CAN FD examples from the repository.

## Changelog

| Version | Release Date | Update Description |
| :-- | :-- | :-- |
| H720 | — | Independent T-Panel S3 CAN FD sales version |
