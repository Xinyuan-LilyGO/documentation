---
title: T7-C6
show_source: false
tags: ESP32-C6, Wi-Fi 6, Bluetooth 5, IoT, Development Board
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t7-c6" />
<SkuBadge sku="H723" />
<SkuBadge sku="H723-01" />

<ImageGallery :columns="3" :images="[
  { src: '/products/t7-series/t7-c6/index/image/t7_c6_1.jpg', alt: 'T7-C6 front view' },
  { src: '/products/t7-series/t7-c6/index/image/t7_c6_2.jpg', alt: 'T7-C6 appearance' },
  { src: '/products/t7-series/t7-c6/index/image/t7_c6_3.jpg', alt: 'T7-C6 pin diagram' }
]" />

## Overview

The LILYGO T7-C6 is a compact development board based on the **ESP32-C6-MINI-1** module, integrating **Wi-Fi 6**, **Bluetooth 5 (BLE)**, and **Thread/Zigbee (802.15.4)**. Features GPIO0–GPIO23, ADC, SPI (SDIO), a JST SH 4-pin connector (GND/3V/TX/RX), and 4 MB Flash. With 5 V and 3.3 V power outputs, it can power various external devices. Suitable for smart home systems, remote monitoring, and embedded IoT applications.

## Quick Start

> See the same-directory [Quick Start Guide](quick-start.md) for detailed steps.

<ProductFirmwareFlasher product-id="t7-c6" />

### Example Applications

| Example | PlatformIO/Arduino | ESP-IDF | Description |
| :-----: | :----------------: | :-----: | :---------: |
| [T7-C6](https://github.com/Xinyuan-LilyGO/T7-c6) | ✓ | | Wi-Fi 6, BLE, GPIO examples |

### PlatformIO

1. Install [Visual Studio Code](https://code.visualstudio.com/) and [Python](https://www.python.org/)
2. Search for and install the **PlatformIO IDE** extension in VS Code
3. Open the `T7-C6` project folder
4. Open `platformio.ini` and select the example
5. Click **✓** to compile, connect via USB-C, click **→** to upload

### Arduino

1. Install [Arduino IDE](https://www.arduino.cc/en/software)
2. Install [Arduino ESP32](https://docs.espressif.com/projects/arduino-esp32/en/latest/)
3. Open the example `.ino` file
4. In **Tools** → **Board**, configure:

| Arduino IDE Setting | Value |
| :-----------------: | :---: |
| Board | **ESP32C6 Dev Module** |
| Port | Your port |
| CPU Frequency | 160 MHz |
| Core Debug Level | None |
| USB DFU On Boot | Disable |
| Flash Mode | QIO |
| Flash Size | **4MB (32Mb)** |
| Partition Scheme | **Huge APP (3MB No OTA/1MB SPIFFS)** |
| Upload Speed | 921600 |

5. Click **Upload**

### Development Platforms

1. [Visual Studio Code](https://code.visualstudio.com/)
2. [Arduino IDE](https://www.arduino.cc/en/software)
3. [ESP-IDF](https://www.espressif.com/en/products/sdks/esp-idf)


## Related Videos

<!-- Pending verification. Add authoritative product information here. -->

## Key Features

- ESP32-C6-MINI-1: Wi-Fi 6 (2.4 GHz), Bluetooth 5 (LE), 802.15.4 (Thread/Zigbee)
- 4 MB Flash, TP4065 battery charging chip
- GPIO0–GPIO23, ADC, SPI (SDIO)
- JST SH 4-pin connector (GND / 3V / TX / RX)
- 5 V and 3.3 V power outputs
- 1 × QWIIC interface

## Specifications

| Feature | Specification |
| :------------------------------: | :------------------------------: |
| MCU | ESP32-C6-MINI-1 |
| Flash | 4 MB |
| Battery IC | TP4065 |
| Wi-Fi | Wi-Fi 6 (2.4 GHz 802.11ax) |
| Bluetooth | Bluetooth 5.0 LE |
| 802.15.4 | Thread / Zigbee |
| Power | 5 V / 500 mA |
| Expansion | 1 × QWIIC |
| Buttons | RESET + BOOT |
| Mounting Holes | 1 × M2 |

## Pinout

<img src="/products/t7-series/t7-c6/index/image/t7_c6_3.jpg" alt="T7-C6 pin diagram" width=100%>

### Pin Mapping

#### QWIIC (UART)

| QWIIC    | TX     | RX     |
| :------: | :----: | :----: |
| ESP32-C6 | GPIO16 | GPIO17 |

The V1.1 diagram labels the four-pin connector GND, 3V, TX and RX. The V1.0 schematic also connects it to TXD0 and RXD0 and shows no SDA or SCL assignment.

#### SDIO

| SDIO     | CMD    | CLK    | D0     | D1     | D2     | D3     |
| :------: | :----: | :----: | :----: | :----: | :----: | :----: |
| ESP32-C6 | GPIO18 | GPIO19 | GPIO20 | GPIO21 | GPIO22 | GPIO23 |

#### FSPI

| FSPI     | CS2    | CS3    | CS4    | CS5    |
| :------: | :----: | :----: | :----: | :----: |
| ESP32-C6 | GPIO18 | GPIO19 | GPIO20 | GPIO21 |

GPIO18 through GPIO21 have alternate SDIO and FSPI functions.

#### ADC (V1.1 Headers)

| ADC1     | CH0   | CH1   | CH3   | CH4   | CH5   | CH6   |
| :------: | :---: | :---: | :---: | :---: | :---: | :---: |
| ESP32-C6 | GPIO0 | GPIO1 | GPIO3 | GPIO4 | GPIO5 | GPIO6 |

#### JTAG

| JTAG     | MTMS  | MTDI  | MTCK  | MTDO  |
| :------: | :---: | :---: | :---: | :---: |
| ESP32-C6 | GPIO4 | GPIO5 | GPIO6 | GPIO7 |

#### Battery Measurement (V1.0)

| Battery  | ADC   |
| :------: | :---: |
| ESP32-C6 | GPIO2 |

#### USB (V1.0)

| USB      | D−     | D+     |
| :------: | :----: | :----: |
| ESP32-C6 | GPIO12 | GPIO13 |

The V1.1 headers also expose GPIO8, GPIO14, GPIO15, RST, 3V3, 5V and GND. The diagram does not specify a PWM output pin.

## Dimensions

<!-- Pending verification. Add authoritative product information here. -->

## Package Contents

- **H723 configuration**
  - 1 × T7-C6
  - 1 × antenna
  - 2 × pins
  - 1 × power cable
- **H723-01 configuration**
  - 1 × T7-C6
  - 2 × pins
  - 1 × power cable

![Packaging contents image 1](/products/t7-series/t7-c6/index/image/package-contents-1.jpg)

![Packaging contents image 2](/products/t7-series/t7-c6/index/image/package-contents-2.jpg)

## Schematic

* [T7-C6 V1.0 Schematic](/products/t7-series/t7-c6/index/hardware/T7-C6_V1.0.pdf)

## Datasheets

* [TP4065 Datasheet](/datasheet/TP4065-4.2V-SOT25-R.pdf)

## Software Development

* [T7-C6 GitHub Repository](https://github.com/Xinyuan-LilyGO/T7-c6)

## FAQ

## Changelog

| Version | Release Date | Update Description |
| :-----: | :----------: | :----------------: |
| T7-C6 V1.0 | — | Initial version |
