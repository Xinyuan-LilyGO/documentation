---
title: T5-4.7 E-Paper S3 Lite
show_source: false
tags: E-Paper, ESP32-S3, Touch, E-Ink, Lite
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t5-e-paper-s3-pro-lite?variant=52289801158837" />
<SkuBadge sku="K273" />

<ImageGallery :columns="3" :images="[
  { src: '/products/t5-series/t5-e-paper-s3-lite/index/image/t5-e-paper-lite-1.jpg', alt: 'T5 E-Paper S3 Lite front view' },
  { src: '/products/t5-series/t5-e-paper-s3-lite/index/image/t5-e-paper-lite-2.jpg', alt: 'T5 E-Paper S3 Lite physical image' },
  { src: '/products/t5-series/t5-e-paper-s3-lite/index/image/t5-4.7-s3-pro-pin.jpg', alt: 'T5 E-Paper S3 Lite pin diagram' }
]" />

## Overview

The LILYGO T5-4.7-S3 series offers two models based on **ESP32-S3-WROOM-1-N16R8** (16 MB Flash, 8 MB PSRAM): **Pro** and **Lite**. The **Lite edition** removes GPS and LoRa to reduce cost for pure display applications (e-books, photo frames, weather stations), and upgrades to **AG (anti-glare) glass** for better outdoor visibility and a **warm backlight** for comfortable extended reading. Both share the same 4.7-inch EDO47TC1 E-Ink display (540 × 960), GT911 two-point capacitive touch, PCF8563 RTC, TF card slot, and Raspberry Pi 40-pin GPIO expansion.

### Pro vs. Lite Comparison

| Feature | T5-4.7-S3 Pro | T5-4.7-S3 Lite |
| :-----: | :-----------: | :------------: |
| Core Chip | ESP32-S3-WROOM-1-N16R8 | ESP32-S3-WROOM-1-N16R8 |
| Flash / PSRAM | 16 MB / 8 MB | 16 MB / 8 MB |
| E-Paper | 4.7-inch EDO47TC1 (540 × 960) | 4.7-inch EDO47TC1 (540 × 960) |
| Touch | GT911 two-point | GT911 two-point |
| RTC | PCF8563 | PCF8563 |
| GPS / LoRa | ✅ Supported | ❌ Removed |
| Glass | Standard | **AG anti-glare** |
| Backlight | Standard white | **Warm tone** |
| Use Case | Full-featured IoT terminal | E-books, photo frames, weather stations |

## Quick Start

> See the same-directory [Quick Start Guide](quick-start.md) for detailed steps.

<ProductFirmwareFlasher />

### Example Applications

