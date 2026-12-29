---
title: T-Display S3 AMOLED 1.64
show_source: false
tags: ESP32-S3, AMOLED, Display, Touch
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t-display-s3-amoled-1-64?variant=44437365031093" />
<SkuBadge sku="H708" />

<ImageGallery :columns="3" :images="[
  { src: '/products/t-display-series/t-display-s3-amoled-1.64/index/image/t-display-s3-amoled-1.64-1.jpg', alt: 'T-Display S3 AMOLED 1.64 front view' },
  { src: '/products/t-display-series/t-display-s3-amoled-1.64/index/image/t-display-s3-amoled-1.64-2.jpg', alt: 'T-Display S3 AMOLED 1.64 physical image' },
  { src: '/products/t-display-series/t-display-s3-amoled-1.64/index/image/t-display-s3-amoled-1.64-en.jpg', alt: 'T-Display S3 AMOLED 1.64 pin diagram' }
]" />

## Overview

T-Display S3 AMOLED 1.64 is a high-performance IoT development board based on **ESP32-S3R8** (16 MB Flash, 8 MB PSRAM), integrating 2.4 GHz Wi-Fi and Bluetooth 5.0 LE. Equipped with a **1.64-inch ICMA3311 AMOLED** display (280 × 456, QSPI), **FT3168** capacitive touch, **SY6970** charger, **PCF8563** RTC, TF card, and 2 × STEMMA QT/QWIIC interfaces. Supports battery voltage detection (ADC GPIO4) and 5 V/500 mA USB charging. Suitable for smart wearables, embedded GUI, and industrial control in a compact 28 × 42 × 11 mm form factor.

> The output waveform of the SY6970 charger will be very unstable when powered by 5V without a battery. Connect a battery for use, or use software to disable the battery channel.

## Quick Start

> See the same-directory [Quick Start Guide](quick-start.md) for detailed steps.


### Example Applications

