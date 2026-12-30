---
title: T-Connect Pro
show_source: false
tags: ESP32-S3, LoRa, CAN, Ethernet, Industrial
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t-connect-pro?variant=45141487517877" />
<SkuBadge sku="H761" />
<SkuBadge sku="H761-01" />
<SkuBadge sku="H761-03" />
<SkuBadge sku="H761-02" />

<ImageGallery :columns="3" :images="[
  { src: '/products/t-connect-series/t-connect-pro/index/image/t-connect-pro-1.jpg', alt: 'T-Connect Pro front view' },
  { src: '/products/t-connect-series/t-connect-pro/index/image/t-connect-pro-2.jpg', alt: 'T-Connect Pro side view' }
]" />

## Overview

T-Connect Pro is a 3-layer stackable industrial-grade module based on **ESP32-S3-R8** (16 MB Flash, 8 MB PSRAM). It integrates **SX1262 LoRa** (HPD16A, 433–920 MHz), **ST7796 TFT LCD** (222 × 480, SPI) with **CST226SE** capacitive touch, **W5500 Ethernet**, **CAN** (TD501MCANFD), **RS485** (TD501D485H-A), **RS232** (TD501D232H), and a 10 A relay. It accepts **12–24 V DC** and is suitable for industrial automation and IoT terminals.

The display-version PCB and enclosure are shared across the H761 sales options. Only the LoRa frequency changes.

The no-display H788 series is a separate hardware configuration. See [T-Connect Pro Lite](../t-connect-pro-lite/).

| Radio version | SKU |
| :-- | :-- |
| 915 MHz | `H761` |
| 868 MHz | `H761-01` |
| 920 MHz | `H761-03` |
| 433 MHz | `H761-02` |

## Quick Start

> See the same-directory [Quick Start Guide](quick-start.md) for detailed steps.

<ProductFirmwareFlasher product-id="t-connect-pro" />

### Example Applications

