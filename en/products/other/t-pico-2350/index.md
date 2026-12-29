---
title: T-PICO-2350
show_source: false
tags: RP2350, ESP32-C6, Raspberry Pi, Dual-Core
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t-pico?variant=45197490585781" />
<SkuBadge sku="H553-01" />
<ImageGallery :columns="3" :images="[
  { src: '/products/other/t-pico-2350/index/image/t-pico-2350-03.jpg', alt: 'T-PICO-2350 front view' },
  { src: '/products/other/t-pico-2350/index/image/t-pico-2350-04.jpg', alt: 'T-PICO-2350 physical image' },
  { src: '/products/other/t-pico-2350/index/image/t-pico-2350-01.jpg', alt: 'T-PICO-2350 pin diagram' }
]" />

## Overview

T-PICO-2350 is an independent hardware variant in the T-Pico family. It combines **Raspberry Pi RP2350** (16 MB Flash) and **ESP32-C6-MINI-1U** (4 MB Flash, Wi-Fi 6 + BT), with a **2.33-inch IPS LCD** (ST7796S), **XL9535** touch, **HDMI output**, TF card, 2 × QWIIC, 2×13 IO expansion, and PMU. Reversible USB programs both chips independently. T-Pico Pro and T-Pico C3 use different MCU or display combinations. See the [T-Pico Pro](../t-pico-pro/) and [T-Pico C3](../t-pico-c3/) pages.

## Quick Start

> See the same-directory [Quick Start Guide](quick-start.md) for detailed steps.


### Example Applications

