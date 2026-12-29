---
title: T-Circle S3
show_source: false
tags: T-Circle-S3, LCD, ESP32-S3, Audio
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t-circle-s3?variant=44581781700789" />
<SkuBadge sku="H738" />
<ImageGallery :columns="3" :images="[
  { src: '/products/other/t-circle-s3/index/image/t-circle-s3-1.jpg', alt: 'T-Circle S3 front view' },
  { src: '/products/other/t-circle-s3/index/image/t-circle-s3-2.jpg', alt: 'T-Circle S3 physical image' },
  { src: '/products/other/t-circle-s3/index/image/t-circle-s3-en.jpg', alt: 'T-Circle S3 pin diagram' }
]" />

## Overview

LILYGO T-Circle S3 is a versatile development board based on **ESP32-S3-R8** (16 MB Flash, 8 MB PSRAM). Integrates a **0.75-inch GC9D01N TFT LCD** (160 × 160) circular screen with **CST816D** capacitive touch, **MAX98357A** I2S speaker, **MP34DT05-A** PDM microphone (V1.1) / **MSM261S4030H0R** I2S microphone (V1.0), and **APA102** LED control interface. Connects to external devices via 2 × 4-pin expansion IO interface and USB Type-C. Suitable for IoT terminals, smart wearable devices, and embedded audio visualization projects.

For the companion battery accessory, see the separate [T-Circle S3 Battery Expansion Board](../t-circle-s3-battery-expansion-board/). It is designed to be used with the T-Circle S3 main board described on this page.

> **Note**: T-Circle S3 is the MCU-equipped ESP32-S3 board. The separate [T-Circle](../t-circle/) is a display driver board without a SoC or MCU and requires an external host.

## Quick Start

> See the same-directory [Quick Start Guide](quick-start.md) for detailed steps.


### Example Applications

| Example | PlatformIO/Arduino | ESP-IDF | Description |
| :-----: | :----------------: | :-----: | :---------: |
| [T-Circle-S3](https://github.com/Xinyuan-LilyGO/T-Circle-S3) | ✓ | ✓ | Display, touch, audio, LED, Wi-Fi examples |

### PlatformIO

1. Install [Visual Studio Code](https://code.visualstudio.com/) and [Python](https://www.python.org/)
2. Search for and install the **PlatformIO IDE** extension in VS Code
3. Open the `T-Circle-S3` project folder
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

- ESP32-S3-R8 dual-core LX7 @ 240 MHz, Wi-Fi + Bluetooth 5.0
- 0.75-inch GC9D01N TFT LCD (160 × 160), CST816D touch
- MAX98357A I2S speaker, PDM microphone (MP34DT05-A V1.1 / MSM261S V1.0)
- APA102 LED ring, 2 × 4-pin expansion IO interface
- 5 V / 500 mA, 2 × M1.6 mounting holes, 32 × 17 mm

## Specifications

| Feature | Specification |
| :------------------------------: | :------------------------------: |
| MCU | ESP32-S3-R8 @ Dual-core LX7, 240 MHz |
| Flash | 16 MB |
| PSRAM | 8 MB (Octal SPI) |
| Wi-Fi | 2.4 GHz 802.11 b/g/n |
| Bluetooth | Bluetooth 5.0 LE |
| Display | 0.75-inch GC9D01N TFT LCD, 160 × 160 |
| Touch | CST816D capacitive, I²C |
| Speaker | MAX98357A I2S |
| Microphone | MP34DT05-A PDM (V1.1) / MSM261S I2S (V1.0) |
| LED | APA102 |
| Expansion | 2 × 4-pin IO header |
| Power | 5 V / 500 mA |
| Mounting Holes | 2 × M1.6 |
| Dimensions | 32 × 17 mm |

## Pinout

<img src="/products/other/t-circle-s3/index/image/t-circle-s3-en.jpg" alt="T-Circle S3 pin diagram" width=100%>

### Pin Mapping

#### Display

| GC9D01N  | MOSI   | DC     | SCLK   | CS     | BL     |
| :------: | :----: | :----: | :----: | :----: | :----: |
| ESP32-S3 | GPIO17 | GPIO16 | GPIO15 | GPIO13 | GPIO18 |

#### Touch

| CST816D  | INT    | SDA    | SCL    |
| :------: | :----: | :----: | :----: |
| ESP32-S3 | GPIO12 | GPIO11 | GPIO14 |

#### Speaker

| MAX98357A | BCLK  | LRCLK | DATA  | SD_MODE |
| :-------: | :---: | :---: | :---: | :-----: |
| ESP32-S3  | GPIO5 | GPIO4 | GPIO6 | GPIO45  |

#### RGB LED

| APA102   | CLOCK  | DATA   |
| :------: | :----: | :----: |
| ESP32-S3 | GPIO39 | GPIO38 |

#### I2S Microphone (V1.0)

| MSM261S4030H0R | BCLK  | WS    | DATA  |
| :------------: | :---: | :---: | :---: |
| ESP32-S3       | GPIO7 | GPIO9 | GPIO8 |

#### PDM Microphone (V1.1)

| MP34DT05-A | LRCLK | DATA  |
| :--------: | :---: | :---: |
| ESP32-S3   | GPIO9 | GPIO8 |

## Dimensions

<!-- Pending verification. Add authoritative product information here. -->

## Package Contents


![Packaging contents image 1](/products/other/t-circle-s3/index/image/package-contents-1.jpg)

![Packaging contents image 2](/products/other/t-circle-s3/index/image/package-contents-2.jpg)


<img src="/products/other/t-circle-s3/index/image/t-circle-s3-dimensions.jpg" alt="T-Circle S3 dimensions" width="100%" />

## Schematic

* [T-Circle-S3 V1.0 Schematic](/products/other/t-circle-s3/index/hardware/T-Circle-S3_V1.0.pdf)

## Datasheets

* [GC9D01N](/datasheet/GC9D01N.pdf)
* [MAX98357A](/datasheet/MAX98357AETE+T.pdf)
* [MP34DT05-A](/datasheet/mp34dt05-a.pdf)

## Software Development

* [T-Circle-S3 GitHub Repository](https://github.com/Xinyuan-LilyGO/T-Circle-S3)

### Dependent Libraries

* [Arduino_DriveBus-1.1.16](https://github.com/Llgok/Arduino_DriveBus)
* [Arduino_GFX-1.3.7](https://github.com/moononournation/Arduino_GFX)
* [ESP32-audioI2S-3.0.6](https://github.com/schreibfaul1/ESP32-audioI2S)
* [FastLED-3.6.0](https://github.com/FastLED/FastLED)
* [DFRobot_MSM261](https://github.com/DFRobot/DFrobot_MSM261)

## FAQ

* **Q. Why does my board keep failing to upload programs?**
  A. Hold down the **BOOT-0** button and try uploading again.

* **Q. Why is there no serial data output from the Uart interface?**
  A. The project defaults to USB CDC as Uart0. To use the external Uart interface, set **USB CDC On Boot** to **Disabled** in Arduino Tools, or change `-DARDUINO_USB_CDC_ON_BOOT=true` to `false` in `platformio.ini`.

* **Q. Should I upgrade library files when Arduino IDE prompts me?**
  A. Do not upgrade — different library versions may not be compatible with this project.

## Changelog

| Version | Release Date | Update Description |
| :-----: | :----------: | :----------------: |
| T-Circle-S3 V1.0 | 2024-01-01 | Initial version |
| T-Circle-S3 V1.1 | — | Updated microphone to MP34DT05-A (PDM) |
