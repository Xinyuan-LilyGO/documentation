---
title: LILYGO T-Connect Pro Lite
show_source: false
tags: ESP32-S3, LoRa, CAN, Ethernet, RS485, Industrial
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t-connect-pro?variant=52093076308149" />
<SkuBadge sku="H788" />
<SkuBadge sku="H788-01" />
<SkuBadge sku="H788-03" />
<SkuBadge sku="H788-02" />

<ImageGallery :columns="3" :images="[
  { src: '/products/t-connect-series/t-connect-pro-lite/index/image/t-connect-pro-lite-1.jpg', alt: 'T-Connect Pro Lite' }
]" />

## Overview

T-Connect Pro Lite is the independent no-display hardware version of T-Connect Pro. It uses an ESP32-S3 and integrates LoRa, Ethernet, CAN, RS485/RS232, and relay interfaces. It has a different hardware configuration from the T-Connect Pro with its ST7796 touch display, so display and touch examples from the display version do not apply directly. The H788 SKUs share this document because only the LoRa frequency changes.

| Radio version | SKU |
| :-- | :-- |
| 915 MHz | `H788` |
| 868 MHz | `H788-01` |
| 920 MHz | `H788-03` |
| 433 MHz | `H788-02` |

## Quick Start

<ProductFirmwareFlasher />

### Example Applications

