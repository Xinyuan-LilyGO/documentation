---
title: T-Dongle-S3-Plus
show_source: false
tags: ESP32-S3, USB Dongle, TFT, Wi-Fi, Bluetooth, PSRAM, APA102, TF Card, PDM, IR
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t-dongle-s3-plus" />
<SkuBadge sku="K274-SSR" />

<ImageGallery :columns="3" :images="[
  { src: '/products/t-dongle-series/t-dongle-s3-plus/index/image/t-dongle-s3-plus-1.png', alt: 'T-Dongle-S3-Plus product image' },
]" />

## Overview

T-Dongle-S3-Plus is the enhanced version in the T-Dongle-S3 series. It uses an ESP32-S3 MCU with 16MB Quad-SPI Flash, 8MB OPI PSRAM, and 512KB SRAM. Compared with the standard T-Dongle-S3, the Plus version adds a PDM microphone, IR transmitter, optional I2C security chip, while keeping the 0.96-inch ST7735 SPI color display, APA102 RGB LED, TF card slot, QWIIC connector, and USB Type-A dongle form factor.

## Quick Start

> See the same-directory [Quick Start Guide](quick-start.md) for detailed steps.


| Example | PlatformIO/Arduino | ESP-IDF | Description |
| :-----: | :----------------: | :-----: | :---------: |
| [T-Dongle-S3](https://github.com/Xinyuan-LilyGO/T-Dongle-S3) | ✓ | | Plus, display, TF card, LED, PDM, IR, QWIIC examples |

<ProductFirmwareFlasher />

### Example Applications

<!-- Pending verification: add authoritative examples or mark this platform not applicable. -->

### PlatformIO

1. Install [Visual Studio Code](https://code.visualstudio.com/) and [PlatformIO IDE](https://platformio.org/)
2. Clone and open the official repository:

```bash
git clone https://github.com/Xinyuan-LilyGO/T-Dongle-S3.git
```

3. Select the Plus environment and example in `platformio.ini`
4. Click **Build**, plug in the device, then click **Upload**

### Arduino

| Arduino IDE Setting | Value |
| :-----------------: | :---: |
| Board | **ESP32S3 Dev Module** |
| USB CDC On Boot | Enable |
| CPU Frequency | 240MHz (WiFi) |
| Flash Mode | QIO 80MHz |
| Flash Size | **16MB (128Mb)** |
| Partition Scheme | **16M Flash (3MB APP/9.9MB FATFS)** |
| PSRAM | **OPI PSRAM** |
| Upload Speed | 921600 |
| USB Mode | **Hardware CDC and JTAG** |

> **Note:** T-Dongle-S3-Plus has 8MB OPI PSRAM. Set PSRAM to **OPI PSRAM** in Arduino IDE.

### Development Platforms

<!-- Pending verification: list supported development platforms or mark them not applicable. -->


## Related Videos

<!-- Pending verification. Add authoritative product information here. -->

## Key Features

- ESP32-S3 MCU, Wi-Fi 802.11 b/g/n + Bluetooth 5 LE
- 16MB Quad-SPI Flash, 8MB OPI PSRAM, 512KB SRAM
- USB Type-A dongle form factor
- 0.96-inch ST7735 SPI color display, 160 × 80 resolution
- APA102 RGB LED
- TF card slot using SDMMC pins
- PDM microphone
- IR transmitter
- Optional I2C security chip
- QWIIC connector configured for serial port function by default

## Specifications

| Parameter | Value |
| --- | --- |
| MCU | ESP32-S3 |
| Flash | 16MB (Quad-SPI) |
| PSRAM | 8MB (OPI PSRAM) |
| SRAM | 512KB |
| Wireless | Wi-Fi 802.11 b/g/n, Bluetooth 5 LE |
| Display | 0.96-inch ST7735 (SPI), 160 × 80 |
| RGB LED | APA102 × 1 |
| Storage | TF card slot |
| Microphone | PDM microphone |
| Infrared | IR transmitter |
| Security Chip | Optional I2C security chip |
| USB Input Voltage | 4.8V ~ 5.5V |
| USB Max Current | 800mA |
| USB | USB Type-A plug |
| QWIIC | Serial port function by default; add external pull-up resistors for I2C |

## Pinout

<!-- Pending verification: add the authoritative pin diagram. -->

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

#### Microphone

| PDM      | CLK   | DATA  |
| :------: | :---: | :---: |
| ESP32-S3 | GPIO9 | GPIO8 |

#### Infrared

| IR       | IR    |
| :------: | :---: |
| ESP32-S3 | GPIO7 |

#### Secure Element (Encrypted Version Only)

| ATECC508A | SDA    | SCL    |
| :-------: | :----: | :----: |
| ESP32-S3  | GPIO11 | GPIO10 |

## Dimensions

<!-- Pending verification. Add authoritative product information here. -->

## Package Contents


![Packaging contents image 1](/products/t-dongle-series/t-dongle-s3-plus/index/image/package-contents-1.jpg)

![Packaging contents image 2](/products/t-dongle-series/t-dongle-s3-plus/index/image/package-contents-2.jpg)

![Packaging contents image 3](/products/t-dongle-series/t-dongle-s3-plus/index/image/package-contents-3.jpg)

![Packaging contents image 4](/products/t-dongle-series/t-dongle-s3-plus/index/image/package-contents-4.jpg)


## Schematic

- [T-Dongle-S3-Plus Schematic](/products/t-dongle-series/t-dongle-s3-plus/index/hardware/T-Dongle-S3-Plus.pdf)

## Datasheets

- [ST7735 Display Datasheet](/datasheet/ST7735_Datasheet.pdf)
- [APA102 Datasheet](/datasheet/APA102-2020-256-6A.pdf)

## Software Development

- [T-Dongle-S3 GitHub Repository](https://github.com/Xinyuan-LilyGO/T-Dongle-S3)
## FAQ

## Changelog

<!-- Pending verification. Add authoritative product information here. -->
| Version | Release Date | Update Description |
| :-----: | :----------: | :----------------: |
| — | — | Pending verification against authoritative product information. |
## QWIIC Connector

The QWIIC connector is configured for serial port function by default. To use it for I2C, add pull-up resistors to the external sensor.



## Encryption Chip Note

The encrypted version may include an ATECC508A. To prevent the chip from being locked, the factory only performs I2C probing to confirm that the encryption chip responds normally. It does not configure or read/write the ATECC508A. Once configured, the chip is locked by its inherent configuration, so make sure you understand the process before changing it.
