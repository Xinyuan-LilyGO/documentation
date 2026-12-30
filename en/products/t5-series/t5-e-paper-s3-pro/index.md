---
title: T5-4.7 E-Paper S3 Pro
show_source: false
tags: E-Paper, ESP32-S3, LoRa, GPS, MagSafe
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t5-e-paper-s3-pro?variant=52458433740981" />
<SkuBadge sku="H752-02" />
<SkuBadge sku="H752-01" />
<SkuBadge sku="H752-04" />
<SkuBadge sku="H752-03" />
<ImageGallery :columns="3" :images="[
  { src: '/products/t5-series/t5-e-paper-s3-pro/index/image/t5-e-paper-s3-pro1.jpg', alt: 'T5 E-Paper S3 Pro front view' },
  { src: '/products/t5-series/t5-e-paper-s3-pro/index/image/t5-e-paper-s3-pro2.jpg', alt: 'T5 E-Paper S3 Pro physical image' },
  { src: '/products/t5-series/t5-e-paper-s3-pro/index/image/t5-e-paper-s3-pro-en.jpg', alt: 'T5 E-Paper S3 Pro pin diagram' }
]" />

## Overview

T5-4.7-S3 E-Paper PRO is the independent hardware version with an **MIA-M10Q GPS** module. It is based on **ESP32-S3-WROOM-1** (16 MB Flash, 8 MB PSRAM), integrating a **4.7-inch ED047TC1 E-Ink display** (960 × 540, 16-level grayscale), **TPS65185**, **SX1262 LoRa**, **GT911 capacitive touchscreen**, **PCF85063 RTC**, battery management, MagSafe charging, TF card, and 2 × QWIIC. See the [without-GPS page](../t5-e-paper-s3-pro-no-gps/) for H752-A/B/C/D.

The GPS sales options share this document because they differ only by LoRa frequency.

| Radio version | SKU |
| :-- | :-- |
| 915 MHz | `H752-02` |
| 868 MHz | `H752-01` |
| 433 MHz | `H752-04` |
| 920 MHz | `H752-03` |

## Quick Start

> See the same-directory [Quick Start Guide](quick-start.md) for detailed steps.

<ProductFirmwareFlasher product-id="t5-e-paper-s3-pro" />

### Example Applications