| Example | PlatformIO/Arduino | ESP-IDF | Description |
| :-----: | :----------------: | :-----: | :---------: |
| [Original_Test](https://github.com/Xinyuan-LilyGO/T-Connect-Pro/tree/main/examples/Original_Test) | ✓ | | Factory program |
| [CAN](https://github.com/Xinyuan-LilyGO/T-Connect-Pro/tree/main/examples/CAN) | ✓ | | CAN bus communication |
| [RS485](https://github.com/Xinyuan-LilyGO/T-Connect-Pro/tree/main/examples/RS485) | ✓ | | RS485 communication |
| [RS485_2](https://github.com/Xinyuan-LilyGO/T-Connect-Pro/tree/main/examples/RS485_2) | ✓ | | RS485 communication (variant) |
| [Ethernet_HTTP](https://github.com/Xinyuan-LilyGO/T-Connect-Pro/tree/main/examples/Ethernet_HTTP) | ✓ | | Ethernet HTTP client |
| [Ethernet_Relay](https://github.com/Xinyuan-LilyGO/T-Connect-Pro/tree/main/examples/Ethernet_Relay) | ✓ | | Ethernet relay control |
| [Ethernet_Scan](https://github.com/Xinyuan-LilyGO/T-Connect-Pro/tree/main/examples/Ethernet_Scan) | ✓ | | Ethernet network scan |
| [GFX](https://github.com/Xinyuan-LilyGO/T-Connect-Pro/tree/main/examples/GFX) | ✓ | | Display test |
| [GFX_SX1262](https://github.com/Xinyuan-LilyGO/T-Connect-Pro/tree/main/examples/GFX_SX1262) | ✓ | | Display + LoRa combined |
| [CST226SE](https://github.com/Xinyuan-LilyGO/T-Connect-Pro/tree/main/examples/CST226SE) | ✓ | | Touch screen test |
| [Relay](https://github.com/Xinyuan-LilyGO/T-Connect-Pro/tree/main/examples/Relay) | ✓ | | Relay control |
| [SX126x_PingPong](https://github.com/Xinyuan-LilyGO/T-Connect-Pro/tree/main/examples/SX126x_PingPong) | ✓ | | LoRa ping-pong test |
| [raw](https://github.com/Xinyuan-LilyGO/T-Connect-Pro/tree/main/examples/raw_halconfig) | ✓ | | LoRa raw transmission |
| [ttn_abp](https://github.com/Xinyuan-LilyGO/T-Connect-Pro/tree/main/examples/ttn_abp_halconfig) | ✓ | | TTN ABP activation |
| [ttn_otaa](https://github.com/Xinyuan-LilyGO/T-Connect-Pro/tree/main/examples/ttn_otaa_halconfig_us915) | ✓ | | TTN OTAA activation |

### PlatformIO

1. Install [Visual Studio Code](https://code.visualstudio.com/) and [Python](https://www.python.org/)
2. Search for and install the **PlatformIO IDE** extension in VS Code
3. Clone the [T-Connect-Pro](https://github.com/Xinyuan-LilyGO/T-Connect-Pro) repository
4. Open `platformio.ini` and under `[platformio]` uncomment the desired environment
5. Click **✓** to compile, click **→** to upload

### Arduino

1. Install [Arduino IDE](https://www.arduino.cc/en/software)
2. Add ESP32 boards URL: `https://raw.githubusercontent.com/espressif/arduino-esp32/gh-pages/package_esp32_index.json`
3. Copy the project `libraries` folder to your Arduino libraries folder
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

1. [PlatformIO](https://platformio.org/)
2. [Arduino IDE](https://www.arduino.cc/en/software)


## Related Videos

- [MicroPython setup and demo on T-Connect Pro](https://www.youtube.com/watch?v=5VYlltTAFGA)

## Key Features

- ESP32-S3-R8 dual-core LX7 @ 240 MHz, 16 MB Flash, 8 MB PSRAM, Wi-Fi + BT 5.0
- SX1262 LoRa (HPD16A, 433–920 MHz), W5500 Ethernet
- ST7796 TFT LCD 222 × 480, CST226SE capacitive touch
- CAN (TWAI), RS485, RS232 industrial protocols; 10 A relay
- 12–24 V DC input, 3-layer stackable design

## Specifications

<img src="/products/t-connect-series/t-connect-pro/index/image/t-connect-pro-info.jpg" alt="T-Connect Pro overview" width=100%>

| Feature | Specification |
| :------------------------------: | :------------------------------: |
| MCU | ESP32-S3-R8 |
| Flash | 16 MB |
| PSRAM | 8 MB (Octal SPI) |
| Wi-Fi | 2.4 GHz 802.11 b/g/n |
| Bluetooth | Bluetooth 5.0 LE |
| LoRa | SX1262 (HPD16A), 433–920 MHz |
| Ethernet | W5500 (SPI) |
| Display | ST7796 TFT LCD, 222 × 480 (SPI) |
| Touch | CST226SE (I²C) |
| CAN | TD501MCANFD (TWAI) |
| RS485 | TD501D485H-A (UART) |
| RS232 | TD501D232H (UART) |
| Relay | 10 A output |
| IMU | BMA423 (I²C) |
| USB | 1 × Type-C (USB + OTG) |
| Power Input | 12–24 V DC or 5 V/500 mA USB |
| Expansion | 1 × QWIIC |
| Mounting Holes | 4 × M3 |
| Dimensions | 88 × 72 × 60 mm (with base) |

## Pinout

<img src="/products/t-connect-series/t-connect-pro/index/image/t-connect-pro-pinout.jpg" alt="T-Connect Pro pin diagram" width=100%>

### Pin Mapping

#### Display

| ST7796   | MOSI   | MISO   | DC     | SCLK   | CS     | BL     |
| :------: | :----: | :----: | :----: | :----: | :----: | :----: |
| ESP32-S3 | GPIO11 | GPIO13 | GPIO41 | GPIO12 | GPIO21 | GPIO46 |

#### Touch

| CST226SE | SDA    | SCL    | RST    | INT   |
| :------: | :----: | :----: | :----: | :---: |
| ESP32-S3 | GPIO39 | GPIO40 | GPIO47 | GPIO3 |

#### Ethernet

| W5500    | MOSI   | MISO   | RST    | SCLK   | CS     | INT   |
| :------: | :----: | :----: | :----: | :----: | :----: | :---: |
| ESP32-S3 | GPIO11 | GPIO13 | GPIO48 | GPIO12 | GPIO10 | GPIO9 |

#### LoRa

| SX1262   | MOSI   | MISO   | RST    | SCLK   | CS     | INT/DIO1 | BUSY   |
| :------: | :----: | :----: | :----: | :----: | :----: | :------: | :----: |
| ESP32-S3 | GPIO11 | GPIO13 | GPIO42 | GPIO12 | GPIO14 | GPIO45   | GPIO38 |

The ST7796, W5500 and SX1262 share an SPI bus. Each has a separate CS pin.

#### RS485

| TD501D485H-A | UART_TX | UART_RX |
| :----------: | :-----: | :-----: |
| ESP32-S3     | GPIO17  | GPIO18  |

#### RS232

| TD501D232H | UART_TX | UART_RX |
| :--------: | :-----: | :-----: |
| ESP32-S3   | GPIO4   | GPIO5   |

#### CAN

| TD501MCANFD | TWAI_TX | TWAI_RX |
| :---------: | :-----: | :-----: |
| ESP32-S3    | GPIO6   | GPIO7   |

## Dimensions

<img src="/products/t-connect-series/t-connect-pro/index/image/t-connect-pro-3.jpg" alt="T-Connect Pro dimension diagram" width=100%>

## Package Contents

- 1 × T-Connect Pro
- 1 × antenna

![Packaging contents image 1](/products/t-connect-series/t-connect-pro/index/image/package-contents-1.jpg)

## Schematic

* [T-Connect-Pro_V1.0 Schematic](/products/t-connect-series/t-connect-pro/index/hardware/T-Connect-Pro_V1.0.pdf)
* [T-Connect-Pro_V1.1 Schematic](/products/t-connect-series/t-connect-pro/index/hardware/T-Connect-Pro_v1.1.pdf)

## Datasheets

* [ESP32-S3 Datasheet](/datasheet/esp32-s3_datasheet_en.pdf)
* [HPD16A Module](/datasheet/HPDTEK_HPD16A_TCXO_V1.1.pdf)
* [SX1262 Datasheet](/datasheet/DS_SX1261-2_V2_1.pdf)
* [TD501MCANFD](/datasheet/TD501MCANFD_MORNSUN.pdf)
* [TD501D485H-A](/datasheet/TD501D485H-A_K-CUT.pdf)
* [TD501D232H](/datasheet/TD501D232H_WJ146289.pdf)

## Software Development

* [T-Connect-Pro GitHub Repository](https://github.com/Xinyuan-LilyGO/T-Connect-Pro)

### Dependent Libraries

* [Arduino_DriveBus-1.1.2](https://github.com/Llgok/Arduino_DriveBus)
* [RadioLib-6.6.0](https://github.com/jgromes/RadioLib)
* [Arduino_GFX](https://github.com/moononournation/Arduino_GFX)
* [Ethernet_V2.0.0](https://docs.arduino.cc/libraries/ethernet/)

## FAQ

* **Q. Why does my board keep failing to upload programs?**
  A. Hold down the **BOOT** button and try uploading again.

* **Q. What frequency bands does the LoRa module support?**
  A. The LoRa module supports 433–920 MHz. Select the appropriate band per regional regulations.

* **Q. Are there any GPIO conflicts when using LoRa with Wi-Fi or Bluetooth?**
  A. No, Wi-Fi and Bluetooth are built-in chip functions with no GPIO conflicts.

## Changelog

| Version | Release Date | Update Description |
| :-----: | :----------: | :----------------: |
| T-Connect Pro V1.0 | — | Initial version |
