---
title: T-Display S3 AMOLED 1.43
show_source: false
tags: ESP32-S3, AMOLED, Display, Touch
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t-display-s3-amoled-1-64?variant=44507650556085" />
<SkuBadge sku="H741" />
<ImageGallery :columns="3" :images="[
  { src: '/products/t-display-series/t-display-s3-amoled-1.43/index/image/t-display-s3-amoled-1.43-1.jpg', alt: 'T-Display S3 AMOLED 1.43 front view' },
  { src: '/products/t-display-series/t-display-s3-amoled-1.43/index/image/t-display-s3-amoled-1.43-2.jpg', alt: 'T-Display S3 AMOLED 1.43 physical image' },
  { src: '/products/t-display-series/t-display-s3-amoled-1.43/index/image/t-display-s3-amoled-1.43-en.jpg', alt: 'T-Display S3 AMOLED 1.43 pin diagram' }
]" />

## Overview

T-Display S3 AMOLED 1.43 is a smart display development board based on **ESP32-S3R8** (16 MB Flash, 8 MB PSRAM). Equipped with a **1.43-inch SH8601 AMOLED** circular display (466 × 466, QSPI), **FT3168** capacitive touch, **SY6970** PMU, **PCF8563** RTC, TF card slot, and STEMMA QT/QWIIC interface. Supports battery voltage detection (ADC GPIO4) and 5 V/500 mA USB charging. Suitable for smart wearables, embedded GUI, and IoT terminals in a compact 45 × 45 × 11 mm form factor.

> The output waveform of the SY6970 PMU will be very unstable when powered by 5V without a battery. Connect a battery for use, or use software to disable the battery channel.

## Quick Start

> See the same-directory [Quick Start Guide](quick-start.md) for detailed steps.


### Example Applications