| Example | PlatformIO/Arduino | ESP-IDF | Description |
| :-----: | :----------------: | :-----: | :---------: |
| [T5S3-4.7-e-paper-PRO](https://github.com/Xinyuan-LilyGO/T5S3-4.7-e-paper-PRO) | ✓ | | E-Ink display, LoRa, GPS, touch, RTC, battery examples |

<details>
<summary>Available examples</summary>

| Example | Description |
| :-----: | :---------: |
| bq25896 | Battery charging chip test |
| bq27220 | Battery fuel gauge test |
| display_test | E-Ink display test |
| factory | Factory firmware |
| GPS | GPS test (requires outdoor use) |
| io_extend | IO expansion chip test |
| lora_recv / lora_send | SX1262 LoRa transmit/receive |
| lvgl_test | LVGL graphics test |
| rtc_pcf8563 | RTC test |
| sd_card | SD card read/write |
| touch | GT911 touch test |

</details>

### PlatformIO

1. Install [Visual Studio Code](https://code.visualstudio.com/) and [Python](https://www.python.org/)
2. Search for and install the **PlatformIO IDE** extension in VS Code
3. Open the `T5S3-4.7-e-paper-PRO` project folder
4. Open `platformio.ini`, uncomment the example under `[platformio]`
5. Click **✓** to compile, connect via USB-C, click **→** to upload

### Arduino

1. Install [Arduino IDE](https://www.arduino.cc/en/software)
2. In **Board Manager**, search for `esp32` and install **esp32 by Espressif Systems**
3. Copy library folders from the project `libraries` directory to your Arduino libraries folder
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
| Flash Mode | **QIO 80 MHz** |
| Flash Size | **16MB (128Mb)** |
| Core Debug Level | None |
| Partition Scheme | **16M Flash (3MB APP/9.9MB FATFS)** |
| PSRAM | **OPI PSRAM** |
| Arduino Runs On | Core 1 |
| Events Run On | Core 1 |

6. Select the correct port and click **Upload**

> If upload fails: hold **BOOT**, press **RST**, release RST, then click Upload.

### Development Platforms

1. [Visual Studio Code](https://code.visualstudio.com/)
2. [Arduino IDE](https://www.arduino.cc/en/software)
3. [PlatformIO](https://platformio.org/)


## Related Videos

- [Getting started with FastEPD on T5 E-Paper S3 Pro](https://www.youtube.com/watch?v=63ZgNKNFXTc)
- [Designing a T5 E-Paper S3 Pro interface with SquareLine Studio](https://www.youtube.com/watch?v=RpUFOx4JTtY)
- [FastEPD firmware demo on T5 E-Paper S3 Pro](https://www.youtube.com/watch?v=hT0OE63OYAk)

## Key Features

- ESP32-S3-WROOM-1: 16 MB Flash, 8 MB PSRAM, Wi-Fi + Bluetooth 5.0
- 4.7-inch ED047TC1 E-Ink display (960 × 540, 16-level grayscale), TPS65185 driver
- SX1262 LoRa (433–915 MHz)
- MIA-M10Q GNSS module
- GT911 capacitive touch (two-point, I²C)
- PCF85063 RTC, BQ25896 + BQ27220 battery management
- MagSafe magnetic charging + USB-C charging
- PCA9535PW I/O expander, 2 × QWIIC

## Specifications

| Feature | Specification |
| :------------------------------: | :------------------------------: |
| MCU | ESP32-S3-WROOM-1 @ 240 MHz |
| Flash | 16 MB |
| PSRAM | 8 MB |
| Wi-Fi | 2.4 GHz 802.11 b/g/n |
| Bluetooth | Bluetooth 5.0 LE |
| LoRa | SX1262, 433–915 MHz |
| GPS | MIA-M10Q GNSS |
| Display | ED047TC1 4.7-inch E-Ink, 960 × 540, 16-level grayscale |
| Touch | GT911 capacitive, two-point, I²C (0x5D) |
| E-Ink Driver | TPS65185 (I²C 0x68) |
| Battery | 3.7 V 1500 mAh LiPo |
| Battery IC | BQ25896 (0x6B) + BQ27220 (0x55) |
| Charging | MagSafe + USB-C |
| RTC | PCF85063 (I²C 0x51) |
| I/O Expander | PCA9535PW (I²C 0x20) |
| Storage | TF card slot |
| USB | 1 × Type-C |
| Expansion | 2 × QWIIC |
| Buttons | RST + BOOT + GPIO48 + PWR |
| Mounting Holes | 2 × M4 |
| Dimensions | 129 × 69 × 11 mm |

## Pinout

<img src="/products/t5-series/t5-e-paper-s3-pro/index/image/t5-e-paper-s3-pro-en.jpg" alt="T5 E-Paper S3 Pro pin diagram" width=100%>

### Pin Mapping

The **V1.0-241224 (H752-01)** display and LoRa wiring differs from the diagram above. Select the mapping that matches the board revision.

#### E-Paper Display (V1.0-241224)

| ED047TC1 | D7    | D6     | D5     | D4     | D3     | D2    | D1    | D0    | BL     | STH    | CKH   | CKV    | STV    | LE     | OE    | MODE  |
| :------: | :---: | :----: | :----: | :----: | :----: | :---: | :---: | :---: | :----: | :----: | :---: | :----: | :----: | :----: | :---: | :---: |
| ESP32-S3 | GPIO8 | GPIO18 | GPIO17 | GPIO16 | GPIO15 | GPIO7 | GPIO6 | GPIO5 | GPIO11 | GPIO41 | GPIO4 | GPIO48 | GPIO45 | GPIO42 |       |       |
| PCA9535  |       |        |        |        |        |       |       |       |        |        |       |        |        |        | P10   | P11   |

#### LoRa (V1.0-241224)

| SX1262   | MISO   | MOSI   | SCLK   | CS     | IRQ    | RST   | BUSY   | Power EN |
| :------: | :----: | :----: | :----: | :----: | :----: | :---: | :----: | :------: |
| ESP32-S3 | GPIO21 | GPIO13 | GPIO14 | GPIO46 | GPIO10 | GPIO1 | GPIO47 |          |
| PCA9535  |        |        |        |        |        |       |        | P00      |

On this revision, LoRa and the TF card share SPI. PCA9535 P00 controls the 3.3 V supply shared by LoRa and GPS.

#### I/O Expander (V1.0-241224)

| PCA9535  | SDA    | SCL    | INT    |
| :------: | :----: | :----: | :----: |
| ESP32-S3 | GPIO39 | GPIO40 | GPIO38 |

#### E-Paper Display (Pin Diagram)

| ED047TC1 | D7     | D6     | D5     | D4     | D3     | D2     | D1     | D0     | BL              | STH   | CKH    | CKV    | CFG_CLK | CFG_STR | CFG_DATA |
| :------: | :----: | :----: | :----: | :----: | :----: | :----: | :----: | :----: | :-------------: | :---: | :----: | :----: | :-----: | :-----: | :------: |
| ESP32-S3 | GPIO38 | GPIO45 | GPIO47 | GPIO21 | GPIO14 | GPIO13 | GPIO12 | GPIO11 | GPIO40 / GPIO11 | GPIO9 | GPIO10 | GPIO39 | GPIO42  | GPIO1   | GPIO2    |

The Chinese diagram labels BL as GPIO40 and the English diagram labels it as GPIO11. Several display pins overlap touch, LoRa and TF card signals in the diagram. Check the hardware revision before wiring.

#### LoRa (Pin Diagram)

| SX1262   | MISO  | MOSI   | SCLK   | CS     | IRQ    | RST   | BUSY   |
| :------: | :---: | :----: | :----: | :----: | :----: | :---: | :----: |
| ESP32-S3 | GPIO8 | GPIO17 | GPIO18 | GPIO46 | GPIO10 | GPIO1 | GPIO47 |

#### GPS

| MIA-M10Q | TX     | RX     |
| :------: | :----: | :----: |
| ESP32-S3 | GPIO43 | GPIO44 |

#### Touch Panel

| GT911    | RST   | INT   | SCL    | SDA    |
| :------: | :---: | :---: | :----: | :----: |
| ESP32-S3 | GPIO9 | GPIO3 | GPIO40 | GPIO39 |

#### Real-Time Clock

| PCF85063 | SDA    | SCL    | INT   |
| :------: | :----: | :----: | :---: |
| ESP32-S3 | GPIO39 | GPIO40 | GPIO2 |

The touch panel and RTC share I2C.

#### TF Card

| TF       | CS     | SCLK   | MOSI   | MISO   |
| :------: | :----: | :----: | :----: | :----: |
| ESP32-S3 | GPIO12 | GPIO14 | GPIO13 | GPIO21 |

## Dimensions

<!-- Pending verification. Add authoritative product information here. -->

## Package Contents

- 1 × T5S3 4.7 E-Paper PRO
- 2 × screws


![Packaging contents image 1](/products/t5-series/t5-e-paper-s3-pro/index/image/package-contents-1.jpg)

## Schematic

* [T5 E-Paper S3 Pro V1.0 Schematic](/products/t5-series/t5-e-paper-s3-pro/index/hardware/T5-E-paper-S3-Pro-V1.0-24-12-24.pdf)

## Datasheets

* [ESP32-S3 Datasheet](/datasheet/esp32-s3_datasheet_en.pdf)
* [ED047TC1 Datasheet](/datasheet/ED047TC1.pdf)
* [MIA-M10Q GPS Datasheet](/datasheet/MIA-M10Q-00B.pdf)
* [TPS65185 Power Driver](/datasheet/tps65185.pdf)

## Software Development

* [T5S3-4.7-e-paper-PRO GitHub Repository](https://github.com/Xinyuan-LilyGO/T5S3-4.7-e-paper-PRO)

### Dependent Libraries

* [epdiy](https://github.com/vroland/epdiy)
* [RadioLib@6.5.0](https://github.com/jgromes/RadioLib)
* [XPowersLib@^0.2.3](https://github.com/lewisxhe/XPowersLib)
* [TinyGPSPlus@^1.1.0](https://github.com/mikalhart/TinyGPSPlus)
* [SensorLib@0.2.2](https://github.com/lewisxhe/SensorsLib)
* [lvgl@^8.3.11](https://github.com/lvgl/lvgl/tree/v8.3.11)

## FAQ

* **Q. What's the difference between MagSafe and USB charging?**
  A. MagSafe provides convenient magnetic attachment charging; USB is standard wired charging. Both can be used simultaneously.

* **Q. Upload fails?**
  A. Hold **BOOT**, press and release **RST**, then click Upload.

* **Q. Arduino IDE prompts to upgrade libraries?**
  A. Do not upgrade — stay with the versions tested with this project.

## Changelog

| Version | Hardware | Software | Notes |
| :-----: | :------: | :------: | :---: |
| [H752-01](https://github.com/Xinyuan-LilyGO/T5S3-4.7-e-paper-PRO/tree/H752-01) | v1.0-241224 | v1.2_250118 | Latest — adds TPS65185, partial refresh, GPS |
| [H752](https://github.com/Xinyuan-LilyGO/T5S3-4.7-e-paper-PRO/tree/H752) | v1.0-240810 | v1.0-241203 | — |
