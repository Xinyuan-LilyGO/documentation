---
title: T-QT C6
show_source: false
tags: ESP32-C6, Wearable, TFT, IMU, QWIIC
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t-qt-c6" />
<SkuBadge sku="H714" />
<SkuBadge sku="H714-01" />
<SkuBadge sku="H714-02" />
<ImageGallery :columns="3" :images="[
  { src: '/products/other/t-qt-c6/index/image/t-qt-c6-1.jpg', alt: 'T-QT C6 front view' },
  { src: '/products/other/t-qt-c6/index/image/t-qt-c6-2.jpg', alt: 'T-QT C6 physical image' },
  { src: '/products/other/t-qt-c6/index/image/t-qt-c6-pin-en.jpg', alt: 'T-QT C6 pin diagram' }
]" />

## Overview

T-QT C6 is a compact smart wearable development kit based on **ESP32-C6-MINI-1U** (4 MB Flash, 4 MB PSRAM). Features a **0.85-inch GC9107 TFT LCD** (128 × 128), **CST816T** touch, **LSM6DSLTR** 6-axis IMU (V1.1+), **SGM41562** PMU (V1.2) / ETA4662 (V1.0–V1.1), breathing light, QWIIC interface, and battery support. Supports Wi-Fi 6 + BT 5.0. **33 × 24 × 44.5 mm.**

## Quick Start

> See the same-directory [Quick Start Guide](quick-start.md) for detailed steps.

<ProductFirmwareFlasher product-id="t-qt-c6" />

### Example Applications

