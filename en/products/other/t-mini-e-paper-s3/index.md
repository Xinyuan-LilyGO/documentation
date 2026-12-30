---
title: T-Mini E-Paper S3
show_source: false
tags: ESP32-S3, E-Paper, LoRa, Low Power, IoT
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t-mini-epaper-s3" />
<SkuBadge sku="H676-01" />
<SkuBadge sku="H676-02" />
<SkuBadge sku="H676-03" />
<ImageGallery :columns="3" :images="[
  { src: '/products/other/t-mini-e-paper-s3/index/image/t-mini-e-paper-s3-1.jpg', alt: 'T-Mini E-Paper S3 front view' },
  { src: '/products/other/t-mini-e-paper-s3/index/image/t-mini-e-paper-s3-2.jpg', alt: 'T-Mini E-Paper S3 physical image' },
  { src: '/products/other/t-mini-e-paper-s3/index/image/t-mini-e-paper-s3-pin.jpg', alt: 'T-Mini E-Paper S3 pin diagram' }
]" />

## Overview

T-Mini E-Paper S3 is a compact multifunctional development board based on **ESP32-S3FN4R2** (4 MB Flash, 2 MB QSPI PSRAM). Features a **1.02-inch E-Ink display** (128 × 80), **SX1262 LoRa** (868/915/923 MHz), **PCF85063ATL** RTC, TF card, QWIIC interface, and 18350 3.7 V battery. Suitable for remote IoT monitoring nodes, low-power information display tags, and portable data logging. 102 × 24.5 × 53 mm.

The PCB, enclosure, and MCU are shared across the sales options. Only the LoRa frequency changes, so these SKUs use this single document.

| Radio version | SKU |
| :-- | :-- |
| 868 MHz | `H676-01` |
| 915 MHz | `H676-02` |
| 433 MHz | `H676-03` |

## Quick Start

> See the same-directory [Quick Start Guide](quick-start.md) for detailed steps.

<ProductFirmwareFlasher product-id="t-mini-epaper-s3" />

### Example Applications