| Example | PlatformIO/Arduino | C/C++ | Description |
| :-----: | :----------------: | :---: | :---------: |
| [Factory](https://github.com/Xinyuan-LilyGO/Lilygo-T-Pico2/tree/master/examples/Factory) | ✓ | ✓ | Factory test |
| [LilyGO-T-Pico2 Examples](https://github.com/Xinyuan-LilyGO/Lilygo-T-Pico2) | ✓ | ✓ | RP2350 and ESP32-C6 examples |

### PlatformIO

1. Install [Visual Studio Code](https://code.visualstudio.com/) and [Python](https://www.python.org/)
2. Search for and install the **PlatformIO IDE** extension in VS Code
3. Clone the [Lilygo-T-Pico2](https://github.com/Xinyuan-LilyGO/Lilygo-T-Pico2) repository
4. Open `platformio.ini`, uncomment the desired `src_dir` line (keep only one active)
5. Click **✓** to compile, click **→** to upload

### Arduino

1. Install [Arduino IDE](https://www.arduino.cc/en/software)
2. Install [Arduino Pico](https://arduino-pico.readthedocs.io/en/latest/install.html) (RP2350 board support)
3. For ESP32-C6 examples: add ESP32 boards URL `https://espressif.github.io/arduino-esp32/package_esp32_index.json`
4. Copy all directories from the project `lib` folder to your Arduino libraries folder
5. Select **Board** and configure per the [project repository](https://github.com/Xinyuan-LilyGO/Lilygo-T-Pico2) instructions
6. Click **Upload**

> **Note**: T-PICO-2350 uses reversible USB — plug orientation selects either the RP2350 port or the ESP32-C6 port. To identify the RP2350 port, hold the side **BOOT** button while plugging in USB-C; if the computer recognizes a disk drive, that is the RP2350 port.

### Development Platforms

1. [PlatformIO](https://platformio.org/)
2. [Arduino IDE](https://www.arduino.cc/en/software) (via Arduino-Pico)
3. [MicroPython](https://micropython.org/)


## Related Videos

<!-- Pending verification. Add authoritative product information here. -->

## Key Features

- RP2350 @ 16 MB Flash, 520 kB SRAM + ESP32-C6 @ 4 MB Flash, Wi-Fi 6 + BT
- 2.33-inch IPS LCD (ST7796S, SPI), XL9535 capacitive touch (I2C)
- HDMI output, TF card, 2 × QWIIC, 2×13 IO expansion, reversible USB

## Specifications

| Feature | Specification |
| :------------------------------: | :------------------------------: |
| Main MCU | Raspberry Pi RP2350 |
| Main Flash | 16 MB |
| Main SRAM | 520 kB |
| Wireless MCU | ESP32-C6-MINI-1U-N4 |
| Wireless Flash | 4 MB |
| Wi-Fi | 2.4 GHz 802.11 b/g/n (Wi-Fi 6) |
| Bluetooth | Bluetooth 5.0 LE |
| Display | 2.33-inch IPS LCD (ST7796S, SPI) |
| Touch | XL9535 I2C Capacitive |
| Video Output | HDMI (19-pin) |
| Storage | TF card |
| Power Management | Integrated PMU |
| USB | 2 × Type-C (reversible, RP2350 / ESP32-C6) |
| Expansion | 2×13 IO + 2 × QWIIC + 13-pin FPC |
| Power Supply | Battery + USB |
| Mounting Holes | 4 × M1.4 |

## Pinout

<img src="/products/other/t-pico-2350/index/image/t-pico-2350-01.jpg" alt="T-PICO-2350 pin diagram" width=100%>

### Pin Mapping

#### Interprocessor UART (V1.2 Schematic)

| UART     | TX     | RX     | CTS    | RTS    | EN    | Reserved |
| :------: | :----: | :----: | :----: | :----: | :---: | :------: |
| RP2350   | GPIO28 | GPIO29 | GPIO26 | GPIO27 |       | GPIO22   |
| ESP32-C6 | GPIO15 | GPIO18 | GPIO14 | GPIO6  | EN    | GPIO7    |
| XL9535   |        |        |        |        | P03   |          |

Each column shows one connection, labeled from the RP2350 side. TX connects to ESP32-C6 RX and vice versa. P03 on the XL9535 drives ESP32-C6 EN.

The diagram above lists GPIO7, GPIO6, GPIO5, GPIO4, GPIO8 and GPIO10 for ESP32-C6 TX, RX, CTS, RTS, EN and the reserved line. These differ from the V1.2 schematic. Check the board revision before configuring the UART.

#### I2C I/O Expander

| XL9535 | SDA   | SCL   | INT    |
| :----: | :---: | :---: | :----: |
| RP2350 | GPIO0 | GPIO1 | GPIO10 |

#### Display

| ST7796S | MISO  | SCK   | MOSI  | CS    | DC    | BL    | RST   |
| :-----: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| RP2350  | GPIO4 | GPIO6 | GPIO7 | GPIO8 | GPIO9 |       |       |
| XL9535  |       |       |       |       |       | P01   | P00   |

#### Touch

| Touch  | SDA   | SCL   | RST   | INT   |
| :----: | :---: | :---: | :---: | :---: |
| RP2350 | GPIO0 | GPIO1 |       |       |
| XL9535 |       |       | P02   | P04   |

The touch controller and XL9535 share the RP2350 I2C bus. The numbers in the XL9535 row refer to ports on the expander.

#### HDMI

| HDMI   | CK_N   | CK_P   | D0_N   | D0_P   | D1_N   | D1_P   | D2_N   | D2_P   | HOTPLUGDET |
| :----: | :----: | :----: | :----: | :----: | :----: | :----: | :----: | :----: | :--------: |
| RP2350 | GPIO12 | GPIO13 | GPIO14 | GPIO15 | GPIO16 | GPIO17 | GPIO18 | GPIO19 |            |
| XL9535 |        |        |        |        |        |        |        |        | P06        |

#### TF Card

| microSD | MISO  | SCK   | MOSI  | CS    |
| :-----: | :---: | :---: | :---: | :---: |
| RP2350  | GPIO4 | GPIO6 | GPIO7 | GPIO5 |

The display and TF card share the SPI bus. Their chip selects are GPIO8 and GPIO5, respectively.

#### QWIIC (I2C)

| QWIIC  | SDA   | SCL   |
| :----: | :---: | :---: |
| RP2350 | GPIO2 | GPIO3 |

#### QWIIC (UART)

| QWIIC  | TX     | RX     |
| :----: | :----: | :----: |
| RP2350 | GPIO20 | GPIO21 |

#### ESP32-C6 Expansion Header

| Header   | E-TX  | E-RX  | E-IO02 | E-IO03 | E-IO04 | E-IO05 | E-IO21 | E-IO20 | E-IO08 | E-IO19 | E-IO09 |
| :------: | :---: | :---: | :----: | :----: | :----: | :----: | :----: | :----: | :----: | :----: | :----: |
| ESP32-C6 | TXD0  | RXD0  | GPIO2  | GPIO3  | GPIO4  | GPIO5  | GPIO21 | GPIO20 | GPIO8  | GPIO19 | GPIO9  |

E-IO09 is shared with the C6-Boot button.

#### Buttons

| Button   | BTN1   | BOOT  |
| :------: | :----: | :---: |
| RP2350   | GPIO23 |       |
| ESP32-C6 |        | GPIO9 |

GPIO23 at the lower right of the diagram is RP2350 BTN1. The V1.2 schematic connects the adjacent C6-Boot button to ESP32-C6 GPIO9.

## Dimensions

<!-- Pending verification. Add authoritative product information here. -->

## Package Contents

- **T-Pico2350 configuration**
  - 1 × T-Pico2350
  - 2 × pins
  - 1 × cable
- See the current T-Pico 2350 store option for the included accessories.


![Packaging contents image 1](/products/other/t-pico-2350/index/image/package-contents-1.jpg)

![Packaging contents image 2](/products/other/t-pico-2350/index/image/package-contents-2.jpg)

![Packaging contents image 3](/products/other/t-pico-2350/index/image/package-contents-3.jpg)

![Packaging contents image 4](/products/other/t-pico-2350/index/image/package-contents-4.jpg)

<img src="/products/other/t-pico-2350/index/image/t-pico-2350-dimensions.jpg" alt="T-PICO-2350 dimensions" width="100%" />

## Schematic

* [T-PICO-2350 V1.2 Schematic](/products/other/t-pico-2350/index/hardware/T_Pico2350_V1.2.pdf)

## Datasheets

* [RP2350 Documentation](/datasheet/RP-008373-DS-2-rp2350-datasheet.pdf)
* [ESP32-C6-MINI-1/1U Datasheet](/datasheet/esp32-c6-mini-1_mini-1u_datasheet_en.pdf)
* [ST7796S Datasheet](/datasheet/ST7796S-Sitronix.pdf)
* [LTR-553ALS-01 Datasheet](/datasheet/LTR-553ALS-01.pdf)
* [SY6970 Datasheet](/datasheet/AN_SY6970.pdf)

## Software Development

* [Lilygo-T-Pico2 GitHub Repository](https://github.com/Xinyuan-LilyGO/Lilygo-T-Pico2)

### Dependent Libraries

* [lvgl 8.3.9](https://github.com/lvgl/lvgl)
* [AceButton](https://github.com/bxparks/AceButton)
* [TFT_eSPI](https://github.com/Bodmer/TFT_eSPI)
* [Arduino_GFX](https://github.com/moononournation/Arduino_GFX)
* [WiFiEspAT](https://github.com/jandrassy/WiFiEspAT)
* [XPowersLib](https://github.com/lewisxhe/XPowersLib)
* [SensorLib](https://github.com/lewisxhe/SensorsLib)
* [TinyGPSPlus](https://github.com/mikalhart/TinyGPSPlus)

## FAQ

* **Q. Why does my board keep failing to upload programs?**
  A. Hold the side **BOOT** button and press the side **RST** button, release RST, release BOOT, then upload.

* **Q. How to write to ESP32-C6?**
  A. Hold the ESP32 BOOT button on the ESP32-C6 module side and plug in USB-C on that side. Do not include ESP32-C6 reset pin control in the RP2350 program when updating ESP32-C6 firmware.

* **Q. How to identify which USB port is RP2350 vs ESP32-C6?**
  A. Hold the side BOOT button while plugging in USB-C. If the computer recognizes a disk drive, this is the RP2350 port.

* **Q. No serial output?**
  A. In Arduino IDE, select **Debug Port: "Serial"** in the toolbar and enable the **DTR** option in your serial monitor.

## Changelog

| Version | Release Date | Update Description |
| :-----: | :----------: | :----------------: |
| T-PICO-2350 V1.2 | 2024-01-01 | Initial version |
