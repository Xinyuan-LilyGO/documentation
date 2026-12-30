---
title: T-Relay
show_source: false
tags: ESP32, Relay, Wi-Fi, Bluetooth, IoT, Smart Home
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t-relay" />
<SkuBadge sku="H516" />

<ImageGallery :columns="3" :images="[
  { src: '/products/t-relay-series/t-relay/index/image/t-relay-1.jpg', alt: 'T-Relay front view' },
  { src: '/products/t-relay-series/t-relay/index/image/t-relay-2.jpg', alt: 'T-Relay back view' },
  { src: '/products/t-relay-series/t-relay/index/image/t-relay-3.jpg', alt: 'T-Relay dimensions' },
  { src: '/products/t-relay-series/t-relay/index/image/t-relay-info.jpg', alt: 'T-Relay specifications' },
]" />

## Overview

LILYGO T-Relay is an ESP32-based development board with integrated relay outputs. Powered by the **ESP32-WROVER-E** module (dual-core Xtensa LX6, 240 MHz), it combines Wi-Fi 4 (802.11 b/g/n) and Bluetooth 4.2 with **4 optocoupler-isolated relay channels** capable of switching up to 250 V AC / 10 A or 28 V DC / 10 A. The board accepts a wide 5–24 V DC power input, exposes spare GPIOs on a header, and is compatible with Tasmota, ESPHome, and other ESP32 firmware frameworks. Ideal for smart home automation, remote switching, and industrial control applications.

## Quick Start

> See the same-directory [Quick Start Guide](quick-start.md) for detailed steps.

<ProductFirmwareFlasher product-id="t-relay" />

### Example Applications

| Example | PlatformIO/Arduino | ESP-IDF | Description |
| :-----: | :----------------: | :-----: | :---------: |
| [LilyGo-T-Relay](https://github.com/Xinyuan-LilyGO/LilyGo-T-Relay) | ✓ | | Relay control, ESPHome, Tasmota examples |

### PlatformIO

1. Install [Visual Studio Code](https://code.visualstudio.com/) and [Python](https://www.python.org/)
2. Search for and install the **PlatformIO IDE** extension in VS Code
3. Open the `LilyGo-T-Relay` project folder
4. Open `platformio.ini` and select your example
5. Click **✓** to compile, connect via USB-C, click **→** to upload

> **Note:** The board cannot be flashed via USB without the LilyGO T-U2T USB-to-serial adapter. Use the T-U2T or another CP210x/CH340 adapter connected to the UART header.

### Arduino

1. Install [Arduino IDE](https://www.arduino.cc/en/software)
2. Install [Arduino ESP32](https://docs.espressif.com/projects/arduino-esp32/en/latest/)
3. In **Tools** → **Board**, select **ESP32 Wrover Module**
4. Set **Partition Scheme** to **Huge APP (3MB No OTA/1MB SPIFFS)**
5. Set **PSRAM** to **Enabled**
6. Click **Upload**

### Development Platforms

<!-- Pending verification: list supported development platforms or mark them not applicable. -->


## Related Videos

<!-- Product promo videos and tutorial videos. -->

## Key Features

- ESP32-WROVER-E dual-core Xtensa LX6 @ 240 MHz, Wi-Fi + Bluetooth 4.2
- 4 optocoupler-isolated relay channels (HRS4H-S-DC5V)
- Relay contacts: 250 V AC / 10 A or 28 V DC / 10 A
- Wide input voltage: 5–24 V DC
- 4 MB Flash, 8 MB PSRAM
- Blue LED status indicator per relay channel
- All spare GPIOs broken out on a pin header
- Compatible with Tasmota, ESPHome, ESPEasy

## Specifications

| Parameter | Value |
| --- | --- |
| SOC | ESP32-WROVER-E (Xtensa dual-core LX6, 240 MHz) |
| Flash | 4 MB |
| PSRAM | 8 MB |
| Wireless | Wi-Fi 802.11 b/g/n, Bluetooth 4.2 |
| Relay Channels | 4 |
| Relay Rating | 250 V AC / 10 A, 28 V DC / 10 A |
| Input Voltage | 5–24 V DC |
| Logic Voltage | 3.3 V |
| USB | USB-C (power only; serial via T-U2T adapter) |
| Dimensions | <!-- PCB dimensions --> |
| Weight | <!-- Weight --> |

![T-Relay Specifications](/products/t-relay-series/t-relay/index/image/t-relay-info.jpg)

## Pinout
![T-Relay pinout](/products/t-relay-series/t-relay/index/image/t-relay-pinout.jpg)

### Pin Mapping

#### Relay outputs


| Relay | K1 | K2 | K3 | K4 |
| :------: | :----: | :----: | :----: | :----: |
| ESP32 | GPIO21 | GPIO19 | GPIO18 | GPIO5 |

<!-- Pending verification: explain shared buses, power-enable pins, and reserved pins. -->

## Dimensions

<!-- PCB and enclosure dimension diagrams. -->

## Package Contents


> **Pending verification:** No package list is recorded in this repository snapshot.

## Schematic

- [T-Relay 4-channel ESP32 schematic](/products/t-relay-series/t-relay/index/hardware/T_Relay4_ESP32.pdf)

## Datasheets

<!-- Links to SOC and peripheral datasheets. -->

## Software Development

- [LilyGo-T-Relay GitHub Repository](https://github.com/Xinyuan-LilyGO/LilyGo-T-Relay)

### Tasmota

- [T-Relay Tasmota Template](https://templates.blakadder.com/lilygo_T-Relay.html)

## FAQ

## Changelog

| Version | Date | Notes |
| --- | --- | --- |
| V1.0 | | Initial release |
