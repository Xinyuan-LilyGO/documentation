---
title: T-Circle
show_source: false
tags: T-Circle, LCD, Touch, SPI, I2C
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t-circle-s3?variant=44912874062005" />
<SkuBadge sku="H735" />

<ImageGallery :columns="3" :images="[
  { src: '/products/other/t-circle/index/image/t-circle-1.jpg', alt: 'T-Circle front view' },
  { src: '/products/other/t-circle/index/image/t-circle-2.jpg', alt: 'T-Circle physical image' },
  { src: '/products/other/t-circle/index/image/t-circle-en.jpg', alt: 'T-Circle pin diagram' }
]" />

## Overview

LILYGO T-Circle is a circular display driver board without a SoC or MCU. It cannot run firmware by itself. The board carries a 0.75-inch GC9D01N TFT LCD and a CST816D capacitive touch controller, and connects to an external ESP32 or other MCU through its 12-pin connector. The external host provides power and handles the SPI display and I2C touch communications.

T-Circle and [T-Circle S3](../t-circle-s3/) are separate products. T-Circle S3 includes an ESP32-S3 and can be programmed directly. T-Circle requires a separate host board.

> **Important:** T-Circle does not include an ESP32, USB interface, Flash, PSRAM, Wi-Fi, or Bluetooth. Do not follow the upload procedure for the MCU-equipped version on this board.

## Quick Start

> See the same-directory [Quick Start Guide](quick-start.md) for detailed steps.


1. Prepare an external ESP32 or another MCU with 3.3 V logic levels.
2. With all power removed, connect the T-Circle 12-pin connector to the external host according to the pin table below. The display uses SPI and the touch controller uses I2C.
3. Provide 3V3 and GND to T-Circle, and share ground with the external host. Control the display backlight through `BL_EN`.
4. Use a GC9D01N display driver and CST816D touch driver in the host project. The [T-Circle GitHub repository](https://github.com/Xinyuan-LILYGO/T-Circle) contains a test project that can be adapted to the selected host.

T-Circle has no Arduino board profile or USB upload path of its own. When using an ESP32, complete the build, power, and upload setup for the external ESP32 board.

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

- No SoC or MCU. An external ESP32 or other MCU is required
- 0.75-inch GC9D01N TFT LCD circular display, 160 × 160 resolution, 262K colors
- CST816D capacitive touch controller over I2C
- 12-pin external connector for power, SPI display, and I2C touch signals
- 2 × M1.6 mounting holes

## Specifications

| Parameter | Value |
| :--: | :-- |
| SoC / MCU | None. External host required |
| Display | 0.75-inch GC9D01N TFT LCD |
| Resolution | 160 × 160 |
| Colors | 262K |
| Touch | CST816D capacitive touch, I2C |
| Display interface | 4-wire SPI |
| Connector | 12-pin |
| Logic voltage | 3V3 |
| Mounting holes | 2 × M1.6 |
| Dimensions | 27.5 × 10 mm |

## Pinout
<img src="/products/other/t-circle/index/image/t-circle-en.jpg" alt="T-Circle pin diagram" width=100%>

### Interface Description


| Pin | Signal | Notes |
| :--: | :--: | :-- |
| 1 | 3V3 | 3.3 V power input |
| 2 | GND | Ground |
| 3 | RS | LCD data/command select (DC) |
| 4 | MOSI | LCD SPI data |
| 5 | SCK | LCD SPI clock |
| 6 | CS | LCD chip select |
| 7 | BL_EN | LCD backlight enable |
| 8 | GND | Ground |
| 9 | INT | Touch interrupt |
| 10 | SDA | Touch I2C data |
| 11 | SCL | Touch I2C clock |
| 12 | RST | Reset signal |

> GPIO numbers are determined by the selected external host. Assign suitable GPIOs for SPI, I2C, backlight, and reset in the host project, and verify logic-level compatibility.

## Dimensions

<img src="/products/other/t-circle/index/image/t-circle-dimensions.jpg" alt="T-Circle dimensions" width=100%>

## Package Contents

![Packaging contents image 1](/products/other/t-circle/index/image/package-contents-1.jpg)

![Packaging contents image 2](/products/other/t-circle/index/image/package-contents-2.jpg)

## Schematic

- [T-Circle V1.0 schematic](/products/other/t-circle/index/hardware/T-Circle-V1.0.pdf)

## Datasheets

- [GC9D01N datasheet](/datasheet/GC9D01N.pdf)
- [CST816D datasheet](/datasheet/CST816D_Datasheet_V1.0.pdf)
- [CST78XX driver debugging guide V2.3 (includes CST816D)](/datasheet/CST78XX_Driver_Guide_V2.3.pdf)
- [CST816D driver for the 8910E platform (ZIP)](/products/other/t-circle/index/firmware/CST816D_8910E_Driver.zip)

## Software Development

- [T-Circle GitHub repository](https://github.com/Xinyuan-LilyGO/T-Circle)

The repository examples are for testing with an external host. Adjust the SPI, I2C, backlight, and reset GPIOs for the selected ESP32 or MCU. T-Circle has no standalone firmware.

## FAQ

* **Q. Does T-Circle include an ESP32?**
  A. No. T-Circle contains the display, touch, and interface circuitry only. It requires an external ESP32 or other MCU.

* **Q. Which host boards can be used with T-Circle?**
  A. An ESP32 or other MCU with 3.3 V SPI and I2C can be used. GPIO assignments are defined by the external host.

* **Q. What is the difference between T-Circle and T-Circle S3?**
  A. T-Circle is a display driver board without a host controller. T-Circle S3 is a complete development board with an integrated ESP32-S3. They are separate products and must be used separately.

## Changelog

| Version | Date | Notes |
| :--: | :--: | :-- |
| T-Circle V1.0 | 2021-03-14 | Initial release |
