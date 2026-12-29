---
title: T-Display C5
show_source: false
tags: ESP32-C5, Display, Touch, Wi-Fi 6, BLE, LVGL
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t-display-c5" />
<SkuBadge sku="H815" />

<ImageGallery :columns="3" :images="[
  { src: '/products/t-display-series/t-display-c5/index/image/t-display-c5-1.jpg', alt: 'T-Display C5 front' },
  { src: '/products/t-display-series/t-display-c5/index/image/t-display-c5-2.jpg', alt: 'T-Display C5 back' },
  { src: '/products/t-display-series/t-display-c5/index/image/t-display-c5-3.jpg', alt: 'T-Display C5' },
  { src: '/products/t-display-series/t-display-c5/index/image/t-display-c5-info.jpg', alt: 'T-Display C5 info' },
]" />

## Overview

T-Display C5 is a compact development board based on the **ESP32-C5** (RISC-V 32-bit @ 240 MHz), featuring a 1.9" ST7789 IPS LCD touchscreen, AXP2602 power management IC, and CST816S capacitive touch controller. It supports dual-band **Wi-Fi 6** (2.4 GHz + 5 GHz) and **Bluetooth 5 LE**, with 16 MB Flash and 8 MB PSRAM. Compatible with Arduino IDE and ESP-IDF, with LVGL v9.2.0 included.

## Quick Start

> See the same-directory [Quick Start Guide](quick-start.md) for detailed steps.


### Hardware Assembly

<!-- Soldering headers, connecting battery, etc. -->

### Example Applications

<!-- Pending verification: add authoritative examples or mark this platform not applicable. -->

### PlatformIO

1. Install [Visual Studio Code](https://code.visualstudio.com/) and [Python](https://www.python.org/)
2. Install the **PlatformIO IDE** extension in VS Code
3. Clone [T-Display-C5](https://github.com/Xinyuan-LilyGO/T-Display-C5) repository
4. Open `platformio.ini` and select the desired example
5. Click **✓** to build, click **→** to upload

### Arduino

1. Install [Arduino IDE](https://www.arduino.cc/en/software)
2. Add ESP32 boards URL: `https://raw.githubusercontent.com/espressif/arduino-esp32/gh-pages/package_esp32_index.json`
3. Install **esp32** board package (v3.x / v5.3+)
4. Select **ESP32C5 Dev Module** as the board
5. Click **Upload**

### Development Platforms

<!-- Pending verification: list supported development platforms or mark them not applicable. -->

### ESP-IDF

Requires ESP-IDF >= v5.3. Clone the repository and open with VS Code + ESP-IDF extension.

## Related Videos

- [T-Display C5 development board demo](https://www.youtube.com/watch?v=Dgyz2YyweCA)

## Key Features

- ESP32-C5 RISC-V 32-bit @ 240 MHz with ULP low-power core
- Dual-band Wi-Fi 6 (2.4 GHz + 5 GHz, 802.11ax/b/g/n) + Bluetooth 5 LE
- 1.9" ST7789 IPS LCD, 170 × 320 resolution, RGB565
- CST816S capacitive touch controller (I2C)
- AXP2602 low-power battery management IC
- 16 MB Quad QIO Flash + 8 MB Quad QIO PSRAM
- USB Type-C (USB-Serial-JTAG)
- LVGL v9.2.0 included

## Specifications

| Parameter | Value |
| :-------: | :---: |
| SOC | ESP32-C5, RISC-V 32-bit @ 240 MHz |
| Flash | 16 MB Quad QIO |
| PSRAM | 8 MB Quad QIO |
| Display | 1.9" ST7789 IPS LCD |
| Resolution | 170 × 320, RGB565 |
| Display Interface | 4-wire SPI, 3.3 V |
| Touch | CST816S capacitive, I2C |
| Wi-Fi | 802.11ax/b/g/n, 2.4 GHz + 5 GHz (Wi-Fi 6) |
| Bluetooth | BLE 5 |
| Power Management | AXP2602 |
| USB | Type-C, USB-Serial-JTAG, 5 V / 500 mA |
| Dimensions | 62 × 26 × 10 mm |

## Pinout
<img src="/products/t-display-series/t-display-c5/index/image/t-display-c5-pinout.jpg" alt="T-Display C5 pin diagram" width=100%>




### Pin Mapping


#### Display (ST7789)


| ST7789 | CS     | SCK    | MOSI   | DC     | RST    | BL     |
| :----: | :----: | :----: | :----: | :----: | :----: | :----: |
| ESP32-C5 | GPIO26 | GPIO7  | GPIO9  | GPIO8  | GPIO23 | GPIO25 |

#### Touch (CST816S)

| CST816S | SDA    | SCL    | INT    | RST    |
| :-----: | :----: | :----: | :----: | :----: |
| ESP32-C5 | GPIO2  | GPIO3  | GPIO27 | GPIO24 |

#### Power Management (AXP2602)

| AXP2602 | SDA    | SCL    | INT    |
| :-----: | :----: | :----: | :----: |
| ESP32-C5 | GPIO2  | GPIO3  | GPIO10 |

#### Buttons


| Buttons | User Button | Boot |
| :------: | :----: | :----: |
| ESP32-C5 | GPIO0 | GPIO28 |
## Dimensions

<img src="/products/t-display-series/t-display-c5/index/image/t-display-c5-dimensions.jpg" alt="T-Display C5 dimensions" width="100%" />

## Package Contents


> **Pending verification:** No package list is recorded in this repository snapshot.

## Schematic

* [T-Display C5 Schematic](/products/t-display-series/t-display-c5/index/hardware/T-Display-C5_20260519.pdf)

## Datasheets

* [ESP32-C5-WROOM-1 Datasheet](/datasheet/ESP32-C5-WROOM-1.pdf)
* [AXP2602 Datasheet](/datasheet/AXP2602_Datasheet_V1.0_cn%20%281%29.pdf)

## Software Development

* [T-Display-C5 GitHub Repository](https://github.com/Xinyuan-LilyGO/T-Display-C5)

### Bundled Libraries

* [AXP2602](https://github.com/Xinyuan-LilyGO/T-Display-C5/tree/master/lib/AXP2602)
* [CST816S](https://github.com/Xinyuan-LilyGO/T-Display-C5/tree/master/lib/CST816S)
* [LVGL v9.2.0](https://github.com/lvgl/lvgl)

## FAQ

## Changelog

| Version | Date | Notes |
| :-----: | :--: | :---- |
| V1.0 | — | Initial release |
