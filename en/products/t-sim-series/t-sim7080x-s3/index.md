---
title: T-SIM7080X-S3
show_source: false
tags: ESP32-S3, SIM7080G, NB-IoT, Cat-M1, GNSS, GPS, IoT, LTE
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t-sim7080-s3" />
<SkuBadge sku="H606" />

<ImageGallery :columns="3" :images="[
  { src: '/products/t-sim-series/t-sim7080x-s3/index/image/t-sim7080x-s3-1.jpg', alt: 'T-SIM7080X-S3 front view' },
  { src: '/products/t-sim-series/t-sim7080x-s3/index/image/t-sim7080x-s3-2.jpg', alt: 'T-SIM7080X-S3 back view' },
  { src: '/products/t-sim-series/t-sim7080x-s3/index/image/t-sim7080x-s3-3.jpg', alt: 'T-SIM7080X-S3 dimensions' },
  { src: '/products/t-sim-series/t-sim7080x-s3/index/image/t-sim7080x-s3-info-1.jpg', alt: 'T-SIM7080X-S3 specifications part 1' },
  { src: '/products/t-sim-series/t-sim7080x-s3/index/image/t-sim7080x-s3-info-2.jpg', alt: 'T-SIM7080X-S3 specifications part 2' },
]" />

## Overview

LILYGO T-SIM7080X-S3 is a compact IoT development board combining the **ESP32-S3** dual-core LX7 processor with the **SIM7080G** multi-band Cat-M / NB-IoT module. It adds Wi-Fi 4, Bluetooth 5.0 LE, and optional GNSS positioning, making it well-suited for low-power wide-area network (LPWAN) applications such as asset tracking, smart metering, and remote sensor nodes. The board integrates an onboard PMU with short-circuit and overload protection, an 18650 battery holder, a solar charging input (4.4 V–6 V), a TF card slot, and a nano SIM slot. Two USB ports are provided: USB-C for ESP32-S3 programming and a Micro-USB port dedicated to SIM7080G firmware upgrades.

## Quick Start

> See the same-directory [Quick Start Guide](quick-start.md) for detailed steps.

<ProductFirmwareFlasher />

### Example Applications

