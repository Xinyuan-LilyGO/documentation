---
title: T-ETH Elite
show_source: false
tags: ESP32-S3, Ethernet, PoE, W5500, LoRa, IoT
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t-eth-elite-1?variant=44498204983477" />
<SkuBadge sku="H744" />

<ImageGallery :columns="3" :images="[
  { src: '/products/t-eth-series/t-eth-elite/index/image/t-eth-elite-1.jpg', alt: 'T-ETH Elite front view' },
  { src: '/products/t-eth-series/t-eth-elite/index/image/t-eth-elite-2.jpg', alt: 'T-ETH Elite physical image' },
  { src: '/products/t-eth-series/t-eth-elite/index/image/t-eth-elite-3.jpg', alt: 'T-ETH Elite pin diagram' }
]" />

## Overview

T-ETH Elite is a high-performance IoT development board based on **ESP32-S3R8** (16 MB Flash, 8 MB PSRAM). Integrates **W5500 Ethernet** controller and **PoE (IEEE 802.3af Class 0, 36–57 V)**, **40-PIN GPIO** (Raspberry Pi compatible), TF card slot (SPI), USB OTG (Type-C), and UART. Supports hybrid wired/wireless networking (Wi-Fi + BT + Ethernet). Stackable with expansion boards: LoRa gateway (SX1302), LoRa end node, and LTE modules. 50 × 67 × 17 mm.

## Quick Start

> See the same-directory [Quick Start Guide](quick-start.md) for detailed steps.

<ProductFirmwareFlasher product-id="t-eth-elite-1" />

### Example Applications

