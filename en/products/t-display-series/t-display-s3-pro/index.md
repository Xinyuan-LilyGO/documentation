---
title: T-Display S3 Pro
show_source: false
tags: ESP32-S3, IPS, USB OTG, Camera, Capacitive Touch
---

# {{ $frontmatter.title }} <ShopLink href="https://www.lilygo.cc/products/t-display-s3-pro" />
<SkuBadge sku="K239" />
<ImageGallery :columns="3" :images="[
  { src: '/products/t-display-series/t-display-s3-pro/index/image/t-display-s3-pro-1.jpg', alt: 'T-Display S3 Pro front view' },
  { src: '/products/t-display-series/t-display-s3-pro/index/image/t-display-s3 pro-pin.jpg', alt: 'T-Display S3 Pro front pin diagram' },
  { src: '/products/t-display-series/t-display-s3-pro/index/image/t-display-pro-pin-behind.jpg', alt: 'T-Display S3 Pro back pin diagram' }
]" />

## Overview

T-Display S3 Pro is a high-performance development board based on **ESP32-S3R8** (16 MB Flash, 8 MB OPI PSRAM). Features a **2.2-inch ST7789V2 IPS** display (222 × 480), **CST816S** capacitive touch, **SY6970** PMU (1.5 A charging, OTG output), **LTR553** ambient light/proximity sensor, optional **MPU9250/MPU6050** motion sensor, DVP camera expansion connector (OV2640/OV5640), TF card slot, and 2 × STEMMA QT/QWIIC. V1.1 uses a constant-current backlight driver for improved display stability.

## Quick Start

> See the same-directory [Quick Start Guide](quick-start.md) for detailed steps.

<ProductFirmwareFlasher product-id="t-display-s3-pro" />

### Example Applications