| Example | PlatformIO/Arduino | ESP-IDF | Description |
| :-----: | :----------------: | :-----: | :---------: |
| [LilyGo-EPD47](https://github.com/Xinyuan-LilyGO/LilyGo-EPD47) | ✓ | | E-Paper display, touch, button, Wi-Fi sync examples |

<details>
<summary>Available examples</summary>

```
examples/
├── button          # Button example
├── demo            # Comprehensive test + sleep current test
├── drawExample     # Draw lines and circles
├── drawImages      # Show images
├── grayscale_test  # Grayscale test
├── screen_repair   # Full refresh (afterimage removal)
├── spi_driver      # Display as SPI slave
├── touch           # Touch example
└── wifi_sync       # Wi-Fi comprehensive example
```

</details>

### PlatformIO

1. Install [Visual Studio Code](https://code.visualstudio.com/) and [Python](https://www.python.org/)
2. Search for and install the **PlatformIO IDE** extension in VS Code
3. Open the `LilyGo-EPD47` project folder
4. Open `platformio.ini`, uncomment one `src_dir = xxxx` line (only one active at a time)
5. Click **✓** to compile, connect via USB-C, click **→** to upload

### Arduino

1. Install [Arduino IDE](https://www.arduino.cc/en/software)
2. Install Arduino ESP32 and add boards manager URL:
   `https://espressif.github.io/arduino-esp32/package_esp32_index.json`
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

> If upload fails: hold **BOOT (GPIO0)**, press **RST**, release RST, release BOOT, then click Upload.

### Development Platforms

1. [ESP-IDF](https://www.espressif.com/en/products/sdks/esp-idf)
2. [Arduino IDE](https://www.arduino.cc/en/software)
3. [Visual Studio Code](https://code.visualstudio.com/)
4. [MicroPython](https://micropython.org/)


## Related Videos

<!-- Pending verification. Add authoritative product information here. -->

## Key Features

- ESP32-S3-WROOM-1-N16R8: 16 MB Flash, 8 MB PSRAM, Wi-Fi + Bluetooth 5.0
- 4.7-inch EDO47TC1 E-Ink display (540 × 960) with **AG anti-glare glass**
- **Warm backlight** for comfortable extended reading
- GT911 capacitive touch (two-point), I²C
- PCF8563 RTC; TF card slot
- 40-pin Raspberry Pi-compatible GPIO; USB-C; JST-GH 2.0 mm Li-Po
- GPS / LoRa removed vs. Pro edition — lower cost

## Specifications

| Feature | Specification |
| :------------------------------: | :------------------------------: |
| MCU | ESP32-S3-WROOM-1-N16R8 |
| Flash | 16 MB |
| PSRAM | 8 MB |
| Wi-Fi | 2.4 GHz 802.11 b/g/n |
| Bluetooth | Bluetooth 5.0 LE |
| Display | EDO47TC1 4.7-inch E-Ink, 540 × 960 + AG glass + warm backlight |
| Touch | GT911 capacitive, two-point, I²C |
| RTC | PCF8563 (I²C) |
| Storage | TF card slot |
| USB | 1 × Type-C (USB + OTG) |
| Battery | JST-GH 2.0 mm Li-Po |
| I/O Expansion | 2 × 20-pin (Raspberry Pi 40-pin compatible) |
| Buttons | RST + SIR_io0 + io21 |
| Mounting Holes | 6 × 3.8 mm |
| Dimensions | 121 × 67 × 12 mm |

## Pinout

<img src="/products/t5-series/t5-e-paper-s3-lite/index/image/t5-4.7-s3-pro-pin.jpg" alt="T5 E-Paper S3 Lite pin diagram" width=100%>

<img src="/products/t5-series/t5-e-paper-s3-lite/index/image/t5-4.7-s3-pro-info-en.jpg" alt="T5 E-Paper S3 Lite product information" width=100%>

### Pin Mapping

These tables apply to the **T5-4.7-S3 E-Paper Pro Lite** shown above. The linked Screen-4.7-S3 V2.4 schematic covers a different board. Keep the two pin assignments separate.

#### 4.7-inch E-Paper Display

| ED047TC1 | D7     | D6     | D5     | D4     | D3     | D2     | D1     | D0     | BL     | STH   | CKH    | CKV    | CFG_CLK | CFG_STR | CFG_DATA |
| :------: | :----: | :----: | :----: | :----: | :----: | :----: | :----: | :----: | :----: | :---: | :----: | :----: | :-----: | :-----: | :------: |
| ESP32-S3 | GPIO38 | GPIO45 | GPIO47 | GPIO21 | GPIO14 | GPIO13 | GPIO12 | GPIO11 | GPIO11 | GPIO9 | GPIO10 | GPIO39 | GPIO42  | GPIO1   | GPIO2    |

The diagram assigns both BL and D0 to GPIO11. Several display data pins also overlap the TF card pins. Check the board revision and how these signals are multiplexed before use.

#### Touch Panel

| GT911    | RST   | INT   | SCL    | SDA    |
| :------: | :---: | :---: | :----: | :----: |
| ESP32-S3 | GPIO9 | GPIO3 | GPIO40 | GPIO39 |

#### Real-Time Clock

| PCF8563  | SDA    | SCL    | IRQ   |
| :------: | :----: | :----: | :---: |
| ESP32-S3 | GPIO39 | GPIO40 | GPIO2 |

The touch panel and RTC share I2C.

#### TF Card

| TF       | CS     | SCLK   | MOSI   | MISO   |
| :------: | :----: | :----: | :----: | :----: |
| ESP32-S3 | GPIO12 | GPIO14 | GPIO13 | GPIO21 |

#### Buttons

| Button   | User   |
| :------: | :----: |
| ESP32-S3 | GPIO48 |

BOOT, RST and PWR are unassigned in the diagram and need verification. Do not apply the V2.4 [touch wake-up wiring](https://github.com/Xinyuan-LilyGO/LilyGo-EPD47/issues/93) to this board.

## Dimensions

<!-- Pending verification. Add authoritative product information here. -->

## Package Contents


> **Pending verification:** No package list is recorded in this repository snapshot.

## Schematic

* [T5-ePaper-S3 V2.4 Schematic](/products/t5-series/t5-e-paper/index/hardware/Screen-4.7-S3-V2.4-24-12-03.pdf)

## Datasheets

* [ESP32-S3 Datasheet](/datasheet/esp32-s3_datasheet_en.pdf)
* [ED047TC1 Datasheet](/datasheet/ED047TC1.pdf)

## Software Development

* [LilyGo-EPD47 GitHub Repository](https://github.com/Xinyuan-LilyGO/LilyGo-EPD47)

### Dependent Libraries

* [Button2](https://github.com/LennartHennigs/Button2)
* [SensorLib@0.19](https://github.com/lewisxhe/SensorsLib)
* [GxEPD2](https://github.com/ZinggJM/GxEPD2)
* [Adafruit_GFX](https://github.com/adafruit/Adafruit-GFX-Library)

## FAQ

* **Q. Are the Lite and Pro editions code-compatible?**
  A. Yes — core display, touch, RTC, and other basic functions are fully compatible between editions.

* **Q. What are the benefits of AG glass and warm backlight?**
  A. AG (anti-glare) glass reduces reflections and improves outdoor visibility. Warm backlight provides a more paper-like reading experience, reducing eye strain during long sessions.

* **Q. Arduino IDE prompts to upgrade libraries?**
  A. Do not upgrade — stay with the tested library versions.

* **Q. Upload fails?**
  A. Hold **BOOT (GPIO0)**, press **RST**, release RST, release BOOT, then click Upload.

## Changelog

| Version | Release Date | Update Description |
| :-----: | :----------: | :----------------: |
| T5-ePaper-S3-V2.4 (Pro) | — | Current Pro edition |
| T5-ePaper-S3-Lite | — | Lite edition: AG glass, warm backlight, GPS/LoRa removed |
