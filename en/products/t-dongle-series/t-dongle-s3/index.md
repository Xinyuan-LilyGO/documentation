---
title: T-Dongle-S3
show_source: false
tags: ESP32-S3, USB Dongle, TFT, Wi-Fi, Bluetooth, APA102, TF Card
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t-dongle-s3" />
<SkuBadge sku="K193" />

<ImageGallery :columns="3" :images="[
  { src: '/products/t-dongle-series/t-dongle-s3/index/image/t-dongle-s3-1.jpg', alt: 'T-Dongle-S3 front view' },
  { src: '/products/t-dongle-series/t-dongle-s3/index/image/t-dongle-s3-2.jpg', alt: 'T-Dongle-S3 back view' },
  { src: '/products/t-dongle-series/t-dongle-s3/index/image/t-dongle-s3-3.jpg', alt: 'T-Dongle-S3 dimensions' },
]" />

## Overview

LILYGO T-Dongle-S3 is an ESP32-S3 USB dongle development board in a USB Type-A plug form factor, suitable for USB gadgets, portable displays, data logging, and IoT education projects. It uses the **ESP32-S3** with **16MB Quad-SPI Flash** and **512KB SRAM**, and has **no PSRAM**. Onboard peripherals include a 0.96-inch ST7735 SPI color display (160 × 80), APA102 RGB LED, TF card slot, BOOT button, and QWIIC connector.

## Quick Start

> See the same-directory [Quick Start Guide](quick-start.md) for detailed steps.

<ProductFirmwareFlasher product-id="t-dongle-s3" />

### Example Applications