| Example | PlatformIO/Arduino | ESP-IDF | Description |
| :-----: | :----------------: | :-----: | :---------: |
| [T-Display-S3-AMOLED-1.43-1.75](https://github.com/Xinyuan-LilyGO/T-Display-S3-AMOLED-1.43-1.75) | ✓ | ✓ | Display, touch, RTC, sleep, SD examples |

### PlatformIO

1. Install [Visual Studio Code](https://code.visualstudio.com/) and [Python](https://www.python.org/)
2. Search for and install the **PlatformIO IDE** extension in VS Code
3. Open the `T-Display-S3-AMOLED-1.43-1.75` project folder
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

1. [ESP-IDF](https://www.espressif.com/en/products/sdks/esp-idf)
2. [Arduino IDE](https://www.arduino.cc/en/software)
3. [PlatformIO](https://platformio.org/)


## Related Videos

<!-- Pending verification. Add authoritative product information here. -->

## Key Features

- ESP32-S3R8 dual-core LX7 @ 240 MHz, Wi-Fi + Bluetooth 5.0
- 1.43-inch SH8601 AMOLED (466 × 466), QSPI bus
- FT3168 capacitive touch
- SY6970 PMU, PCF8563 RTC
- TF card slot, STEMMA QT/QWIIC, JST-GH battery connector
- 45 × 45 × 11 mm

## Specifications

| Feature | Specification |
| :------------------------------: | :------------------------------: |
| MCU | ESP32-S3R8 @ Dual-core LX7, 240 MHz |
| Flash | 16 MB |
| PSRAM | 8 MB (Octal SPI) |
| Wi-Fi | 2.4 GHz 802.11 b/g/n |
| Bluetooth | Bluetooth 5.0 LE |
| Display | 1.43-inch SH8601 AMOLED, 466 × 466, QSPI |
| Touch | FT3168 capacitive |
| PMU | SY6970 |
| RTC | PCF8563 |
| Storage | TF card slot |
| USB | 1 × Type-C (USB + OTG) |
| Expansion | STEMMA QT/QWIIC + JST-GH battery connector |
| Dimensions | 45 × 45 × 11 mm |

## Pinout

<img src="/products/t-display-series/t-display-s3-amoled-1.43/index/image/t-display-s3-amoled-1.43-en.jpg" alt="T-Display S3 AMOLED 1.43 pin diagram" width=100%>

### Pin Mapping

#### AMOLED Display (QSPI)

| SH8601 / CO5300 | SDIO0  | SDIO1  | SDIO2  | SDIO3  | SCLK   | CS     | RST    | EN     |
| :-------------: | :----: | :----: | :----: | :----: | :----: | :----: | :----: | :----: |
| ESP32-S3        | GPIO11 | GPIO13 | GPIO14 | GPIO15 | GPIO12 | GPIO10 | GPIO17 | GPIO16 |

DO0143FAT01 uses the SH8601 and DO0143FMST10 uses the CO5300. Both versions use the same QSPI pins.

#### Touch

| FT3168   | INT   | SDA   | SCL   |
| :------: | :---: | :---: | :---: |
| ESP32-S3 | GPIO9 | GPIO7 | GPIO6 |

#### RTC

| PCF8563  | INT   | SDA   | SCL   |
| :------: | :---: | :---: | :---: |
| ESP32-S3 | GPIO9 | GPIO7 | GPIO6 |

#### Power Management

| SY6970   | SDA   | SCL   |
| :------: | :---: | :---: |
| ESP32-S3 | GPIO7 | GPIO6 |

The touch controller, PCF8563, and SY6970 share the I2C bus. The touch and RTC interrupt lines both connect to GPIO9 through diodes.

#### microSD Card

| microSD  | CS     | MOSI   | MISO   | SCLK   |
| :------: | :----: | :----: | :----: | :----: |
| ESP32-S3 | GPIO38 | GPIO39 | GPIO40 | GPIO41 |

The V1.0 schematic, pin diagram, and `pin_config.h` put SD_CS on GPIO38. The project README lists GPIO4 for CS, but that pin measures battery voltage.

#### Battery Voltage

| Battery  | ADC   |
| :------: | :---: |
| ESP32-S3 | GPIO4 |

## Dimensions

<!-- Pending verification. Add authoritative product information here. -->

## Package Contents


> **Pending verification:** No package list is recorded in this repository snapshot.

<img src="/products/t-display-series/t-display-s3-amoled-1.43/index/image/t-display-s3-amoled-1.43-dimensions.jpg" alt="T-Display S3 AMOLED 1.43 dimensions" width="100%" />

## Schematic

* [T-Display-S3-AMOLED-1.43-1.75 V1.0 Schematic](/products/t-display-series/t-display-s3-amoled-1.43/index/hardware/T-Display-S3-AMOLED-1.43-1.75_V1.0.pdf)

## Datasheets

* [SH8601](/datasheet/SH8601Z.pdf)
* [PCF8563](/datasheet/PCF8563.pdf)
* [AN_SY6970](/datasheet/AN_SY6970.pdf)

## Software Development

* [T-Display-S3-AMOLED-1.43-1.75 GitHub Repository](https://github.com/Xinyuan-LilyGO/T-Display-S3-AMOLED-1.43-1.75)

### Dependent Libraries

* [Arduino_GFX-1.3.7](https://github.com/moononournation/Arduino_GFX)
* [Arduino_DriveBus-1.1.16](https://github.com/Llgok/Arduino_DriveBus)
* [JPEGDEC-1.2.8](https://github.com/bitbank2/JPEGDEC)
* [lvgl-8.3.5](https://lvgl.io)
* [SensorLib](https://github.com/lewisxhe/SensorsLib)

## FAQ

* **Q. Why does my board keep failing to upload programs?**
  A. Hold down the **BOOT-0** button and try uploading again.

* **Q. Why is there no serial data output from the Uart interface?**
  A. The project defaults to USB CDC as Uart0. Set **USB CDC On Boot** to **Disabled** in Arduino Tools, or change `-DARDUINO_USB_CDC_ON_BOOT=true` to `false` in `platformio.ini`.

## Changelog

| Version | Release Date | Update Description |
| :-----: | :----------: | :----------------: |
| T-Display-S3-AMOLED-1.43 V1.0 | 2024-05-20 | Initial version |
| T-Display-S3-AMOLED-1.43-1.75 V1.0 | 2024-11-25 | Added FPC cable, H0175Y003AM screen support |
| T-Display-S3-AMOLED-1.43-1.75 V1.0 | 2025-01-13 | Added DO0143FMST10 screen support |