| Example | PlatformIO/Arduino | ESP-IDF | Description |
| :-----: | :----------------: | :-----: | :---------: |
| [LilyGo-T-SIM7080G](https://github.com/Xinyuan-LilyGO/LilyGo-T-SIM7080G) | ✓ | | NB-IoT, Cat-M, GPS, BLE5, deep sleep examples |

### PlatformIO

1. Install [Visual Studio Code](https://code.visualstudio.com/) and [Python](https://www.python.org/)
2. Search for and install the **PlatformIO IDE** extension in VS Code
3. Open the `LilyGo-T-SIM7080G` project folder
4. Select your target example in `platformio.ini`
5. Click **✓** to compile, connect via USB-C, click **→** to upload

### Arduino

1. Install [Arduino IDE](https://www.arduino.cc/en/software)
2. Install [Arduino ESP32](https://docs.espressif.com/projects/arduino-esp32/en/latest/)
3. In **Tools** → **Board**, configure:

| Arduino IDE Setting | Value |
| :-----------------: | :---: |
| Board | **ESP32S3 Dev Module** |
| Port | Your port |
| USB CDC On Boot | Enable |
| CPU Frequency | 240 MHz (WiFi) |
| Flash Mode | **QIO 80 MHz** |
| Flash Size | **16MB (128Mb)** |
| Partition Scheme | **16M Flash (3MB APP/9.9MB FATFS)** |
| PSRAM | **OPI PSRAM** |
| Upload Mode | **UART0/Hardware CDC** |
| Upload Speed | 921600 |
| USB Mode | **CDC and JTAG** |

4. Click **Upload**

### Development Platforms

1. [ESP-IDF](https://www.espressif.com/en/products/sdks/esp-idf)
2. [Arduino IDE](https://www.arduino.cc/en/software)


## Related Videos

- [How to update firmware on SIM7080G series modules](https://www.youtube.com/watch?v=lGctqLDGHz4)

## Key Features

- ESP32-S3 dual-core LX7 @ 240 MHz, Wi-Fi 4 + Bluetooth 5.0 LE
- SIM7080G multi-band Cat-M1 / NB-IoT module (global frequency bands)
- GNSS positioning (GPS, optional concurrent with data — note: Cat-M/NB and GPS cannot run simultaneously)
- Solar charging input 4.4 V–6 V for off-grid deployment
- 18650 battery holder with onboard PMU (short circuit + overload protection)
- TF card slot and nano SIM card slot
- USB-C for programming; Micro-USB for SIM7080G firmware upgrade
- 16 MB Flash, 8 MB PSRAM (Octal SPI — GPIO 35–37 reserved)

## Specifications

| Parameter | Value |
| --- | --- |
| SOC | ESP32-S3 dual-core LX7 @ 240 MHz |
| Flash | 16 MB |
| PSRAM | 8 MB (Octal SPI) |
| Wireless | Wi-Fi 4 (2.4 GHz 802.11 b/g/n), Bluetooth 5.0 LE |
| Cellular | SIM7080G — Cat-M1 / NB-IoT (multi-band global) |
| GNSS | GPS (via SIM7080G, not concurrent with cellular data) |
| SIM | Nano SIM |
| Storage | TF card slot |
| Power | USB-C, 18650 battery, solar input 4.4 V–6 V |
| USB | USB-C (ESP32-S3) + Micro-USB (SIM7080G firmware) |
| Weight | <!-- placeholder --> |
| Package size | <!-- placeholder --> |

![T-SIM7080X-S3 Specifications Part 1](/products/t-sim-series/t-sim7080x-s3/index/image/t-sim7080x-s3-info-1.jpg)

![T-SIM7080X-S3 Specifications Part 2](/products/t-sim-series/t-sim7080x-s3/index/image/t-sim7080x-s3-info-2.jpg)

## Pinout

<img src="/products/t-sim-series/t-sim7080x-s3/index/image/t-sim7080x-s3-pinout.jpg" alt="T-SIM7080G-S3 pinout" width=100%>

### Pin Mapping

#### Cellular Modem

| SIM7080G | PWR    | DTR    | RI    | RXD   | TXD   |
| :------: | :----: | :----: | :---: | :---: | :---: |
| ESP32-S3 | GPIO41 | GPIO42 | GPIO3 | GPIO4 | GPIO5 |

#### Power Management

| AXP2101  | SDA    | SCL   | INT   |
| :------: | :----: | :---: | :---: |
| ESP32-S3 | GPIO15 | GPIO7 | GPIO6 |

#### Optional Camera

| Camera   | RESET  | XCLK  | SIOD  | SIOC  | Y9    | Y8     | Y7     | Y6     | Y5     | Y4     | Y3     | Y2     | VSYNC  | HREF   | PCLK   |
| :------: | :----: | :---: | :---: | :---: | :---: | :----: | :----: | :----: | :----: | :----: | :----: | :----: | :----: | :----: | :----: |
| ESP32-S3 | GPIO18 | GPIO8 | GPIO2 | GPIO1 | GPIO9 | GPIO10 | GPIO11 | GPIO13 | GPIO21 | GPIO48 | GPIO47 | GPIO14 | GPIO16 | GPIO17 | GPIO12 |

#### TF Card

| TF       | CMD    | CLK    | DATA0  |
| :------: | :----: | :----: | :----: |
| ESP32-S3 | GPIO39 | GPIO38 | GPIO40 |

The TF card uses a 1-bit SD interface. The FSPI signals below are alternate functions of the header pins.

#### UART

| UART     | U0CTS  | U1TXD  | U1RXD  | TXD    | RXD    |
| :------: | :----: | :----: | :----: | :----: | :----: |
| ESP32-S3 | GPIO16 | GPIO17 | GPIO18 | GPIO43 | GPIO44 |

#### Clock Outputs

| Clock    | CLK_OUT1 | CLK_OUT2 |
| :------: | :------: | :------: |
| ESP32-S3 | GPIO43   | GPIO44   |

#### Capacitive Touch Channels

| Touch    | TOUCH08 | TOUCH03 | TOUCH01 | TOUCH02 |
| :------: | :-----: | :-----: | :-----: | :-----: |
| ESP32-S3 | GPIO8   | GPIO3   | GPIO1   | GPIO2   |

#### FSPI (Left Header)

| FSPI     | HD    | CS0    | D      | CLK    | Q      | WP     |
| :------: | :---: | :----: | :----: | :----: | :----: | :----: |
| ESP32-S3 | GPIO9 | GPIO10 | GPIO11 | GPIO12 | GPIO13 | GPIO14 |

#### FSPI (Right Header)

| FSPI     | Q      | CLK    | D      |
| :------: | :----: | :----: | :----: |
| ESP32-S3 | GPIO37 | GPIO36 | GPIO35 |

The camera shares pins with the left FSPI header and some UART and touch signals. Leave those alternate functions disabled while using the camera.

## Dimensions

<!-- PCB and enclosure dimension diagrams. -->

## Package Contents

- 1 × T-SIM7080-S3
- 1 × LTE antenna
- 1 × GPS antenna
- 1 × power cable
- 2 × pins


![Packaging contents image 1](/products/t-sim-series/t-sim7080x-s3/index/image/package-contents-1.jpg)

## Schematic

* [T-SIM7080G Schematic](/products/t-sim-series/t-sim7080x-s3/index/hardware/T-SIM7080G_Schematic.pdf)

## Datasheets

<!-- Links to SOC and peripheral datasheets. -->

## Software Development

* [LilyGo-T-SIM7080G GitHub Repository](https://github.com/Xinyuan-LilyGO/LilyGo-T-SIM7080G)

## FAQ

* **Q. Why is the SIM card not detected?**<br>
  A. Insert the SIM card before powering on. Hot-inserting after the SIM7080G has started will not be detected.

* **Q. How do I turn off the board?**<br>
  A. Press and hold `PWRKEY` for 6 seconds to power off. Press it for 128 ms to power on.

* **Q. Can GPIO35–37 be used?**<br>
  A. No. These pins are used internally by the Octal SPI PSRAM.

## Changelog

| Version | Date | Notes |
| --- | --- | --- |
| V1.0 | | Initial release |
