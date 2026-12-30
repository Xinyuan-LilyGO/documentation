---
title: T-Halow
show_source: false
tags: ESP32-S3, WiFi-HaLow, 802.11ah, Camera, IoT, Long Range
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t-halow" />
<SkuBadge sku="H766" />
<SkuBadge sku="H765-01" />
<SkuBadge sku="H765" />
<ImageGallery :columns="3" :images="[
  { src: '/products/t-halow-series/t-halow/index/image/t-halow-1.jpg', alt: 'T-Halow front view' },
  { src: '/products/t-halow-series/t-halow/index/image/t-halow-2.jpg', alt: 'T-Halow physical image' },
  { src: '/products/t-halow-series/t-halow/index/image/t-halow-pin.jpg', alt: 'T-Halow pin diagram' }
]" />

## Overview

T-Halow is a long-range IoT development board based on **ESP32-S3** (16 MB Flash, 8 MB PSRAM). Integrates the **TX-AH Wi-Fi HaLow (802.11ah)** module (730–950 MHz), OV2640/OV5640 DVP camera (up to 5 MP), **RJ45 Ethernet** port, TF card slot, and 18650 battery support. Wi-Fi HaLow provides sub-GHz long-range wireless connectivity with up to several kilometers range and better wall penetration than 2.4 GHz Wi-Fi. Suitable for security monitoring, agricultural telemetry, and industrial IoT gateways. 113 × 33 mm.

