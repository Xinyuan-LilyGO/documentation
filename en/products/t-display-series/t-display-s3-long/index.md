---
title: T-Display S3 Long
show_source: false
tags: ESP32-S3, Long Display, AMOLED, IoT, Touch Screen
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t-display-s3-long" />
<SkuBadge sku="H721" />
<ImageGallery :columns="3" :images="[
  { src: '/products/t-display-series/t-display-s3-long/index/image/t-display-s3-long-1.jpg', alt: 'T-Display S3 Long front view' },
  { src: '/products/t-display-series/t-display-s3-long/index/image/t-display-s3-long-2.jpg', alt: 'T-Display S3 Long physical image' },
  { src: '/products/t-display-series/t-display-s3-long/index/image/t-display-s3-long-pin-en.jpg', alt: 'T-Display S3 Long pin diagram' }
]" />

## Overview

T-Display S3 Long is a long-strip display development board based on **ESP32-S3R8** (16 MB Flash, 8 MB OPI PSRAM). Features a **180 × 640 AMOLED** display driven by **AXS15231B** (SPI/QSPI), capacitive touch screen, built-in PMU supporting battery charge/discharge management and OTG output, QWIIC sensor interface, and Type-C USB. Supports Wi-Fi 802.11 b/g/n + Bluetooth 5.0. Suitable for smart home control panels, industrial instrument displays, and information display terminals.

## Quick Start

> See the same-directory [Quick Start Guide](quick-start.md) for detailed steps.

<ProductFirmwareFlasher product-id="t-display-s3-long" />

### Example Applications

