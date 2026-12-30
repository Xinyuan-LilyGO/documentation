---
title: T-Circle S3 Battery Expansion Board
show_source: false
tags: T-Circle S3, Battery Expansion
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t-circle-s3?variant=52878808449205" />
<SkuBadge sku="H781" />

<ImageGallery :columns="3" :images="[
  { src: '/products/other/t-circle-s3-battery-expansion-board/index/image/t-circle-s3-battery-expansion-board-1.jpg', alt: 'T-Circle S3 battery expansion board' }
]" />

## Overview

T-Circle S3 Battery Expansion Board is the companion battery expansion base for [T-Circle S3](../t-circle-s3/). It adds a battery mounting and connection position for T-Circle S3. T-Circle S3 Battery Expansion Board is sold as a separate accessory and does not include the T-Circle S3 main board, a SoC, or an MCU.

This expansion board is designed to be used with T-Circle S3. It cannot replace the T-Circle S3 main board and is not an accessory for the T-Circle display driver board.

## Quick Start

1. Power off T-Circle S3 and disconnect USB and any other external power sources.
2. Align T-Circle S3 Battery Expansion Board with T-Circle S3 according to the product construction and official product image. Confirm that the contacts and orientation are aligned before installation.
3. Use a battery that meets the requirements of T-Circle S3 and this expansion board. Check polarity and connector orientation before connecting it.
4. Apply power only after assembly. On first use, verify that T-Circle S3 starts normally and that the battery and connector do not heat abnormally.

Do not power this expansion board by itself. Do not connect or disconnect the expansion board or the battery while powered. Confirm the battery type, capacity, and charging limits from the product version and official documentation before use.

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

<!-- Pending verification. Add authoritative product information here. -->

## Key Features

- Dedicated battery expansion base for T-Circle S3
- Adds a battery mounting and connection position for T-Circle S3
- Separate accessory without a SoC, MCU, or standalone firmware
- Approximately 38 mm outer diameter and 16 mm height, according to the official product image

## Specifications

| Parameter | Value |
| :--: | :-- |
| Compatible host | T-Circle S3 |
| Product type | Battery expansion base / board |
| SoC / MCU | None |
| Battery specification | Refer to the T-Circle S3 and this expansion board documentation |
| Physical size | Approximately 38 mm × 16 mm, according to the official image |

## Pinout

### Interface Description

The expansion board has no onboard controller, so GPIO mapping is not applicable. Use only the dedicated T-Circle S3 connector. Do not connect the expansion board directly to another development board.

## Dimensions

<img src="/products/other/t-circle-s3-battery-expansion-board/index/image/t-circle-s3-battery-expansion-board-1.jpg" alt="T-Circle S3 Battery Expansion Board official dimension image" width=100%>

## Package Contents

The official page does not publish a confirmed package list for this variant. Follow the selected product configuration and the contents of the delivered package.

## Schematic

No standalone schematic for this expansion board is currently published. See the [T-Circle S3 product documentation](../t-circle-s3/) for main-board power and battery information.

## Datasheets

This expansion board has no standalone datasheet in the current references. Follow the official product information for battery safety, capacity, and charging limits.

## Software Development

This expansion board does not require standalone software. Battery status and power management are handled by the T-Circle S3 main board and its firmware. See the [T-Circle S3 GitHub repository](https://github.com/Xinyuan-LilyGO/T-Circle-S3) for software resources.

## FAQ

* **Q. Does the expansion board include the T-Circle S3 main board?**
  A. No. The expansion board is a separately sold battery expansion base. T-Circle S3 must be purchased separately.

* **Q. Can the expansion board be used with T-Circle?**
  A. No. The expansion board is the companion accessory for T-Circle S3. T-Circle is a separate display driver board without a host controller.

* **Q. Can any battery be used with the expansion board?**
  A. No. Confirm the battery specification, polarity, and charging limits for T-Circle S3 and this expansion board before connecting a battery.

## Changelog

| Version | Date | Notes |
| :--: | :--: | :-- |
| — | — | T-Circle S3 battery expansion board |
