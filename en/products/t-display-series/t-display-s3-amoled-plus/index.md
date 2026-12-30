---
title: T-Display S3 AMOLED Plus
show_source: false
tags: ESP32-S3, AMOLED, LoRa, Power Management
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t-display-s3-amoled-plus" />
<SkuBadge sku="H754" />
<ImageGallery :columns="3" :images="[
  { src: '/products/t-display-series/t-display-s3-amoled-plus/index/image/t-display-s3-amoled-plus-1.jpg', alt: 'T-Display S3 AMOLED Plus front view' },
  { src: '/products/t-display-series/t-display-s3-amoled-plus/index/image/t-display-s3-amoled-plus-2.jpg', alt: 'T-Display S3 AMOLED Plus physical image' },
  { src: '/products/t-display-series/t-display-s3-amoled-plus/index/image/t-display-s3-amoled-plus-3.jpg', alt: 'T-Display S3 AMOLED Plus pin diagram' }
]" />

## Overview

T-Display S3 AMOLED Plus is a highly integrated development board based on **ESP32-S3R8** (16 MB Flash, 8 MB PSRAM). Equipped with a **1.91-inch RM67162 IPS AMOLED** (SPI/QSPI), **LoRa** module (433/868/915 MHz), **AXPM65611 + BQ25896** power management, **PCF85063ATL** RTC, TF card, and 2 × STEMMA QT/QWIIC interfaces. Suitable for smart wearables, IoT terminals, and scenarios requiring display interaction with long-range wireless communication, in a compact 60 × 32 × 12 mm form factor.

## Quick Start

> See the same-directory [Quick Start Guide](quick-start.md) for detailed steps.

<ProductFirmwareFlasher product-id="t-display-s3-amoled-plus" />

### Example Applications

