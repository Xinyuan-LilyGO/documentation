---
title: T-Dongle-S3-Dual
show_source: false
tags: ESP32-S3, USB Dongle, Dual MCU, TFT, Wi-Fi, Bluetooth, APA102, TF Card
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t-dongle-s3" />
<SkuBadge sku="K194-B" />

<ImageGallery :columns="3" :images="[
  { src: '/products/t-dongle-series/t-dongle-s3-dual/index/image/t-dongle-s3-dual-1.png', alt: 'T-Dongle-S3-Dual product image' },
]" />

## Overview

T-Dongle-S3-Dual is the dual ESP32-S3 version in the T-Dongle-S3 series, using a USB Type-A dongle form factor. It integrates two ESP32-S3 MCUs. Each MCU has 16MB Quad-SPI Flash and 512KB SRAM, with no PSRAM. Onboard peripherals include APA102 RGB LED, TF card slot, and BOOT button. It is suitable for dual-MCU communication, USB gadgets, portable displays, and wireless IoT experiments.

## Quick Start

> See the same-directory [Quick Start Guide](quick-start.md) for detailed steps.


| Example | PlatformIO/Arduino | ESP-IDF | Description |
| :-----: | :----------------: | :-----: | :---------: |
| [T-Dongle-S3](https://github.com/Xinyuan-LilyGO/T-Dongle-S3) | ✓ | | Dual, display, TF card, LED, QWIIC examples |

<ProductFirmwareFlasher />

### Example Applications

<!-- Pending verification: add authoritative examples or mark this platform not applicable. -->

### PlatformIO

1. Install [Visual Studio Code](https://code.visualstudio.com/) and [PlatformIO IDE](https://platformio.org/)
2. Clone and open the official repository:

```bash
git clone https://github.com/Xinyuan-LilyGO/T-Dongle-S3.git
```

3. Select the Dual environment and example in `platformio.ini`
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
| PSRAM | **Disabled** |
| Upload Speed | 921600 |
| USB Mode | **Hardware CDC and JTAG** |

> **Note:** Both ESP32-S3 MCUs on T-Dongle-S3-Dual have no PSRAM. Set PSRAM to **Disabled** in Arduino IDE.

### Development Platforms

<!-- Pending verification: list supported development platforms or mark them not applicable. -->


## Related Videos

<!-- Pending verification. Add authoritative product information here. -->

## Key Features

- Dual ESP32-S3 MCUs
- 16MB Quad-SPI Flash and 512KB SRAM per MCU, no PSRAM
- USB Type-A dongle form factor
- APA102 RGB LED
- TF card slot using SDMMC pins
- BOOT button for custom functions or download mode

## Specifications

| Parameter | Value |
| --- | --- |
| MCU | ESP32-S3 × 2 |
| Flash | 16MB (Quad-SPI) × 2 |
| SRAM | 512KB × 2 |
| PSRAM | No PSRAM |
| Wireless | Wi-Fi 802.11 b/g/n, Bluetooth 5 LE |
| RGB LED | APA102 × 1 |
| Storage | TF card slot |
| USB Input Voltage | 4.8V ~ 5.5V |
| USB Max Current | 1000mA |
| USB | USB Type-A plug |

## Pinout

<!-- Pending verification: add the authoritative pin diagram. -->

### Pin Mapping

#### RGB LED

| APA102            | DIN    | CLK    |
| :---------------: | :----: | :----: |
| ESP32-S3 (Core 1) | GPIO40 | GPIO39 |
| ESP32-S3 (Core 2) | GPIO40 | GPIO39 |

The two ESP32-S3 chips are independent. Identical GPIO numbers in different rows refer to pins on separate controllers.

#### TF Card (SDMMC)

| SDMMC             | D0     | D1     | D2     | D3     | CLK    | CMD    |
| :---------------: | :----: | :----: | :----: | :----: | :----: | :----: |
| ESP32-S3 (Core 1) | GPIO14 | GPIO17 | GPIO21 | GPIO18 | GPIO12 | GPIO16 |

#### Button

| Button            | BOOT  |
| :---------------: | :---: |
| ESP32-S3 (Core 1) | GPIO0 |

## Dimensions

<!-- Pending verification. Add authoritative product information here. -->

## Package Contents


![Packaging contents image 1](/products/t-dongle-series/t-dongle-s3-dual/index/image/package-contents-1.jpg)

![Packaging contents image 2](/products/t-dongle-series/t-dongle-s3-dual/index/image/package-contents-2.jpg)

![Packaging contents image 3](/products/t-dongle-series/t-dongle-s3-dual/index/image/package-contents-3.jpg)

![Packaging contents image 4](/products/t-dongle-series/t-dongle-s3-dual/index/image/package-contents-4.jpg)


## Schematic

- [T-Dongle-S3-Dual Schematic](/products/t-dongle-series/t-dongle-s3-dual/index/hardware/T-Dongle-DualS3.pdf)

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
