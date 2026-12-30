---
title: T5-4.7 E-Paper
show_source: false
tags: E-Paper, ESP32-S3, Touch, E-Ink
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t5-4-7-inch-e-paper-v2-3?variant=43808049365173" />
<SkuBadge sku="H716" />

<ImageGallery :columns="3" :images="[
  { src: '/products/t5-series/t5-e-paper/index/image/t5-e-paper-1.jpg', alt: 'T5 E-Paper front view' },
  { src: '/products/t5-series/t5-e-paper/index/image/t5-e-paper-2.jpg', alt: 'T5 E-Paper physical image' },
  { src: '/products/t5-series/t5-e-paper/index/image/t5-e-paper-pin-en.jpg', alt: 'T5 E-Paper pin diagram' }
]" />

## Overview

The LILYGO T5-4.7-S3 is a **4.7-inch E-Ink (E-Paper) development board** based on the **ESP32-S3-WROOM-1-N16R8** (16 MB Flash, 8 MB PSRAM). Integrates **capacitive touch** (GT911, two-point), **PCF8563 RTC**, USB-C, Li-Po battery interface (JST-GH 2.0 mm), battery ADC, **40-pin Raspberry Pi-compatible GPIO**, onboard TF card slot, and dedicated display drive signals (STV/LE). 2.5D curved design. Ideal for low-power E-Ink applications with touch interaction: electronic labels, smart home displays, portable devices.

## Quick Start

> See the same-directory [Quick Start Guide](quick-start.md) for detailed steps.

<ProductFirmwareFlasher product-id="t5-4-7-inch-e-paper-v2-3" />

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
2. Install Arduino ESP32 **v2.0.5 – v2.0.15** (v3.x not supported):
   Add to Additional Boards Manager URLs: `https://espressif.github.io/arduino-esp32/package_esp32_index.json`
3. In **Sketch** → **Include Library** → **Manage Libraries**, search for `LilyGo EPD47` and install with all dependencies
4. In **File** → **Examples** → **LilyGo EPD47**, open any example
5. In **Tools** → **Board**, configure:

| Arduino IDE Setting | Value |
| :-----------------: | :---: |
| Board | **ESP32S3 Dev Module** |
| Port | Your port |
| USB CDC On Boot | Enabled |
| CPU Frequency | 240 MHz (WiFi) |
| Core Debug Level | None |
| USB DFU On Boot | Disabled |
| Erase All Flash Before Sketch Upload | Disabled |
| Events Run On | Core1 |
| Flash Mode | **QIO 80 MHz** |
| Flash Size | **16MB (128Mb)** |
| Arduino Runs On | Core1 |
| USB Firmware MSC On Boot | Disabled |
| Partition Scheme | **16M Flash (3MB APP/9.9MB FATFS)** |
| PSRAM | **OPI PSRAM** |
| Upload Mode | **UART0/Hardware CDC** |
| Upload Speed | 921600 |
| USB Mode | **CDC and JTAG** |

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
- 4.7-inch EDO47TC1 E-Ink display (540 × 960)
- GT911 capacitive touch (two-point), I²C
- PCF8563 Real-time Clock (I²C)
- 40-pin Raspberry Pi-compatible GPIO expansion
- TF card slot, USB-C, JST-GH 2.0 mm Li-Po
- 2.5D curved design

## Specifications

| Feature | Specification |
| :------------------------------: | :------------------------------: |
| MCU | ESP32-S3-WROOM-1-N16R8 |
| Flash | 16 MB |
| PSRAM | 8 MB |
| Wi-Fi | 2.4 GHz 802.11 b/g/n |
| Bluetooth | Bluetooth 5.0 LE |
| Display | EDO47TC1 4.7-inch E-Ink, 540 × 960 |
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

<img src="/products/t5-series/t5-e-paper/index/image/t5-e-paper-pin-en.jpg" alt="T5 E-Paper pin diagram" width=100%>

### Pin Mapping

#### Shift Register

| 74HCT4094D | CFG_DATA | CFG_CLK | CFG_STR |
| :--------: | :------: | :-----: | :-----: |
| ESP32-S3   | GPIO13   | GPIO12  | GPIO0   |

#### 4.7-inch E-Paper Display

| ED047TC1 | D0    | D1    | D2    | D3    | D4    | D5    | D6    | D7    | CKV    | STH    | CKH    |
| :------: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :----: | :----: | :----: |
| ESP32-S3 | GPIO8 | GPIO1 | GPIO2 | GPIO3 | GPIO4 | GPIO5 | GPIO6 | GPIO7 | GPIO38 | GPIO40 | GPIO41 |

The pin diagram labels STV and LE as GPIO45 and GPIO48 respectively. In the V2.4 schematic dated 2024-12-03, the 74HCT4094D drives STV and LE.

#### Buttons

| Button   | User   | BOOT  |
| :------: | :----: | :---: |
| ESP32-S3 | GPIO21 | GPIO0 |

BOOT shares GPIO0 with the shift register’s CFG_STR signal.

#### Battery

| Battery  | ADC    |
| :------: | :----: |
| ESP32-S3 | GPIO14 |

#### TF Card

| TF       | MISO   | MOSI   | SCK    | CS     |
| :------: | :----: | :----: | :----: | :----: |
| ESP32-S3 | GPIO16 | GPIO15 | GPIO11 | GPIO42 |

GPIO16, GPIO15, GPIO11 and GPIO42 are available when the TF card is unused.

#### Touch Panel

| GT911    | SDA    | SCL    | INT    |
| :------: | :----: | :----: | :----: |
| ESP32-S3 | GPIO18 | GPIO17 | GPIO47 |

#### Real-Time Clock

| PCF8563  | SDA    | SCL    | INT   |
| :------: | :----: | :----: | :---: |
| ESP32-S3 | GPIO18 | GPIO17 | GPIO9 |

The touch panel and RTC share I2C. To enable touch wake-up, connect GPIO10 to GPIO47 as described in [issue #93](https://github.com/Xinyuan-LilyGO/LilyGo-EPD47/issues/93).

#### Expansion SPI (V2.4)

| SPI      | MISO   | MOSI   | SCLK   | CS     |
| :------: | :----: | :----: | :----: | :----: |
| ESP32-S3 | GPIO45 | GPIO10 | GPIO48 | GPIO39 |

The table follows the V2.4 example. The diagram labels MISO and SCLK as GPIO48 and GPIO45 respectively. Check the board revision before wiring. Pins used by the display or touch wake-up are unavailable for expansion.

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

* **Q. Which example is used for sleep current testing?**
  A. The [demo](https://github.com/Xinyuan-LilyGO/LilyGo-EPD47/tree/esp32s3/examples/demo/demo.ino) example.

* **Q. How to fix afterimages?**
  A. Upload [examples/screen_repair](https://github.com/Xinyuan-LilyGO/LilyGo-EPD47/tree/esp32s3/examples/screen_repair). Note: it cannot guarantee 100% removal.

* **Q. Upload fails or USB port not found?**
  A. Enable `USB_CDC_ON_BOOT`. To enter download mode manually: hold **BOOT(GPIO0)** → press **RST** → release RST → release BOOT → click Upload.

* **Q. Arduino IDE prompts to upgrade libraries?**
  A. Do not upgrade — stay with the library versions tested with this project.

## Changelog

| Version | Release Date | Update Description |
| :-----: | :----------: | :----------------: |
| T5-ePaper-S3-V2.4 | — | Current version |
