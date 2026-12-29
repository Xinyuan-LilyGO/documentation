---
title: T3-S3 E-Paper
show_source: false
tags: ESP32-S3, E-Paper, LoRa, Low Power, IoT
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/ts-s3-epaper?variant=44425458811061" />
<SkuBadge sku="H727" />
<SkuBadge sku="H729" />
<ImageGallery :columns="3" :images="[
  { src: '/products/t3-series/t3-s3-e-paper/index/image/t3-s3-e-paper-1.jpg', alt: 'T3-S3 E-Paper front view' },
  { src: '/products/t3-series/t3-s3-e-paper/index/image/t3-s3-e-paper-2.jpg', alt: 'T3-S3 E-Paper physical image' },
  { src: '/products/t3-series/t3-s3-e-paper/index/image/t3-s3-e-paper-info-en.jpg', alt: 'T3-S3 E-Paper component overview' }
]" />

## Overview

T3-S3 E-Paper is a low-power IoT development board based on the **ESP32-S3FH4R2** microcontroller with 2.4 GHz Wi-Fi and Bluetooth 5.0. The H727 and H729 sales options use SX1262 LoRa and share this PCB, differing only by the 868/915 MHz band. It integrates a **2.13-inch E-ink display** (DEPG0213BN, 250 × 122), 4 MB Flash, 2 MB PSRAM, TF card expansion, and USB-C or 3.7 V Li-Po power. The H730 SX1280 2.4 GHz option uses a different radio device. See [T3-S3 E-Paper 2.4G](../t3-s3-e-paper-2.4g/).

## Quick Start

> See the same-directory [Quick Start Guide](quick-start.md) for detailed steps.


### Example Applications