| Example | PlatformIO/Arduino | ESP-IDF | Description |
| :-----: | :----------------: | :-----: | :---------: |
| [LilyGo-AMOLED-Series](https://github.com/Xinyuan-LilyGO/LilyGo-AMOLED-Series) | ✓ | | Factory and display examples |

### PlatformIO

1. Install [Visual Studio Code](https://code.visualstudio.com/) and [Python](https://www.python.org/)
2. Search for and install the **PlatformIO IDE** extension in VS Code
3. Open the `LilyGo-AMOLED-Series` project folder
4. Open `platformio.ini` and select your example
5. Click **✓** to compile, connect via USB-C, click **→** to upload

### Arduino

1. Install [Arduino IDE](https://www.arduino.cc/en/software)
2. Install [Arduino ESP32](https://docs.espressif.com/projects/arduino-esp32/en/latest/)
3. In **Tools** → **Board**, configure:

| Arduino IDE Setting | Value |
| :-----------------: | :---: |
| Board | **ESP32S3 Dev Module** |
| Upload Speed | 921600 |
| USB Mode | **Hardware CDC and JTAG** |
| USB CDC On Boot | Enabled |
| USB Firmware MSC On Boot | Disabled |
| USB DFU On Boot | Disabled |
| CPU Frequency | 240 MHz (WiFi) |
| Flash Mode | **QIO 80 MHz** |
| Flash Size | **16MB (128Mb)** |
| Core Debug Level | None |
| Partition Scheme | **16M Flash (3MB APP/9.9MB FATFS)** |
| PSRAM | **OPI PSRAM** |
| Arduino Runs On | Core 1 |
| Events Run On | Core 1 |

4. Click **Upload**

### Development Platforms

1. [Arduino IDE](https://www.arduino.cc/en/software)
2. [PlatformIO](https://platformio.org/)
3. [MicroPython](https://micropython.org/)


## Related Videos

<!-- Pending verification. Add authoritative product information here. -->

## Key Features

- ESP32-S3R8 dual-core LX7 @ 240 MHz, Wi-Fi + Bluetooth 5.0
- 1.91-inch RM67162 IPS AMOLED, SPI/QSPI
- LoRa module (433/868/915 MHz)
- AXPM65611 + BQ25896 power management, PCF85063ATL RTC
- TF card, STEMMA QT/QWIIC, 2×13 dual-row expansion header
- 60 × 32 × 12 mm, 4 × 2 mm positioning holes

## Specifications

| Feature | Specification |
| :------------------------------: | :------------------------------: |
| MCU | ESP32-S3R8 @ Dual-core LX7, 240 MHz |
| Flash | 16 MB |
| PSRAM | 8 MB (Octal SPI) |
| Wi-Fi | 2.4 GHz 802.11 b/g/n |
| Bluetooth | Bluetooth 5.0 LE |
| LoRa | 433/868/915 MHz |
| Display | 1.91-inch RM67162 IPS AMOLED |
| Touch | Capacitive |
| Power Management | AXPM65611 + BQ25896 |
| RTC | PCF85063ATL |
| Storage | TF card slot |
| USB | 1 × Type-C (USB + OTG) |
| Expansion | 2 × STEMMA QT/QWIIC + 2×13 dual-row header |
| Mounting Holes | 4 × 2 mm |
| Dimensions | 60 × 32 × 12 mm |


## Pinout

<img src="/products/t-display-series/t-display-s3-amoled-plus/index/image/t-display-s3-amoled-plus-3.jpg" alt="T-Display AMOLED Plus pin diagram" width=100%>

### Pin Mapping

#### AMOLED Display

| RM67162  | CS    | SCK    | MOSI   | RST    | EN     | DC    | TE    |
| :------: | :---: | :----: | :----: | :----: | :----: | :---: | :---: |
| ESP32-S3 | GPIO6 | GPIO47 | GPIO18 | GPIO17 | GPIO38 | GPIO7 | GPIO9 |

#### Touch

| Touch    | SDA   | SCL   | IRQ    |
| :------: | :---: | :---: | :----: |
| ESP32-S3 | GPIO3 | GPIO2 | GPIO21 |

#### RTC

| PCF85063ATL | SDA   | SCL   | INT    |
| :---------: | :---: | :---: | :----: |
| ESP32-S3    | GPIO3 | GPIO2 | GPIO15 |

#### SD Card

| SD       | MISO   | MOSI   | SCK    | CS     |
| :------: | :----: | :----: | :----: | :----: |
| ESP32-S3 | GPIO13 | GPIO12 | GPIO14 | GPIO11 |

#### Power Management

| AXPM65611 | SDA   | SCL   | IRQ   |
| :-------: | :---: | :---: | :---: |
| ESP32-S3  | GPIO3 | GPIO2 | GPIO1 |

#### QWIIC (I2C)

| QWIIC    | SDA   | SCL   |
| :------: | :---: | :---: |
| ESP32-S3 | GPIO3 | GPIO2 |

The touch controller, RTC, power management IC, and QWIIC connector share the I2C bus on GPIO3 (SDA) and GPIO2 (SCL).

#### QWIIC (UART)

| QWIIC    | TX     | RX     |
| :------: | :----: | :----: |
| ESP32-S3 | GPIO43 | GPIO44 |

#### Battery Voltage

| Battery  | ADC   |
| :------: | :---: |
| ESP32-S3 | GPIO4 |

## Dimensions

<!-- Pending verification. Add authoritative product information here. -->

## Package Contents


![Packaging contents image 1](/products/t-display-series/t-display-s3-amoled-plus/index/image/package-contents-1.jpg)


## Schematic

* [T-Display S3 AMOLED Plus Schematic](/products/t-display-series/t-display-s3-amoled-plus/index/hardware/T-Display-S3-AMOLED-Plus.pdf)

## Datasheets

* [ESP32-S3 Datasheet](/datasheet/esp32-s3_datasheet_en.pdf)

## Software Development

* [LilyGo-AMOLED-Series GitHub Repository](https://github.com/Xinyuan-LilyGO/LilyGo-AMOLED-Series)

### Dependent Libraries

* [lvgl-8.3.9](https://github.com/lvgl/lvgl)
* [Arduino_GFX](https://github.com/moononournation/Arduino_GFX)
* [XPowersLib](https://github.com/lewisxhe/XPowersLib)
* [SensorLib](https://github.com/lewisxhe/SensorsLib)
* [AceButton](https://github.com/bxparks/AceButton)

## FAQ

* **Q. Why does my board keep failing to upload programs?**
  A. Hold down the **BOOT** button, then press **RST** once, then click Upload.

* **Q. Which frequency bands does the LoRa module support?**
  A. Supports 433 MHz, 868 MHz, and 915 MHz. Select the appropriate band per regional regulations.

* **Q. How to use the power management functions?**
  A. Use the XPowersLib library to control the AXPM65611 and BQ25896 chips for low-power operation and battery management.

## Changelog

| Version | Release Date | Update Description |
| :-----: | :----------: | :----------------: |
| T-Display-S3-AMOLED-Plus V1.0 | 2024-01-01 | Initial version |


## Power Consumption Reference

| Operating Condition | Current | Wake-Up Source |
| :-- | :-- | :-- |
| CPU at 240 MHz, Wi-Fi on | 90-230+ mA | - |
| Sleep | About 230-700 µA (dynamic) | External GPIO0 |

> Values published in the [official LilyGo AMOLED Series repository](https://github.com/Xinyuan-LilyGO/LilyGo-AMOLED-Series#current-consumption). Actual current depends on display brightness, wireless activity, enabled peripherals, and firmware.