| Example | PlatformIO/Arduino | ESP-IDF | Description |
| :-----: | :----------------: | :-----: | :---------: |
| [T-ETH-Series Examples](https://github.com/Xinyuan-LilyGO/LilyGO-T-ETH-Series) | ✓ | | Ethernet, LoRa gateway, LTE examples |

### PlatformIO

1. Install [Visual Studio Code](https://code.visualstudio.com/) and [Python](https://www.python.org/)
2. Search for and install the **PlatformIO IDE** extension in VS Code
3. Clone the [LilyGO-T-ETH-Series](https://github.com/Xinyuan-LilyGO/LilyGO-T-ETH-Series) repository
4. Open `platformio.ini` and uncomment the desired example
5. Click **✓** to compile, click **→** to upload

### Arduino

1. Install [Arduino IDE](https://www.arduino.cc/en/software)
2. Add ESP32 boards URL: `https://raw.githubusercontent.com/espressif/arduino-esp32/gh-pages/package_esp32_index.json`
3. In **Tools** → **Board**, configure:

| Arduino IDE Setting | Value |
| :-----------------: | :---: |
| Board | **ESP32S3 Dev Module** |
| Upload Speed | 921600 |
| USB Mode | **Hardware CDC and JTAG** |
| USB CDC On Boot | **Disabled** |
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

1. [PlatformIO](https://platformio.org/)
2. [Arduino IDE](https://www.arduino.cc/en/software)
3. [MicroPython](https://micropython.org/)


## Related Videos

- [T-ETH Elite product video](https://www.youtube.com/watch?v=NyL87WWntP4)

## Key Features

- ESP32-S3R8 dual-core LX7 @ 240 MHz, 16 MB Flash, 8 MB PSRAM, Wi-Fi + BT 5.0
- W5500 Ethernet + PoE (IEEE 802.3af Class 0, 36–57 V input)
- 40-PIN GPIO (Raspberry Pi compatible layout)
- Stackable expansion: LoRa gateway (SX1302/SX1262/SX1276), LoRa end node, LTE (4G/5G)
- TF card (SPI), USB OTG, 50 × 67 × 17 mm, 4 × M2.5 mounting holes

## Specifications

| Feature | Specification |
| :------------------------------: | :------------------------------: |
| MCU | ESP32-S3R8 @ Dual-core LX7, 240 MHz |
| Flash | 16 MB |
| PSRAM | 8 MB (Octal SPI) |
| Wi-Fi | 2.4 GHz 802.11 b/g/n |
| Bluetooth | Bluetooth 5.0 LE |
| Ethernet | W5500 (TCP/UDP/IPv4) |
| PoE | IEEE 802.3af Class 0, 36–57 V |
| GPIO | 40-PIN (Raspberry Pi compatible) |
| Storage | TF card slot (SPI) |
| USB | 1 × Type-C (USB + OTG) |
| Buttons | RESET + BOOT + OTG switch + GPIO38 |
| Mounting Holes | 4 × M2.5 |
| Dimensions | 50 × 67 × 17 mm |

## Pinout

<img src="/products/t-eth-series/t-eth-elite/index/image/t-eth-elite-3.jpg" alt="T-ETH Elite pin diagram" width=100%>

### Pin Mapping

#### Ethernet

| W5500    | MISO   | MOSI   | SCLK   | CS     | INT    | RST   | ADDR  |
| :------: | :----: | :----: | :----: | :----: | :----: | :---: | :---: |
| ESP32-S3 | GPIO47 | GPIO21 | GPIO48 | GPIO45 | GPIO14 | -1    | GPIO1 |

ETH_RST is marked -1 in the diagram and has no assigned GPIO.

#### microSD Card

| microSD  | MISO  | MOSI   | SCLK   | CS     |
| :------: | :---: | :----: | :----: | :----: |
| ESP32-S3 | GPIO9 | GPIO11 | GPIO10 | GPIO12 |

#### Button

| Button   | User   |
| :------: | :----: |
| ESP32-S3 | GPIO38 |

The other controls are labeled RST, BOOT and OTG ON/OFF without GPIO numbers.

#### 40-Pin Expansion Header

With the board oriented as shown above, the two columns run from top to bottom in this order.

- **Left** 3V3, GPIO17, GPIO18, GPIO2, GND, GPIO41, GPIO40, GPIO42, 3V3, GPIO11, GPIO9, GPIO10, GND, GPIO8, GPIO16, GPIO7, GPIO6, DN, DP, GND.

- **Right** 5V, 5V, GND, TX, RX, GPIO1, GND, GPIO39, GPIO38, GND, GPIO12, BOOT, GPIO3, GPIO46, GND, GPIO15, GND, GPIO5, GPIO4, GPIO13.

## Dimensions

<!-- Pending verification. Add authoritative product information here. -->

## Package Contents


> **Pending verification:** No package list is recorded in this repository snapshot.

## Schematic

* [T-ETH-Elite Schematic](/products/t-eth-series/t-eth-elite/index/hardware/T-ETH-ELite.pdf)

## Datasheets

* [ESP32-S3 Datasheet](/datasheet/esp32-s3_datasheet_en.pdf)

## Software Development

* [LilyGO-T-ETH-Series GitHub Repository](https://github.com/Xinyuan-LilyGO/LilyGO-T-ETH-Series)

### Dependent Libraries

* [Adafruit_BME280_Library](https://github.com/adafruit/Adafruit_BME280_Library)
* [Adafruit_NeoPixel](https://github.com/adafruit/Adafruit_NeoPixel)
* [ETHClass2](https://github.com/Xinyuan-LilyGO/LilyGO-T-ETH-Series/blob/master/lib/ETHClass2)
* [LoRa](https://github.com/sandeepmistry/arduino-LoRa)
* [RadioLib](https://github.com/jgromes/RadioLib)
* [TFT_eSPI](https://github.com/Bodmer/TFT_eSPI)
* [TinyGPSPlus](https://github.com/mikalhart/TinyGPSPlus)
* [TinyGSM](https://github.com/vshymanskyy/TinyGSM)
* [U8g2](https://github.com/olikraus/u8g2)

## FAQ

* **Q. Why does my board keep failing to upload programs?**
  A. Hold down the **BOOT** button and try uploading again.

* **Q. What is the PoE input voltage range?**
  A. IEEE 802.3af Class 0, 36–57 V. Use a PoE-capable switch or injector.

* **Q. How do I configure the LoRa gateway?**
  A. Connect to the ESP32 hotspot (SSID: `LilyGo-Gateway`, password: `12345678`), open `192.168.4.1`, configure the frequency plan, NS host (e.g., TTN), and gateway ID, then click Apply and Restart.

## Changelog

| Version | Release Date | Update Description |
| :-----: | :----------: | :----------------: |
| T-ETH Elite V1.0 | — | Initial version |
