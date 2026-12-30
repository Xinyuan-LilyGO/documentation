---
title: T7-C5
show_source: false
tags: ESP32-C5, WiFi6, 5GHz, Thread, Zigbee, Bluetooth5, IoT
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t7-c5" />
<SkuBadge sku="H723-01-A" />

<ImageGallery :columns="3" :images="[
  { src: '/products/t7-series/t7-c5/index/image/t7-c5-1.jpg', alt: 'T7-C5 front view' },
  { src: '/products/t7-series/t7-c5/index/image/t7-c5-2.jpg', alt: 'T7-C5 back view' },
  { src: '/products/t7-series/t7-c5/index/image/t7-c5-3.jpg', alt: 'T7-C5 dimensions' },
]" />

## Overview

LILYGO T7-C5 is a development board based on the **ESP32-C5-MINI-1** module — Espressif's first chip supporting **dual-band Wi-Fi 6 (802.11ax) at both 2.4 GHz and 5 GHz**, plus Bluetooth 5 and IEEE 802.15.4 (Thread/Zigbee). With 4 MB Flash, USB-C, and a compact form factor, it is designed for next-generation smart home and industrial IoT applications requiring high-throughput wireless connectivity and multi-protocol support.

## Quick Start

> See the same-directory [Quick Start Guide](quick-start.md) for detailed steps.

<ProductFirmwareFlasher product-id="t7-c5" />

### Example Applications

| Example | PlatformIO/Arduino | ESP-IDF | Description |
| :-----: | :----------------: | :-----: | :---------: |
| [LilyGo-T7-C5](https://github.com/Xinyuan-LilyGO/T7-C5) | ✓ | ✓ | Wi-Fi 6, BLE, Thread/Zigbee examples |

### PlatformIO

<!-- Pending verification: add the PlatformIO configuration or mark this platform not applicable. -->

### Arduino

1. Install [Arduino IDE](https://www.arduino.cc/en/software)
2. Install ESP32 Arduino core (v3.x or later, which includes ESP32-C5 support)
3. In **Tools → Board**, select **ESP32C5 Dev Module**
4. Click **Upload**

### Development Platforms

<!-- Pending verification: list supported development platforms or mark them not applicable. -->

### ESP-IDF

1. Install [ESP-IDF](https://docs.espressif.com/projects/esp-idf/en/latest/) v5.3 or later
2. Set target: `idf.py set-target esp32c5`
3. Build and flash: `idf.py build flash`

## Related Videos

<!-- Pending verification. Add authoritative product information here. -->

## Key Features

- ESP32-C5-MINI-1 @ 240 MHz, RISC-V single-core
- Dual-band Wi-Fi 6 (802.11ax): 2.4 GHz + 5 GHz
- Bluetooth 5 (LE)
- IEEE 802.15.4 (Thread / Zigbee)
- 4 MB Flash
- USB-C for power and programming
- Onboard ceramic antenna

## Specifications

| Parameter | Value |
| --- | --- |
| MCU | ESP32-C5-MINI-1, RISC-V @ 240 MHz |
| Flash | 4 MB |
| Wi-Fi | 2.4 GHz + 5 GHz, 802.11ax (Wi-Fi 6) |
| Bluetooth | Bluetooth 5 (LE) |
| 802.15.4 | Thread / Zigbee |
| USB | 1 × USB-C |

![T7-C5 Specifications](/products/t7-series/t7-c5/index/image/t7-c5-info.jpg)

## Pinout

<img src="/products/t7-series/t7-c5/index/image/t7-c5-pinout.jpg" alt="T7-C5 pin diagram" width=100%>

### Pin Mapping

#### QWIIC (I2C)

| QWIIC    | SDA   | SCL   |
| :------: | :---: | :---: |
| ESP32-C5 | GPIO3 | GPIO2 |

#### UART

| UART     | TX     | RX     |
| :------: | :----: | :----: |
| ESP32-C5 | GPIO11 | GPIO12 |

The UART connector is labeled GND, 3V, TX and RX from left to right. QWIIC pins 1 through 4 are GND, 3V3, SDA and SCL.

#### SDIO

| SDIO     | CLK   | D0    |
| :------: | :---: | :---: |
| ESP32-C5 | GPIO9 | GPIO8 |

#### ADC

| ADC1     | CH0   | CH1   | CH2   | CH3   | CH4   | CH5   |
| :------: | :---: | :---: | :---: | :---: | :---: | :---: |
| ESP32-C5 | GPIO1 | GPIO0 | GPIO3 | GPIO4 | GPIO5 | GPIO6 |

#### Headers

In the rear view above, the left header reads GPIO9, GPIO27, GPIO26, GPIO25, GPIO24, GPIO23, GND, 5V, GPIO15 and GPIO8 from top to bottom. The right header reads EN, GPIO3, GPIO4, GPIO5, GPIO6, GPIO0, GPIO1, 3V3, GPIO7 and GPIO10.

## Dimensions

<!-- Pending verification. Add authoritative product information here. -->

## Package Contents

- 1 × T7-C5
- 2 × pins
- 1 × power cable


![Packaging contents image 1](/products/t7-series/t7-c5/index/image/package-contents-1.jpg)

## Schematic

<!-- Pending verification. Add authoritative product information here. -->

## Datasheets

<!-- Pending verification. Add authoritative product information here. -->

## Software Development

* [LilyGo-T7-C5 GitHub Repository](https://github.com/Xinyuan-LilyGO/T7-C5)

## FAQ

* **Q. What is the advantage of Wi-Fi 6 (802.11ax)?**
  A. Wi-Fi 6 offers higher throughput, lower latency, and better performance in dense wireless environments compared to Wi-Fi 4 (802.11n).

* **Q. Does it support 5 GHz networks?**
  A. Yes. The ESP32-C5 is the first ESP32 chip with dual-band Wi-Fi including 5 GHz support.

## Changelog

| Version | Date | Notes |
| --- | --- | --- |
| V1.0 | | Initial release |