| Example | PlatformIO/Arduino | ESP-IDF | Description |
| :-----: | :----------------: | :-----: | :---------: |
| [Lilygo-LoRa-Epaper-series](https://github.com/Xinyuan-LilyGO/Lilygo-LoRa-Epaper-series) | ✓ | | E-Paper, LoRa, SD Card examples |

### PlatformIO

1. Install [Visual Studio Code](https://code.visualstudio.com/) and [Python](https://www.python.org/)
2. Search for and install the **PlatformIO IDE** extension in VS Code
3. Open the project folder. Open `platformio.ini`, uncomment your example under `[platformio]`
4. Click **✓** to compile, connect via USB-C, click **→** to upload

### Arduino

1. Install [Arduino IDE](https://www.arduino.cc/en/software)
2. In Board Manager, find and install **esp32 by Espressif Systems**
3. Copy library folders from the project to your Arduino Sketchbook libraries folder
4. Open the example `.ino` file
5. In **Tools** → **Board**, configure:

| Arduino IDE Setting | Value |
| :-----------------: | :---: |
| Board | **ESP32S3 Dev Module** |
| Upload Speed | 921600 |
| USB Mode | **Hardware CDC and JTAG** |
| USB CDC On Boot | Enabled |
| USB Firmware MSC On Boot | Disabled |
| USB DFU On Boot | Disabled |
| CPU Frequency | 240 MHz (WiFi) |
| Flash Mode | QIO 80 MHz |
| Flash Size | **4MB(32Mb)** |
| Core Debug Level | None |
| Partition Scheme | Default 4MB with spiffs |
| PSRAM | **OPI PSRAM** |
| Arduino Runs On | Core 1 |
| Events Run On | Core 1 |

6. Select the correct port and click **Upload**

> If upload fails: hold **BOOT**, press **RST**, release RST, then click Upload.

### Development Platforms

1. [MicroPython](https://micropython.org/)
2. [Arduino IDE](https://www.arduino.cc/en/software)
3. [PlatformIO](https://platformio.org/)


## Related Videos

<!-- Pending verification. Add authoritative product information here. -->

## Key Features

- ESP32-S3FH4R2 dual-core LX7 @ 240 MHz, Wi-Fi + Bluetooth 5.0 LE
- 2.13-inch DEPG0213BN E-ink display (250 × 122), SPI
- LoRa: SX1262 (868/915 MHz sales options)
- 4 MB Flash + 2 MB OPI PSRAM + TF card slot
- USB-C or 3.7 V Li-Po battery (with battery switch)
- STEMMA QT / QWIIC interface

## Specifications

| Feature | Specification |
| :------------------------------: | :------------------------------: |
| MCU | ESP32-S3FH4R2 @ Dual-core LX7, 240 MHz |
| Flash | 4 MB |
| PSRAM | 2 MB (OPI PSRAM) |
| Wi-Fi | 2.4 GHz 802.11 b/g/n |
| Bluetooth | Bluetooth 5.0 LE |
| LoRa | SX1280 (2.4 GHz) / SX1276 / SX1262 (868/915 MHz) |
| Display | 2.13-inch DEPG0213BN E-Paper, 250 × 122 |
| Storage | TF card slot |
| USB | 1 × Type-C |
| Battery | 3.7 V Li-Po (JST-GH 2 mm) |
| Expansion | STEMMA QT / QWIIC, 2.54mm 2×13 GPIO |
| Mounting Holes | 4 × M2 |
| Dimensions | 67 × 29 × 15 mm |

## Pinout

<img src="/products/t3-series/t3-s3-e-paper/index/image/t3-s3-e-paper-en.jpg" alt="T3-S3 E-Paper pin diagram" width=100%>

### Pin Mapping

#### E-Paper Display

| DEPG0213BN | DC     | CS     | CLK   | RST    | BUSY   | MOSI   |
| :--------: | :----: | :----: | :---: | :----: | :----: | :----: |
| ESP32-S3   | GPIO16 | GPIO15 | GPIO4 | GPIO47 | GPIO48 | GPIO11 |

#### LoRa

| SX1262   | MOSI  | SCLK  | CS    | DIO    | RST   | MISO  |
| :------: | :---: | :---: | :---: | :----: | :---: | :---: |
| ESP32-S3 | GPIO6 | GPIO5 | GPIO7 | GPIO33 | GPIO8 | GPIO3 |

#### TF Card

| TF       | CS     | MOSI   | SCK    | MISO  |
| :------: | :----: | :----: | :----: | :---: |
| ESP32-S3 | GPIO13 | GPIO11 | GPIO14 | GPIO2 |

The e-paper display and TF card share GPIO11 (MOSI) and use GPIO15 and GPIO13 respectively for chip select.

#### QWIIC (UART)

| QWIIC    | TXD    | RXD    |
| :------: | :----: | :----: |
| ESP32-S3 | GPIO43 | GPIO44 |

The QWIIC connector also carries GND and 3V3. The diagram does not label separate SDA or SCL pins.

## Dimensions

<!-- Pending verification. Add authoritative product information here. -->

## Package Contents


> **Pending verification:** No package list is recorded in this repository snapshot.

<img src="/products/t3-series/t3-s3-e-paper/index/image/t3-s3-e-paper-dimensions.jpg" alt="T3-S3 E-Paper dimensions" width="100%" />

## Schematic

* [T3-S3-E-paper V1.0 Schematic](/products/t3-series/t3-s3-e-paper/index/hardware/T3S3_E-paper-V1.0-23-12-16.pdf)

## Datasheets

* DEPG0213BN (E-Paper)
* [ESP32-S3 Datasheet](/datasheet/esp32-s3_datasheet_en.pdf)
* [SX1262 Datasheet](/datasheet/DS_SX1261_SX1262.pdf)
* [SX1276 Datasheet](/datasheet/SX1276-7-8-9_Datasheet.pdf)
* [SX1280 Datasheet](/datasheet/DS_SX1280-1_V3.3.pdf)

## Software Development

* [Lilygo-LoRa-Epaper-series GitHub Repository](https://github.com/Xinyuan-LilyGO/Lilygo-LoRa-Epaper-series)

### Dependent Libraries

* [GxEPD](https://github.com/bot1131357/GxEPD)
* [RadioLib](https://github.com/jgromes/RadioLib)
* [Adafruit-GFX-Library](https://github.com/adafruit/Adafruit-GFX-Library)
* [SensorLib](https://github.com/lewisxhe/SensorsLib)

## FAQ

* **Q. How to adjust the external antenna resistor?**
  A. Refer to the image below for resistor direction adjustment:
  <img src="/products/t3-series/t3-s3-e-paper/index/image/t3-s3-e-paper-3.jpg" alt="Antenna resistor adjustment" width=100%>

* **Q. Why is the E-ink refresh slow?**
  A. E-ink full refresh takes 2–3 seconds by design. After refresh, no power is needed to maintain the display — ideal for static content.

* **Q. Which LoRa modules are supported?**
  A. SX1280 (2.4 GHz), SX1276 (868/915 MHz), SX1262 (868/915 MHz).

* **Q. What is the battery life?**
  A. In deep sleep mode with a suitable Li-Po battery, battery life can reach several weeks to months.

* **Q. Upload fails?**
  A. Hold **BOOT**, press and release **RST**, then release BOOT, and click Upload.

## Changelog

| Version | Release Date | Update Description |
| :-----: | :----------: | :----------------: |
| T3-S3-E-paper V1.0 | 2023-12-16 | Initial hardware version |
| T3-S3-E-paper V1.1 | 2024-03-10 | Software optimization update |

---




## Related Tests

### E-Paper Performance

| Refresh Mode | Refresh Time | Power |
| :----------: | :----------: | :---: |
| Full Refresh | 2–3 s | Higher |
| Partial Refresh | 0.3–0.5 s | Lower |
| Sleep Mode | — | Very Low |