> T-Halow has two hardware versions. Please refer to the [VER1](https://github.com/Xinyuan-LilyGO/T-Halow/blob/master/docs/ver1/readme.md) or [VER2](https://github.com/Xinyuan-LilyGO/T-Halow/blob/master/docs/ver2/readme.md) documentation depending on your hardware. Both versions use the same [AT Command Set](https://github.com/Xinyuan-LilyGO/T-Halow/blob/master/docs/AT_cmd.md).

## Quick Start

> See the same-directory [Quick Start Guide](quick-start.md) for detailed steps.

<ProductFirmwareFlasher />

### Example Applications

| Example | PlatformIO/Arduino | ESP-IDF | Description |
| :-----: | :----------------: | :-----: | :---------: |
| [T-Halow Examples](https://github.com/Xinyuan-LilyGO/T-Halow) | ✓ | | Camera, HaLow, Ethernet examples |

### PlatformIO

1. Install [Visual Studio Code](https://code.visualstudio.com/) and [Python](https://www.python.org/)
2. Search for and install the **PlatformIO IDE** extension in VS Code
3. Clone the [T-Halow](https://github.com/Xinyuan-LilyGO/T-Halow) repository
4. Open `platformio.ini`, uncomment the desired example under `[platformio]`, press `Ctrl+S`
5. Click **✓** to compile, click **→** to upload

### Arduino

1. Install [Arduino IDE](https://www.arduino.cc/en/software)
2. Add ESP32 boards URL: `https://raw.githubusercontent.com/espressif/arduino-esp32/gh-pages/package_esp32_index.json`
3. Copy `T-Halow/lib/` contents to your Arduino libraries folder
4. In **Tools** → **Board**, configure:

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

5. Click **Upload**

### Development Platforms

1. [PlatformIO](https://platformio.org/) — Recommended
2. [Arduino IDE](https://www.arduino.cc/en/software)
3. [ESP-IDF](https://www.espressif.com/en/products/sdks/esp-idf)


## Related Videos

- [T-Halow setup guide](https://www.youtube.com/watch?v=vBQ7ZstuEPk)
- [How to set up bridge mode on T-Halow](https://www.youtube.com/watch?v=NAkRoxhzuro)
- [Communication between multiple T-Halow devices](https://www.youtube.com/watch?v=nM2GE8Imshc)

## Key Features

- ESP32-S3 dual-core LX7 @ 240 MHz, 16 MB Flash, 8 MB PSRAM, Wi-Fi + BT 5.0
- TX-AH Wi-Fi HaLow (802.11ah) module, 730–950 MHz, up to 32.5 Mbps, km-range
- OV2640 (2 MP) / OV5640 (5 MP) DVP camera support
- RJ45 Ethernet, TF card, 18650 battery support with ADC monitoring
- 113 × 33 mm

## Specifications

| Feature | Specification |
| :------------------------------: | :------------------------------: |
| MCU | ESP32-S3 @ Dual-core LX7, 240 MHz |
| Flash | 16 MB |
| PSRAM | 8 MB |
| Wi-Fi | 2.4 GHz 802.11 b/g/n |
| Bluetooth | Bluetooth 5.0 LE |
| Wi-Fi HaLow | TX-AH (802.11ah), 730–950 MHz |
| Camera | OV2640 (2 MP) / OV5640 (5 MP) DVP |
| Ethernet | RJ45 (replaceable firmware) |
| Storage | TF card slot |
| USB | 1 × Type-C (5 V/500 mA) |
| Battery | 18650 (with ADC monitoring) |
| Dimensions | 113 × 33 mm |

## Pinout

<img src="/products/t-halow-series/t-halow/index/image/t-halow-pin.jpg" alt="T-Halow pin diagram" width=100%>

### Pin Mapping

#### Camera

| OV2640 / OV5640 | SIOC  | SIOD  | HREF   | PCLK   | MCLK  | VSYNC  | RESET  | Data2  | Data3  | Data4  | Data5  | Data6  | Data7  | Data8  | Data9 |
| :-------------: | :---: | :---: | :----: | :----: | :---: | :----: | :----: | :----: | :----: | :----: | :----: | :----: | :----: | :----: | :---: |
| ESP32-S3        | GPIO4 | GPIO5 | GPIO17 | GPIO12 | GPIO8 | GPIO16 | GPIO18 | GPIO14 | GPIO47 | GPIO48 | GPIO21 | GPIO13 | GPIO11 | GPIO10 | GPIO9 |

The camera data lines are labeled Data2 through Data9. Data0 and Data1 remain unassigned pending verification.

#### TF Card (SPI)

| TF       | CS     | SCK    | MOSI   | MISO   |
| :------: | :----: | :----: | :----: | :----: |
| ESP32-S3 | GPIO39 | GPIO41 | GPIO40 | GPIO42 |

#### Battery

| Battery  | ADC   |
| :------: | :---: |
| ESP32-S3 | GPIO3 |

#### UART

| UART     | TX     | RX     |
| :------: | :----: | :----: |
| ESP32-S3 | GPIO43 | GPIO44 |

## Dimensions

<!-- Pending verification. Add authoritative product information here. -->

## Package Contents


> **Pending verification:** No package list is recorded in this repository snapshot.

## Schematic

* [T-Halow V1.0 (Version 1) Schematic](/products/t-halow-series/t-halow/index/hardware/T-Halow-V1.0-24-08-23-Version1.pdf)
* [T-Halow V1.0 (Version 2) Schematic](/products/t-halow-series/t-halow/index/hardware/T-Halow-V1.0-24-04-16-Version2.pdf)

## Datasheets

* [ESP32-S3 Datasheet](/datasheet/esp32-s3_datasheet_en.pdf)
* [TX-AH Module Resources](/datasheet/泰芯802.11ah%20TX-AH-Rx00P系列模组技术规格书_V6.9.pdf)

## Software Development

* [T-Halow GitHub Repository](https://github.com/Xinyuan-LilyGO/T-Halow)

### Dependent Libraries

* (Managed via PlatformIO — see `platformio.ini`)

## FAQ

* **Q. Which version of T-Halow do I have?**
  A. VER1 was released 2023-08-23, VER2 on 2024-04-16. Check the PCB or refer to the version table in the [GitHub README](https://github.com/Xinyuan-LilyGO/T-Halow).

* **Q. How do I enter download mode?**
  A. Hold **BOOT**, press **RST** once, release RST while still holding BOOT, then start the upload.

* **Q. How do I flash TX-AH module firmware?**
  A. Use the downloader tool or ESP32 flash_download_tool — see [firmware flashing documentation](https://github.com/Xinyuan-LilyGO/T-Halow/blob/master/docs).

## Changelog

| Version | Release Date | Update Description |
| :-----: | :----------: | :----------------: |
| T-Halow VER1 | 2023-08-23 | Initial version |
| T-Halow VER2 | 2024-04-16 | Updated pairing method |