| Example | PlatformIO/Arduino | ESP-IDF | Description |
| :-----: | :----------------: | :-----: | :---------: |
| [FT3168](https://github.com/Xinyuan-LilyGO/T-Display-S3-AMOLED-1.43-1.75/tree/main/examples/FT3168) | ✓ | | FT3168 touch example |
| [GFX](https://github.com/Xinyuan-LilyGO/T-Display-S3-AMOLED-1.43-1.75/tree/main/examples/GFX) | ✓ | | GFX graphics library example |
| [SY6970](https://github.com/Xinyuan-LilyGO/T-Display-S3-AMOLED-1.43-1.75/tree/main/examples/SY6970) | ✓ | | SY6970 power management |
| [Light Sleep Wake Up](https://github.com/Xinyuan-LilyGO/T-Display-S3-AMOLED-1.43-1.75/tree/main/examples/Light_Sleep_Wake_Up) | ✓ | | Light sleep wake up |
| [Deep Sleep Wake Up](https://github.com/Xinyuan-LilyGO/T-Display-S3-AMOLED-1.43-1.75/tree/main/examples/Deep_Sleep_Wake_Up) | ✓ | | Deep sleep wake up |
| [PCF8563](https://github.com/Xinyuan-LilyGO/T-Display-S3-AMOLED-1.43-1.75/tree/main/examples/PCF8563) | ✓ | | PCF8563 RTC example |
| [SD](https://github.com/Xinyuan-LilyGO/T-Display-S3-AMOLED-1.43-1.75/tree/main/examples/SD) | ✓ | | SD card read/write |
| [lvgl_benchmark](https://github.com/Xinyuan-LilyGO/T-Display-S3-AMOLED-1.43-1.75/tree/main/examples/lvgl_benchmark) | ✓ | | LVGL performance test |

### PlatformIO

1. Install [Visual Studio Code](https://code.visualstudio.com/) and [Python](https://www.python.org/)
2. Search for and install the **PlatformIO IDE** extension in VS Code
3. Open the `T-Display-S3-AMOLED-1.64-1.75` project folder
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
- 1.64-inch ICMA3311 AMOLED (280 × 456), QSPI bus
- FT3168 capacitive touch
- SY6970 charger, PCF8563 RTC
- TF card slot, 2 × STEMMA QT/QWIIC, JST-GH battery connector
- 28 × 42 × 11 mm

## Specifications

| Feature | Specification |
| :------------------------------: | :------------------------------: |
| MCU | ESP32-S3R8 @ Dual-core LX7, 240 MHz |
| Flash | 16 MB |
| PSRAM | 8 MB (Octal SPI) |
| Wi-Fi | 2.4 GHz 802.11 b/g/n |
| Bluetooth | Bluetooth 5.0 LE |
| Display | 1.64-inch ICMA3311 AMOLED, 280 × 456, QSPI |
| Touch | FT3168 capacitive |
| Charger | SY6970 |
| RTC | PCF8563 |
| Storage | TF card slot |
| USB | 1 × Type-C (USB + OTG) |
| Expansion | 2 × STEMMA QT/QWIIC + JST-GH battery connector |
| Dimensions | 28 × 42 × 11 mm |

## Pinout

<img src="/products/t-display-series/t-display-s3-amoled-1.64/index/image/t-display-s3-amoled-1.64-en.jpg" alt="T-Display S3 AMOLED 1.64 pin diagram" width=100%>

### Pin Mapping

#### AMOLED Display (QSPI)

| ICNA3311 | EN     | CS     | RST    | CLK    | D0     | D1     | D2     | D3     |
| :------: | :----: | :----: | :----: | :----: | :----: | :----: | :----: | :----: |
| ESP32-S3 | GPIO16 | GPIO10 | GPIO17 | GPIO12 | GPIO11 | GPIO13 | GPIO14 | GPIO15 |

#### Touch

| FT3168   | INT   | SDA   | RST   | SCL   |
| :------: | :---: | :---: | :---: | :---: |
| ESP32-S3 | GPIO9 | GPIO7 | GPIO8 | GPIO6 |

#### Power Management

| SY6970   | SDA   | SCL   |
| :------: | :---: | :---: |
| ESP32-S3 | GPIO7 | GPIO6 |

#### QWIIC (I2C)

| QWIIC    | SDA   | SCL   |
| :------: | :---: | :---: |
| ESP32-S3 | GPIO7 | GPIO6 |

In the V1.0 schematic, connector P4 shares SDA (GPIO7) and SCL (GPIO6) with the touch controller and SY6970. The connector label at the bottom of the pin diagram reverses the two signals. Check your board revision before wiring.

#### QWIIC (UART)

| QWIIC    | TX     | RX     |
| :------: | :----: | :----: |
| ESP32-S3 | GPIO43 | GPIO44 |

#### Battery Voltage

| Battery  | ADC   |
| :------: | :---: |
| ESP32-S3 | GPIO4 |

The pin diagram and V1.0 schematic leave the PCF8563 signals (SDA, SCL, INT) and SD card signals (MISO, MOSI, SCK, CS) unassigned. Their GPIOs remain pending verification.

> The image also labels header pins GPIO1, GPIO2, GPIO3, GPIO5, GPIO18, GPIO21, GPIO47, and GPIO48 without assigning onboard peripheral functions.

## Dimensions

<!-- Pending verification. Add authoritative product information here. -->

## Package Contents


> **Pending verification:** No package list is recorded in this repository snapshot.

<img src="/products/t-display-series/t-display-s3-amoled-1.64/index/image/t-display-s3-amoled-1.64-dimensions.jpg" alt="T-Display S3 AMOLED 1.64 dimensions" width="100%" />

## Schematic

* [T-Display-S3-AMOLED-1.64 V1.0 Schematic](/products/t-display-series/t-display-s3-amoled-1.64/index/hardware/T-Display-AMOLED-1.64_V1.0.pdf)

## Datasheets

* [FT3168](/datasheet/FT3168.pdf)
* [AN_SY6970](/datasheet/AN_SY6970.pdf)
* [DO0164FMST02](/datasheet/SPEC-DO0164FMST02-20240126.pdf)

## Software Development

* [T-Display-S3-AMOLED-1.64-1.75 GitHub Repository](https://github.com/Xinyuan-LilyGO/T-Display-S3-AMOLED-1.43-1.75)

### Dependent Libraries

* [Arduino_GFX-1.3.7](https://github.com/moononournation/Arduino_GFX)
* [Arduino_DriveBus-1.1.16](https://github.com/Llgok/Arduino_DriveBus)
* [JPEGDEC-1.2.8](https://github.com/bitbank2/JPEGDEC)
* [lvgl-8.3.5](https://lvgl.io)
* [SensorLib](https://github.com/lewisxhe/SensorsLib)

## FAQ

## Changelog

| Version | Release Date | Update Description |
| :-----: | :----------: | :----------------: |
| T-Display-S3-AMOLED-1.64 V1.0 | 2024-05-20 | Initial version |