| Example | PlatformIO/Arduino | ESP-IDF | Description |
| :-----: | :----------------: | :-----: | :---------: |
| [Battery_Voltage](https://github.com/Xinyuan-LilyGO/T-QT-C6) | ✓ | | Battery voltage reading |
| [Breathing_Light](https://github.com/Xinyuan-LilyGO/T-QT-C6) | ✓ | | Breathing light effect |
| [CST816T](https://github.com/Xinyuan-LilyGO/T-QT-C6) | ✓ | | Touch gesture demo |
| [Deep_Sleep](https://github.com/Xinyuan-LilyGO/T-QT-C6) | ✓ | | Deep sleep (172.61 µA) |
| [Light_Sleep](https://github.com/Xinyuan-LilyGO/T-QT-C6) | ✓ | | Light sleep (516.81 µA) |
| [IMU](https://github.com/Xinyuan-LilyGO/T-QT-C6) | ✓ | | 6-axis IMU example |
| [GFX](https://github.com/Xinyuan-LilyGO/T-QT-C6) | ✓ | | Display graphics test |
| [Lvgl_CIT_SGM41562](https://github.com/Xinyuan-LilyGO/T-QT-C6) | ✓ | | Factory test (V1.2) |
| [Lvgl_CIT_ETA4662](https://github.com/Xinyuan-LilyGO/T-QT-C6) | ✓ | | Factory test (V1.0–V1.1) |

### PlatformIO

1. Install [Visual Studio Code](https://code.visualstudio.com/) and [Python](https://www.python.org/)
2. Search for and install the **PlatformIO IDE** extension in VS Code
3. Clone the [T-QT-C6](https://github.com/Xinyuan-LilyGO/T-QT-C6) repository
4. Open `platformio.ini` and under `[platformio]` uncomment the desired environment
5. Click **✓** to compile, click **→** to upload

### Arduino

1. Install [Arduino IDE](https://www.arduino.cc/en/software)
2. Add ESP32 boards URL: `https://espressif.github.io/arduino-esp32/package_esp32_index.json`
3. Copy all directories from the project `libraries` folder to your Arduino libraries folder
4. In **Tools** → **Board**, configure:

| Arduino IDE Setting | Value |
| :-----------------: | :---: |
| Board | **ESP32C6 Dev Module** |
| Upload Speed | 921600 |
| CPU Frequency | 160 MHz |
| Flash Mode | QIO |
| Flash Size | **4MB (32Mb)** |
| Core Debug Level | None |
| Partition Scheme | **Huge APP (3MB No OTA/1MB SPIFFS)** |

5. Click **Upload**

### Development Platforms

1. [PlatformIO](https://platformio.org/)
2. [Arduino IDE](https://www.arduino.cc/en/software)
3. [MicroPython](https://micropython.org/)


## Related Videos

<!-- Pending verification. Add authoritative product information here. -->

## Key Features

- ESP32-C6-MINI-1U, 4 MB Flash, 4 MB PSRAM, Wi-Fi 6 + BT 5.0
- 0.85-inch GC9107 TFT (128 × 128), CST816T capacitive touch
- LSM6DSLTR 6-axis IMU, SGM41562 PMU, breathing light, QWIIC, 33 × 24 × 44.5 mm

## Specifications

| Feature | Specification |
| :------------------------------: | :------------------------------: |
| MCU | ESP32-C6-MINI-1U |
| Flash | 4 MB |
| PSRAM | 4 MB |
| Wi-Fi | 2.4 GHz 802.11 b/g/n (Wi-Fi 6) |
| Bluetooth | Bluetooth 5.0 LE |
| Display | 0.85-inch GC9107 TFT, 128 × 128 (SPI) |
| Touch | CST816T Capacitive (I2C) |
| IMU | LSM6DSLTR 6-axis (V1.1+) |
| Power Management | SGM41562 (V1.2) / ETA4662 (V1.0–V1.1) |
| LED | WS2812B/C Breathing Light |
| USB | 1 × Type-C (USB + OTG) |
| Expansion | QWIIC 4-pin + 2×2×7 IO |
| Buttons | RESET + BOOT |
| Dimensions | 33 × 24 × 44.5 mm |


## Pinout

<img src="/products/other/t-qt-c6/index/image/t-qt-c6-pin-en.jpg" alt="T-QT C6 pin diagram" width=100%>

### Pin Mapping

#### Display

| GC9107   | MOSI   | SCLK   | RST    | BL    | CS     | DC     |
| :------: | :----: | :----: | :----: | :---: | :----: | :----: |
| ESP32-C6 | GPIO15 | GPIO18 | GPIO20 | GPIO2 | GPIO14 | GPIO19 |

#### Touch

| CST816T  | SDA    | SCL    | RST    | INT   |
| :------: | :----: | :----: | :----: | :---: |
| ESP32-C6 | GPIO21 | GPIO22 | GPIO23 | GPIO7 |

The touch controller, charger and IMU on the optional battery backboard share the I2C bus.

#### Battery Measurement

| Battery  | CTRL  | ADC   |
| :------: | :---: | :---: |
| ESP32-C6 | GPIO8 | GPIO6 |

#### Breathing LED

| LED      | DATA  |
| :------: | :---: |
| ESP32-C6 | GPIO9 |

#### IMU (V1.1–V1.2)

| LSM6DSLTR | SDA    | SCL    | INT1  | INT2  | SA0/EN |
| :-------: | :----: | :----: | :---: | :---: | :----: |
| ESP32-C6  | GPIO21 | GPIO22 | GPIO0 | GPIO1 | GPIO3  |

On battery backboard V1.1, GPIO3 selects the I2C address. On V1.2, GPIO3 controls **IMU enable**.

#### Charger (MCU Board V1.0–V1.1)

| ETA4662  | SDA    | SCL    |
| :------: | :----: | :----: |
| ESP32-C6 | GPIO21 | GPIO22 |

#### Charger (MCU Board V1.2)

| SGM41562 | SDA    | SCL    | INT   |
| :------: | :----: | :----: | :---: |
| ESP32-C6 | GPIO21 | GPIO22 | GPIO4 |

## Dimensions

<!-- Pending verification. Add authoritative product information here. -->

## Package Contents

### T-QT C6 (H714)

- 1 × T-Qt-C6
- 1 × power cable (PH1.25)
- 1 × 4-pin double-row 1.27 mm pin header

[![T-QT C6 package contents](/products/other/t-qt-c6/index/image/package-contents-1.jpg)](https://cdn.shopify.com/s/files/1/0617/7190/7253/files/LILYGO-TQT-C6.jpg?v=1734339048)

### T-QT C6 With Ring (H714-01)

This variant includes a 200 mAh battery. See the [official T-QT C6 With Ring package contents image](https://cdn.shopify.com/s/files/1/0617/7190/7253/files/LILYGO-T-QT-C6_2.jpg?v=1761550240).

[![T-QT C6 With Ring package contents](/products/other/t-qt-c6/index/image/package-contents-2.jpg)](https://cdn.shopify.com/s/files/1/0617/7190/7253/files/LILYGO-T-QT-C6_2.jpg?v=1761550240)

## Schematic

* [T-QT-C6 V1.2 MCU schematic](/products/other/t-qt-c6/index/hardware/T-QT-C6_MCU_V1.2.pdf)
* [T-QT-C6 V1.1 battery schematic](/products/other/t-qt-c6/index/hardware/T-QT-C6_Battery_V1.1.pdf)

## Datasheets

* [ESP32-C6-MINI-1U Datasheet](/datasheet/esp32-c6-mini-1_mini-1u_datasheet_en.pdf)
* [SGM41562 Datasheet](/datasheet/SGMICRO-SGM41562XGTR.pdf)
* [LSM6DSL Datasheet](/datasheet/lsm6dsl.pdf)

## Software Development

* [T-QT-C6 GitHub Repository](https://github.com/Xinyuan-LilyGO/T-QT-C6)

### Dependent Libraries

* [Arduino_DriveBus-1.1.16](https://github.com/Xinyuan-LilyGO/T-QT-C6)
* [Arduino_GFX-1.3.7](https://github.com/moononournation/Arduino_GFX)
* [lvgl-8.3.5](https://github.com/lvgl/lvgl)

## FAQ

* **Q. Why does my board keep failing to upload programs?**
  A. Hold **BOOT** and press **RST** once, release RST while still holding BOOT, then start the upload.

* **Q. How to achieve low power operation?**
  A. On V1.2, the official test measured approximately 170 µA in deep sleep and 553 µA in light sleep. V1.0-V1.1 use a different PMU and may differ.

* **Q. Which touch gestures are supported?**
  A. CST816T supports swipe up/down/left/right, single-click, double-click, and long-press.

## Changelog

| Version | Release Date | Update Description |
| :-----: | :----------: | :----------------: |
| T-QT-C6 Battery V1.2 | 2025-08-11 | Modified backplane pins, 2-pin 1.25 mm pitch battery connector |
| T-QT-C6 V1.2 | 2024-06-13 | Changed PMU to SGM41562 |
| T-QT-C6 V1.1 | 2024-03-27 | Added battery backplane support |
| T-QT-C6 V1.0 | 2023-12-20 | Initial version |


## SKU Configuration

The **T-QT C6 With Ring** variant (SKU `H714-01`) includes a 200 mAh battery. See the [T-QT C6 With Ring product listing](https://lilygo.cc/products/t-qt-c6?variant=44907529666741) for details.

## Power Consumption Reference

| Hardware | Mode / Test Firmware | Current |
| :-- | :-- | :-- |
| T-QT-C6 V1.2 | Light sleep | 553 µA |
| T-QT-C6 V1.2 | Deep sleep | 170 µA |

> Measurements were taken at the battery input with the official sleep firmware. See the [T-QT-C6 V1.2 Power Consumption Test Log](https://github.com/Xinyuan-LilyGO/T-QT-C6/blob/main/relevant_test/PowerConsumptionTestLog_%5BT-QT-C6_V1.2%5D_20241122.pdf). Results for V1.0-V1.1 may differ because they use a different PMU.