| Example | PlatformIO/Arduino | ESP-IDF | Description |
| :-----: | :----------------: | :-----: | :---------: |
| [T-Dongle-S3](https://github.com/Xinyuan-LilyGO/T-Dongle-S3) | ✓ | | Display, TF card, LED, QWIIC examples |

### PlatformIO

1. Install [Visual Studio Code](https://code.visualstudio.com/) and [Python](https://www.python.org/)
2. Search for and install the **PlatformIO IDE** extension in VS Code, then restart VS Code
3. Open the `T-Dongle-S3` project folder
4. Enable `default_envs = T-Dongle-S3` in `platformio.ini`
5. Keep only one valid `src_dir = xxxx` example path
6. Click **✓** to build, plug in the device, then click **→** to upload

### Arduino

1. Install [Arduino IDE](https://www.arduino.cc/en/software)
2. Install [Arduino ESP32 Core 3.3.0 or later](https://docs.espressif.com/projects/arduino-esp32/en/latest/)
3. Copy all folders in the project `lib` directory to the Arduino Sketchbook libraries directory
4. In **Tools** → **Board**, configure:

| Arduino IDE Setting | Value |
| :-----------------: | :---: |
| Board | **ESP32S3 Dev Module** |
| Port | Your port |
| USB CDC On Boot | Enable |
| CPU Frequency | 240MHz (WiFi) |
| Core Debug Level | None |
| USB DFU On Boot | Disable |
| Erase All Flash Before Sketch Upload | Disable |
| Flash Mode | QIO 80MHz |
| Flash Size | **16MB (128Mb)** |
| Arduino Runs On | Core1 |
| USB Firmware MSC On Boot | Disable |
| Partition Scheme | **16M Flash (3MB APP/9.9MB FATFS)** |
| PSRAM | **Disabled** |
| Upload Speed | 921600 |
| Programmer | **Esptool** |
| USB Mode | **Hardware CDC and JTAG** |

> **Note:** For examples with USB in the name, set USB Mode to **USB-OTG (TinyUSB)**. If upload fails, hold the BOOT button while plugging the T-Dongle-S3 into the computer USB port to enter download mode.

### Development Platforms

<!-- Pending verification: list supported development platforms or mark them not applicable. -->


## Related Videos

- [Connecting T-Dongle-S3 to an iPhone with a USB-A to USB-C adapter](https://www.youtube.com/watch?v=0wTquUF2lCU)

## Key Features

- ESP32-S3, Wi-Fi 802.11 b/g/n + Bluetooth 5 LE
- 16MB Quad-SPI Flash, 512KB SRAM, no PSRAM
- USB Type-A dongle form factor
- 0.96-inch ST7735 SPI color display, 160 × 80 resolution
- APA102 RGB LED, BGR color order
- TF card slot using SDMMC pins
- QWIIC connector configured for serial port function by default
- BOOT button for custom functions or download mode

## Specifications

| Parameter | Value |
| --- | --- |
| SOC | ESP32-S3 |
| Flash | 16MB (Quad-SPI) |
| SRAM | 512KB |
| PSRAM | No PSRAM |
| Wireless | Wi-Fi 802.11 b/g/n, Bluetooth 5 LE |
| Display | 0.96-inch ST7735 (SPI), 160 × 80 |
| RGB LED | APA102 × 1, BGR |
| Storage | TF card slot |
| USB Input Voltage | 4.8V ~ 5.5V |
| USB Max Current | 800mA |
| USB | USB Type-A plug |
| QWIIC | Serial port function by default; add external pull-up resistors for I2C |

![T-Dongle-S3 Specifications](/products/t-dongle-series/t-dongle-s3/index/image/t-dongle-s3-info.jpg)

## Pinout

<img src="/products/t-dongle-series/t-dongle-s3/index/image/t-dongle-s3-pinout.jpg" alt="T-Dongle-S3 Pinout" width=100%>

### Pin Mapping

#### RGB LED

| APA102   | DIN    | CLK    |
| :------: | :----: | :----: |
| ESP32-S3 | GPIO40 | GPIO39 |

#### TF Card (SDMMC)

| SDMMC    | D0     | D1     | D2     | D3     | CLK    | CMD    |
| :------: | :----: | :----: | :----: | :----: | :----: | :----: |
| ESP32-S3 | GPIO14 | GPIO17 | GPIO21 | GPIO18 | GPIO12 | GPIO16 |

#### Button

| Button   | BOOT  |
| :------: | :---: |
| ESP32-S3 | GPIO0 |

#### QWIIC (UART)

| QWIIC    | TX     | RX     |
| :------: | :----: | :----: |
| ESP32-S3 | GPIO43 | GPIO44 |

#### USB

| USB      | DN     | DP     |
| :------: | :----: | :----: |
| ESP32-S3 | GPIO19 | GPIO20 |

#### Display (Display Version Only)

| ST7735   | CS    | SDA   | SCL   | DC    | RST   | LED    |
| :------: | :---: | :---: | :---: | :---: | :---: | :----: |
| ESP32-S3 | GPIO4 | GPIO3 | GPIO5 | GPIO2 | GPIO1 | GPIO38 |

## Dimensions

![T-Dongle-S3 Dimensions Diagram](/products/t-dongle-series/t-dongle-s3/index/image/t-dongle-s3-3.jpg)

## Package Contents


![Packaging contents image 1](/products/t-dongle-series/t-dongle-s3/index/image/package-contents-1.jpg)

![Packaging contents image 2](/products/t-dongle-series/t-dongle-s3/index/image/package-contents-2.jpg)

![Packaging contents image 3](/products/t-dongle-series/t-dongle-s3/index/image/package-contents-3.jpg)

![Packaging contents image 4](/products/t-dongle-series/t-dongle-s3/index/image/package-contents-4.jpg)


## Schematic

- [T-Dongle S3 Schematic](/products/t-dongle-series/t-dongle-s3/index/hardware/T-Dongle-S3.pdf)
- [T-Dongle S3 QWIIC Schematic](/products/t-dongle-series/t-dongle-s3/index/hardware/T-Dongle-S3-QWIIC.pdf)

## Datasheets

- [ST7735 Display Datasheet](/datasheet/ST7735_Datasheet.pdf)
- [APA102 Datasheet](/datasheet/APA102-2020-256-6A.pdf)

## Software Development

- [T-Dongle-S3 GitHub Repository](https://github.com/Xinyuan-LilyGO/T-Dongle-S3)

## FAQ

* **Q. Upload keeps failing?**<br>
  A. Hold the BOOT button while plugging the T-Dongle-S3 into the computer USB port to enter download mode. After flashing, unplug and power it again. Do not hold BOOT while powering on for normal startup.

* **Q. Can QWIIC be used as I2C directly?**<br>
  A. QWIIC is configured for serial port function by default. To use I2C, add pull-up resistors to the external sensor.

## Changelog

| Version | Date | Notes |
| --- | --- | --- |
| V1.0 | | Initial release |


## QWIIC Connector

The QWIIC connector is configured for serial port function by default. To use it for I2C, add pull-up resistors to the external sensor.