| Example | PlatformIO/Arduino | ESP-IDF | Description |
| :-----: | :----------------: | :-----: | :---------: |
| [T-Display-S3-Pro](https://github.com/Xinyuan-LilyGO/T-Display-S3-Pro) | ✓ | | Factory, Arduino_GFX, PMU, USB HID, camera examples |

### PlatformIO

1. Install [Visual Studio Code](https://code.visualstudio.com/) and [Python](https://www.python.org/)
2. Search for and install the **PlatformIO IDE** extension in VS Code
3. Clone: `git clone https://github.com/Xinyuan-LilyGO/T-Display-S3-Pro.git`
4. Open `platformio.ini` and under `[platformio]` uncomment the desired environment
5. Click **✓** to compile, click **→** to upload

### Arduino

1. Install [Arduino IDE](https://www.arduino.cc/en/software)
2. Add ESP32 boards URL: `https://raw.githubusercontent.com/espressif/arduino-esp32/gh-pages/package_esp32_index.json`
3. Copy the project `lib` folder to your Arduino libraries folder
4. In **Tools** → **Board**, configure:

| Arduino IDE Setting | Value |
| :-----------------: | :---: |
| Board | **ESP32S3 Dev Module** |
| Upload Speed | 921600 |
| USB CDC On Boot | Enabled |
| USB DFU On Boot | Disabled |
| CPU Frequency | 240 MHz (WiFi) |
| Flash Mode | **QIO 80 MHz** |
| Flash Size | **16MB (128Mb)** |
| Partition Scheme | **16M Flash (3MB APP/9.9MB FATFS)** |
| PSRAM | **OPI PSRAM** |

5. Click **Upload**

### Development Platforms

1. [PlatformIO](https://platformio.org/)
2. [Arduino IDE](https://www.arduino.cc/en/software)
3. [ESP-IDF](https://www.espressif.com/en/products/sdks/esp-idf)


## Related Videos

- [Introducing T-Display S3 Pro](https://www.youtube.com/watch?v=fWUdUAEcNBw)

## Key Features

- ESP32-S3R8 dual-core LX7 @ 240 MHz, 16 MB Flash, 8 MB OPI PSRAM
- 2.2-inch ST7789V2 IPS (222 × 480), CST816S capacitive touch
- SY6970 PMU (1.5 A charging, power path, OTG 5 V/500 mA output)
- LTR553 ambient light/proximity sensor, optional MPU9250/MPU6050 IMU
- DVP camera connector (OV2640/OV5640), TF card, 2 × STEMMA QT/QWIIC
- 2 × 13-pin dual-row expansion header
- 56.5 × 56.5 × 9.6 mm, 4 × 2 mm mounting holes

## Specifications

| Feature | Specification |
| :------------------------------: | :------------------------------: |
| MCU | ESP32-S3R8 @ Dual-core LX7, 240 MHz |
| Flash | 16 MB |
| PSRAM | 8 MB (OPI PSRAM) |
| Wi-Fi | 2.4 GHz 802.11 b/g/n |
| Bluetooth | Bluetooth 5.0 LE |
| Display | 2.2-inch ST7789V2 IPS, 222 × 480 |
| Touch | CST816S capacitive, I²C (0x15) |
| PMU | SY6970 (1.5 A charge, OTG) |
| Light Sensor | LTR553 (I²C 0x23) |
| Motion Sensor | MPU9250/MPU6050 (optional) |
| Camera | DVP (OV2640/OV5640 compatible) |
| Storage | TF card slot (SPI) |
| USB | 1 × Type-C (OTG capable) |
| Expansion | 2 × STEMMA QT/QWIIC + 2×13 dual-row header |
| Mounting Holes | 4 × 2 mm |
| Dimensions | 56.5 × 56.5 × 9.6 mm |


## Pinout

<img src="/products/t-display-series/t-display-s3-pro/index/image/t-display-s3 pro-pin.jpg" alt="T-Display S3 Pro front pin diagram" width=100%>

<img src="/products/t-display-series/t-display-s3-pro/index/image/t-display-pro-pin-behind.jpg" alt="T-Display S3 Pro back pin diagram" width=100%>

### Pin Mapping

#### TF Card

| TF       | MISO  | MOSI   | SCLK   | CS     |
| :------: | :---: | :----: | :----: | :----: |
| ESP32-S3 | GPIO8 | GPIO17 | GPIO18 | GPIO14 |

#### Display

| ST7796U  | BL     | DC    | RST    | CS     | MISO  | MOSI   | SCLK   |
| :------: | :----: | :---: | :----: | :----: | :---: | :----: | :----: |
| ESP32-S3 | GPIO48 | GPIO9 | GPIO47 | GPIO39 | GPIO8 | GPIO17 | GPIO18 |

The display and TF card share the SPI bus. The front pin diagram labels LCD CS as GPIO6. The schematic and official `utilities.h` assign it to GPIO39.

#### Ambient Light Sensor

| LTR553   | SDA   | SCL   |
| :------: | :---: | :---: |
| ESP32-S3 | GPIO5 | GPIO6 |

#### Power Management

| SY6970   | SDA   | SCL   | INT    |
| :------: | :---: | :---: | :----: |
| ESP32-S3 | GPIO5 | GPIO6 | GPIO21 |

#### Touch

| CST226SE | SDA   | SCL   | RST    | INT    |
| :------: | :---: | :---: | :----: | :----: |
| ESP32-S3 | GPIO5 | GPIO6 | GPIO13 | GPIO21 |

In the schematic, the touch controller and SY6970 share the I2C bus and interrupt line. The front diagram instead lists touch SCLK (GPIO8), MISO (GPIO17), MOSI (GPIO18), RST (GPIO2), and IRQ (GPIO9). Check the interface for your board revision.

#### Buttons

| Button   | BOOT  | User1  | User2  |
| :------: | :---: | :----: | :----: |
| ESP32-S3 | GPIO0 | GPIO12 | GPIO16 |

#### Green LED

| LED      | Green  |
| :------: | :----: |
| ESP32-S3 | GPIO38 |

## Dimensions

<!-- Pending verification. Add authoritative product information here. -->

## Package Contents


> **Pending verification:** No package list is recorded in this repository snapshot.

## Schematic

* [T-Display-S3-Pro Schematic](/products/t-display-series/t-display-s3-pro/index/hardware/T-Display-Pro.pdf)
* [Back cover preview](/products/t-display-series/t-display-s3-pro/index/image/BackCover.jpg)
* <a href="/products/t-display-series/t-display-s3-pro/index/model/K231-camera-back-v6.f3d" download>Camera back cover v6 (Fusion 360)</a>
* <a href="/products/t-display-series/t-display-s3-pro/index/model/K231-lens-mount-v3.f3d" download>Lens mount v3 (Fusion 360)</a>

## Datasheets

* [ESP32-S3 Datasheet](/datasheet/esp32-s3_datasheet_en.pdf)

## Software Development

* [T-Display-S3-Pro GitHub Repository](https://github.com/Xinyuan-LilyGO/T-Display-S3-Pro)

### Dependent Libraries

* [Arduino_GFX](https://github.com/moononournation/Arduino_GFX)
* [XPowersLib](https://github.com/lewisxhe/XPowersLib)
* [SensorLib](https://github.com/lewisxhe/SensorLib)
* [TouchLib](https://github.com/mmMicky/TouchLib)
* [lvgl](https://github.com/lvgl/lvgl)
* [JPEGDEC](https://github.com/bitbank2/JPEGDEC)
* [ESP32-audioI2S](https://github.com/schreibfaul1/ESP32-audioI2S)

## FAQ

* **Q. Why does my board keep failing to upload?**
  A. Hold **BOOT**, press **RST** once, release RST while still holding BOOT, then start the upload.

* **Q. How do I distinguish V1.0 from V1.1?**
  A. Look for "V1.1" printed near the USB-C port. V1.1 uses a constant-current backlight driver — use the corresponding example.

* **Q. When no battery is connected, the device reboots repeatedly?**
  A. Without a battery, disable charging: `PMU.disableCharge()`. See the `PMU_Example` for reference.

* **Q. The screen stays black or backlight is abnormal?**
  A. Check that backlight configuration matches your board version (V1.0: PWM, V1.1: constant-current).

## Changelog

| Version | Release Date | Update Description |
| :-----: | :----------: | :----------------: |
| T-Display-S3-Pro V1.0 | 2023-08-01 | Initial version, PWM backlight |
| T-Display-S3-Pro V1.1 | 2023-11-01 | Upgraded to constant-current backlight driver |


## Electrical Parameters

| Feature | Details |
| :-- | :-- |
| USB-C Input Voltage | 3.9 V - 6 V |
| USB-C Output Voltage | 4.55 V - 5.55 V |
| USB-C Output Current | 0.5 A - 1 A |
| Charge Current | 0 - 5056 mA (programmable) |
| Battery Voltage | 3840 - 4608 mV (programmable) |
| Battery Capacity | 3800 mV / 470 mAh |
| Battery Connector | ACHL connector 1.2 mm |
| Charge Temperature | 0 - 60°C |

> Recommended charging current: **< 200 mA**. The charging current should not exceed half of the battery capacity. When no battery is connected, disable charging to keep power stable.