| Example | PlatformIO/Arduino | ESP-IDF | Description |
| :-----: | :----------------: | :-----: | :---------: |
| [T-Display-S3-Long](https://github.com/Xinyuan-LilyGO/T-Display-S3-Long) | ✓ | | Display, touch, LVGL, QWIIC examples |

### PlatformIO

1. Install [Visual Studio Code](https://code.visualstudio.com/) and [Python](https://www.python.org/)
2. Search for and install the **PlatformIO IDE** extension in VS Code
3. Open the `T-Display-S3-Long` project folder
4. Open `platformio.ini` and uncomment the desired example in `[platformio]`
5. Click **✓** to compile, connect via USB-C, click **→** to upload

### Arduino

1. Install [Arduino IDE](https://www.arduino.cc/en/software)
2. Install [Arduino ESP32](https://docs.espressif.com/projects/arduino-esp32/en/latest/)
3. Copy all files in `T-Display-S3-Long/lib` to your Arduino library folder
4. In **Tools** → **Board**, configure:

| Arduino IDE Setting | Value |
| :-----------------: | :---: |
| Board | **ESP32S3 Dev Module** |
| Upload Speed | 921600 |
| USB Mode | **Hardware CDC and JTAG** |
| USB CDC On Boot | Enabled |
| CPU Frequency | 240 MHz (WiFi) |
| Flash Mode | **QIO 80 MHz** |
| Flash Size | **16MB (128Mb)** |
| Core Debug Level | None |
| Partition Scheme | **16M Flash (3MB APP/9.9MB FATFS)** |
| PSRAM | **OPI PSRAM** |
| Arduino Runs On | Core 1 |
| Events Run On | Core 1 |

5. Click **Upload**

### Development Platforms

1. [PlatformIO](https://platformio.org/) — Recommended
2. [Arduino IDE](https://www.arduino.cc/en/software)
3. [ESP-IDF](https://www.espressif.com/en/products/sdks/esp-idf)


## Related Videos

<!-- Pending verification. Add authoritative product information here. -->

## Key Features

- ESP32-S3R8 dual-core LX7 @ 240 MHz, Wi-Fi + Bluetooth 5.0
- 180 × 640 AMOLED, AXS15231B driver (SPI/QSPI)
- Capacitive touch screen, QWIIC sensor interface
- Built-in PMU: battery charge/discharge management, OTG output
- Sleep current: 1.1 mA; GPIO wakeup supported

## Specifications

| Feature | Specification |
| :------------------------------: | :------------------------------: |
| MCU | ESP32-S3R8 @ Dual-core LX7, 240 MHz |
| Flash | 16 MB |
| PSRAM | 8 MB (OPI PSRAM) |
| Wi-Fi | 2.4 GHz 802.11 b/g/n |
| Bluetooth | Bluetooth 5.0 LE |
| Display | 180 × 640 AMOLED, AXS15231B |
| Touch | Capacitive, I²C |
| PMU | Built-in (battery + OTG) |
| USB | 1 × Type-C |
| Expansion | QWIIC sensor interface |
| Power (working) | 90–350 mA |
| Power (sleep) | 1.1 mA |

## Pinout

<img src="/products/t-display-series/t-display-s3-long/index/image/t-display-s3-long-pin-en.jpg" alt="T-Display S3 Long pin diagram" width=100%>

### Pin Mapping

#### Display (QSPI)

| AXS15231B | BL    | SCK    | RST    | CS     | D0     | D1     | D2     | D3     |
| :-------: | :---: | :----: | :----: | :----: | :----: | :----: | :----: | :----: |
| ESP32-S3  | GPIO1 | GPIO17 | GPIO16 | GPIO12 | GPIO13 | GPIO18 | GPIO21 | GPIO14 |

#### Battery Voltage

| Battery  | ADC   |
| :------: | :---: |
| ESP32-S3 | GPIO2 |

#### Touch

| Touch    | SDA    | SCL    | INT    | RST   |
| :------: | :----: | :----: | :----: | :---: |
| ESP32-S3 | GPIO15 | GPIO10 | GPIO11 | GPIO2 |

The official `QWIIC_Sensor` example defines both touch reset and battery voltage measurement on GPIO2. Check the pin mode when switching functions.

#### QWIIC (Wire)

| QWIIC    | SDA    | SCL    |
| :------: | :----: | :----: |
| ESP32-S3 | GPIO15 | GPIO10 |

#### QWIIC (Wire1)

| QWIIC    | SDA    | SCL    |
| :------: | :----: | :----: |
| ESP32-S3 | GPIO43 | GPIO44 |

In the example, `Wire` shares the touch controller’s I2C bus. `Wire1` configures I2C on the second connector, labeled TX and RX.

## Dimensions

<!-- Pending verification. Add authoritative product information here. -->

## Package Contents

- 1 × T-Display-S3-long-3.4-V1.0
- 1 × power cable
- 2 × STEMMA QT/Qwiic interface cables [P352]
- 1 × double-row female pin header


![Packaging contents image 1](/products/t-display-series/t-display-s3-long/index/image/package-contents-1.jpg)

![Packaging contents image 2](/products/t-display-series/t-display-s3-long/index/image/package-contents-2.jpg)

## Schematic

* [T-Display S3 Long V1.0 Schematic](/products/t-display-series/t-display-s3-long/index/hardware/T-Display-S3-Long-3.4-V1.0.pdf)
* [T-Display S3 Long schematic with SD slot](/products/t-display-series/t-display-s3-long/index/hardware/T-Display-S3-Long-3.4-with-SD-slot.pdf)

## Datasheets

* [ESP32-S3 Datasheet](/datasheet/esp32-s3_datasheet_en.pdf)

## Software Development

* [T-Display-S3-Long GitHub Repository](https://github.com/Xinyuan-LilyGO/T-Display-S3-Long)

### Dependent Libraries

* [LVGL 8.3.0](https://github.com/lvgl/lvgl) — Note: do not upgrade; forced software rotation enabled
* [XPowersLib](https://github.com/lewisxhe/XPowersLib)
* [Arduino_GFX](https://github.com/moononournation/Arduino_GFX)
* [Adafruit_BusIO](https://github.com/adafruit/Adafruit_BusIO)

## FAQ

* **Q. What to do if the development board cannot flash programs?**
  A. Hold **BOOT**, press **RST**, release RST first, then release BOOT to enter download mode.

* **Q. How to use OTG function?**
  A. Enable via PMU API: `PMU.enableOTG()` / `PMU.disableOTG()`.

* **Q. Battery charging indicator flashing?**
  A. When no battery is connected, the status LED will flash. Use `PMU.disableStatLed()` to turn off the indicator.

## Changelog

| Version | Release Date | Update Description |
| :-----: | :----------: | :----------------: |
| T-Display-S3-Long V1.0 | — | Initial version: 180×640 AMOLED long-strip display |