- [T-Connect-Pro examples](https://github.com/Xinyuan-LilyGO/T-Connect-Pro/tree/main/examples/Original_Test)
- [CAN examples](https://github.com/Xinyuan-LilyGO/T-Connect-Pro/tree/main/examples/CAN)
- [RS485 examples](https://github.com/Xinyuan-LilyGO/T-Connect-Pro/tree/main/examples/RS485)
- [Ethernet examples](https://github.com/Xinyuan-LilyGO/T-Connect-Pro/tree/main/examples/Ethernet_HTTP)

### PlatformIO

Clone [T-Connect-Pro](https://github.com/Xinyuan-LilyGO/T-Connect-Pro), select an example for the no-display configuration in `platformio.ini`, and upload it.

### Arduino

Install [Arduino IDE](https://www.arduino.cc/en/software) and the ESP32 board package. Select **ESP32S3 Dev Module**, then follow the repository configuration.

### Development Platforms

1. [PlatformIO](https://platformio.org/)
2. [Arduino IDE](https://www.arduino.cc/en/software)


## Related Videos

<!-- Pending verification. Add authoritative product videos here. -->

## Key Features

- ESP32-S3 dual-core LX7, 16 MB Flash, 8 MB PSRAM
- LoRa, W5500 Ethernet, CAN, RS485/RS232
- 10 A relay output and 12–24 V DC wide-voltage input
- No ST7796 display or CST226SE touch module, with the industrial interfaces retained
- H788 SKUs differ only in LoRa frequency

## Specifications

| Component | Specification |
| :-- | :-- |
| MCU | ESP32-S3-R8 |
| Flash / PSRAM | 16 MB / 8 MB |
| LoRa | SX1262 / HPD16A, frequency selected by SKU |
| Ethernet | W5500 |
| CAN | TD501MCANFD |
| RS485 / RS232 | TD501D485H-A / TD501D232H |
| Relay | 10 A output |
| Power input | 12–24 V DC / 5 V USB |

## Pinout

<img src="/products/t-connect-series/t-connect-pro-lite/index/image/t-connect-pro-lite-pinout.jpg" alt="T-Connect Pro Lite Pinout" width=100%>

### Pin Mapping

#### QWIIC 1 (I2C)

| QWIIC 1  | SDA    | SCL    |
| :------: | :----: | :----: |
| ESP32-S3 | GPIO39 | GPIO40 |

#### QWIIC 2 (I2C)

| QWIIC 2  | SDA   | SCL   |
| :------: | :---: | :---: |
| ESP32-S3 | GPIO2 | GPIO1 |

#### UART

| UART     | TX     | RX     |
| :------: | :----: | :----: |
| ESP32-S3 | GPIO16 | GPIO15 |

#### LoRa

| SX1262   | CS     | INT/DIO1 | RST    | SCLK   | MOSI   | MISO   | BUSY   |
| :------: | :----: | :------: | :----: | :----: | :----: | :----: | :----: |
| ESP32-S3 | GPIO14 | GPIO45   | GPIO42 | GPIO12 | GPIO11 | GPIO13 | GPIO38 |

#### Ethernet

| W5500    | CS     | MOSI   | SCLK   | MISO   | RST    | INT   |
| :------: | :----: | :----: | :----: | :----: | :----: | :---: |
| ESP32-S3 | GPIO10 | GPIO11 | GPIO12 | GPIO13 | GPIO48 | GPIO9 |

The SX1262 and W5500 share the SPI bus. Their chip selects are GPIO14 and GPIO10, respectively.

#### RS232

| RS232    | TX    | RX    |
| :------: | :---: | :---: |
| ESP32-S3 | GPIO4 | GPIO5 |

#### RS485

| RS485    | TX     | RX     |
| :------: | :----: | :----: |
| ESP32-S3 | GPIO17 | GPIO18 |

#### CAN

| CAN      | TX    | RX    |
| :------: | :---: | :---: |
| ESP32-S3 | GPIO6 | GPIO7 |

#### Relay

| Relay    | RELAY |
| :------: | :---: |
| ESP32-S3 | GPIO8 |

#### RGB LED

| WS2812   | DATA1  | DATA2 | DATA3  | DATA4  |
| :------: | :----: | :---: | :----: | :----: |
| ESP32-S3 | GPIO46 | GPIO3 | GPIO21 | GPIO41 |

#### Buttons

| Button   | A      | B      | BOOT  |
| :------: | :----: | :----: | :---: |
| ESP32-S3 | GPIO39 | GPIO40 | GPIO0 |

Buttons A and B share GPIO39 and GPIO40 with QWIIC 1 SDA and SCL, respectively.

## Dimensions

![T-Connect Pro Lite Dimensions](/products/t-connect-series/t-connect-pro-lite/index/image/t-connect-pro-lite-dimensions.jpg)

## Package Contents

- 1 × T-Connect Pro Lite
- Antenna and accessories depend on the current store SKU

![T-Connect Pro Lite Package Contents](/products/t-connect-series/t-connect-pro-lite/index/image/package-contents-1.jpg)

## Schematic

- [T-Connect-Pro V1.0](/products/t-connect-series/t-connect-pro/index/hardware/T-Connect-Pro_V1.0.pdf)
- [T-Connect-Pro V1.1](/products/t-connect-series/t-connect-pro/index/hardware/T-Connect-Pro_v1.1.pdf)

## Datasheets

- [ESP32-S3 Datasheet](/datasheet/esp32-s3_datasheet_en.pdf)
- [SX1262 Datasheet](/datasheet/DS_SX1261-2_V2_1.pdf)
- [W5500 Datasheet](/datasheet/W5500_Datasheet.pdf)

## Software Development

- [T-Connect-Pro GitHub repository](https://github.com/Xinyuan-LilyGO/T-Connect-Pro)

### Dependencies

Use the `platformio.ini` and library directory in the repository as the reference.

## FAQ

* **Q. Does T-Connect Pro Lite have a display?**<br>
  A. No. H788 is the no-display family. See the T-Connect Pro page for the display version.

* **Q. Do the H788 SKUs require different code?**<br>
  A. The PCB and interfaces are shared. The primary difference is the LoRa frequency, so select the matching radio configuration for the SKU.

## Changelog

| Version | Release Date | Update Description |
| :-- | :-- | :-- |
| T-Connect Pro Lite | — | No-display hardware version, sold as H788 LoRa-frequency SKUs |