| Example | PlatformIO/Arduino | ESP-IDF | Description |
| :-----: | :----------------: | :-----: | :---------: |
| [Extension](https://github.com/Xinyuan-LilyGO/LilyGO-Mini-Epaper-S3) | ✓ | | LoRa expansion + RTC example |
| [Meun_Lora_Shield](https://github.com/Xinyuan-LilyGO/LilyGO-Mini-Epaper-S3) | ✓ | | Menu example with Meshtastic mode |
| [Meun](https://github.com/Xinyuan-LilyGO/LilyGO-Mini-Epaper-S3) | ✓ | | Menu interface example |
| [GxEPD_TF_Card_Example](https://github.com/Xinyuan-LilyGO/LilyGO-Mini-Epaper-S3) | ✓ | | TF card function example |
| [Hello_World_U8G2_Fonts](https://github.com/Xinyuan-LilyGO/LilyGO-Mini-Epaper-S3) | ✓ | | U8G2 font library example |
| [GxEPD_Example](https://github.com/Xinyuan-LilyGO/LilyGO-Mini-Epaper-S3) | ✓ | | E-Ink, SD card, and Wi-Fi test |
| [Partial_UpdateTest](https://github.com/Xinyuan-LilyGO/LilyGO-Mini-Epaper-S3) | ✓ | | E-Ink partial refresh test |

### PlatformIO

1. Install [Visual Studio Code](https://code.visualstudio.com/) and [Python](https://www.python.org/)
2. Search for and install the **PlatformIO IDE** extension in VS Code
3. Clone the [LilyGO-Mini-Epaper-S3](https://github.com/Xinyuan-LilyGO/LilyGO-Mini-Epaper-S3) repository
4. Open `platformio.ini`, under `[platformio]` uncomment the desired `default_envs` and `src_dir` line (keep only one active)
5. Click **✓** to compile, click **→** to upload

### Arduino

1. Install [Arduino IDE](https://www.arduino.cc/en/software)
2. Add ESP32 boards URL: `https://espressif.github.io/arduino-esp32/package_esp32_index.json`
3. Copy all directories from the project `lib` folder to your Arduino libraries folder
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
| Flash Size | **4MB (32Mb)** |
| Core Debug Level | None |
| Partition Scheme | **Default 4MB with spiffs (1.5MB APP/1.5MB SPIFFS)** |
| PSRAM | **QSPI PSRAM** |
| Arduino Runs On | Core 1 |
| Events Run On | Core 1 |

5. Click **Upload**

### Development Platforms

1. [PlatformIO](https://platformio.org/)
2. [Arduino IDE](https://www.arduino.cc/en/software)
3. [MicroPython](https://micropython.org/)


## Related Videos

- [Introducing the T-Mini E-Paper S3 low-power display board](https://www.youtube.com/watch?v=l7I-NLcHeAw)

## Key Features

- ESP32-S3FN4R2 @ 240 MHz, 4 MB Flash, 2 MB QSPI PSRAM, Wi-Fi + BT 5.0
- 1.02-inch E-Paper (128 × 80), SX1262 LoRa (868/915/923 MHz)
- PCF85063ATL RTC, TF card, QWIIC, 18350 3.7 V battery, 102 × 24.5 × 53 mm

## Specifications

| Feature | Specification |
| :------------------------------: | :------------------------------: |
| MCU | ESP32-S3FN4R2 @ Dual-core LX7 |
| Flash | 4 MB |
| PSRAM | 2 MB (QSPI) |
| Wi-Fi | 2.4 GHz 802.11 b/g/n |
| Bluetooth | Bluetooth 5.0 LE |
| Display | 1.02-inch E-Paper, 128 × 80 px |
| LoRa | SX1262 (868/915/923 MHz) |
| RTC | PCF85063ATL |
| Storage | TF card |
| USB | 1 × Type-C |
| Expansion | 1 × LoRa antenna, 1 × QWIIC |
| Buttons | RESET + BOOT + LEFT + RIGHT |
| Battery | 18350 3.7 V lithium |
| Mounting Holes | M1 × 4 |
| Dimensions | 102 × 24.5 × 53 mm |

## Pinout

<img src="/products/other/t-mini-e-paper-s3/index/image/t-mini-e-paper-s3-pin.jpg" alt="T-Mini E-Paper S3 pin diagram" width=100%>

### Pin Mapping

#### LoRa

| SX1262   | DIO1  | MISO  | CS    | SCK   | BUSY   | MOSI   | RST    |
| :------: | :---: | :---: | :---: | :---: | :----: | :----: | :----: |
| ESP32-S3 | GPIO5 | GPIO6 | GPIO7 | GPIO8 | GPIO16 | GPIO17 | GPIO21 |

#### TF Card

| microSD  | MISO   | MOSI   | CS     | SCK    |
| :------: | :----: | :----: | :----: | :----: |
| ESP32-S3 | GPIO38 | GPIO39 | GPIO40 | GPIO41 |

#### E-Paper Display (SPI)

| EPD      | BUSY   | RST    | DC     | CS     | SCLK   | MOSI   | EN     |
| :------: | :----: | :----: | :----: | :----: | :----: | :----: | :----: |
| ESP32-S3 | GPIO10 | GPIO11 | GPIO12 | GPIO13 | GPIO14 | GPIO15 | GPIO42 |

GPIO42 controls display power. The display has no MISO connection, so the example sets MISO to `-1`.

#### RTC

| PCF85063ATL | SCL   | SDA    |
| :---------: | :---: | :----: |
| ESP32-S3    | GPIO9 | GPIO18 |

#### Buttons

| Button   | BOOT  | RIGHT | LEFT  |
| :------: | :---: | :---: | :---: |
| ESP32-S3 | GPIO0 | GPIO3 | GPIO4 |

The names follow `Button_RIGHT` and `Button_LEFT` in the official README. In the orientation shown above, the left arrow points to GPIO3 and the right arrow to GPIO4.

#### USB

| USB      | USB_N  | USB_P  |
| :------: | :----: | :----: |
| ESP32-S3 | GPIO19 | GPIO20 |

## Dimensions

<img src="/products/other/t-mini-e-paper-s3/index/image/t-mini-e-paper-s3-dimensions.jpg" alt="T-Mini E-Paper S3 dimensions" width=100%>

## Package Contents


![Packaging contents image 1](/products/other/t-mini-e-paper-s3/index/image/package-contents-1.jpg)


## Schematic

* [T-Mini-E-paper-S3 V1.2 Schematic](/products/other/t-mini-e-paper-s3/index/hardware/Mini-Epaper-S3-V1.2.pdf)
* [LoRa Shield Schematic](/products/other/t-mini-e-paper-s3/index/hardware/Mini-e-paper-LoRa-Shield_Schematic.pdf)

## Datasheets

* [ESP32-S3 Datasheet](/datasheet/esp32-s3_datasheet_en.pdf)
* [SX1262 Datasheet](/datasheet/DS_SX1261_SX1262.pdf)
* [PCF85063ATL Datasheet](/datasheet/PCF85063A.pdf)

## Software Development

* [LilyGO-Mini-Epaper-S3 GitHub Repository](https://github.com/Xinyuan-LilyGO/LilyGO-Mini-Epaper-S3)

### Dependent Libraries

* [GxEPD](https://github.com/bot1131357/GxEPD)
* [RadioLib](https://github.com/jgromes/RadioLib)
* [Adafruit_GFX_Library](https://github.com/adafruit/Adafruit-GFX-Library)
* [PCF8563_library](https://github.com/lewisxhe/PCF8563_Library)
* [AceButton](https://github.com/bxparks/AceButton)
* [Adafruit_NeoPixel](https://github.com/adafruit/Adafruit_NeoPixel)
* [ArduinoJson](https://github.com/bblanchon/ArduinoJson)
* [BMA423](https://github.com/wasp-os/BMA423-Sensor-API)
* [QMC5883LCompass](https://github.com/mprograms/QMC5883LCompass)

## FAQ

* **Q. Why does my board keep failing to upload programs?**
  A. Hold **BOOT** and press **RST** once, release RST while still holding BOOT, then start the upload.

* **Q. No serial output from USB?**
  A. Enable **USB CDC On Boot** in Arduino IDE: Tools → USB CDC On Boot → Enabled.

* **Q. How to verify hardware is working?**
  A. Flash the [firmware test file](https://github.com/Xinyuan-LilyGO/LilyGO-Mini-Epaper-S3/blob/main/firmware/README.MD) to check peripherals.

## Changelog

| Version | Release Date | Update Description |
| :-----: | :----------: | :----------------: |
| T-Mini-E-paper-S3 V1.0 | 2023-11-10 | Initial hardware version |
| T-Mini-E-paper-S3 V1.2 | 2024-01-15 | Hardware optimization update |
