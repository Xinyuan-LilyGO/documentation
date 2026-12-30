---
title: T-Echo-Plus
show_source: false
tags: NRF52840, LoRa, SX1262, E-Ink, Meshtastic, GPS, BLE, BHI260AP
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/en-us/products/t-echo-plus" />
<SkuBadge sku="K275-A-01" />
<SkuBadge sku="K275-A" />
<SkuBadge sku="K275-A-02" />
<SkuBadge sku="K275-A-03" />
<SkuBadge sku="K275-01" />
<SkuBadge sku="K275" />
<SkuBadge sku="K275-02" />
<SkuBadge sku="K275-03" />
<SkuBadge sku="K275-C-01" />
<SkuBadge sku="K275-C" />
<SkuBadge sku="K275-C-02" />
<SkuBadge sku="K275-C-03" />
<SkuBadge sku="K275-B-01" />
<SkuBadge sku="K275-B" />
<SkuBadge sku="K275-B-02" />
<SkuBadge sku="K275-B-03" />
<SkuBadge sku="K269-A-01" />
<SkuBadge sku="K269-A" />
<SkuBadge sku="K269-A-02" />
<SkuBadge sku="K269-A-03" />
<SkuBadge sku="K269-01" />
<SkuBadge sku="K269" />
<SkuBadge sku="K269-02" />
<SkuBadge sku="K269-03" />
<SkuBadge sku="K269-C-01" />
<SkuBadge sku="K269-C" />
<SkuBadge sku="K269-C-02" />
<SkuBadge sku="K269-C-03" />
<SkuBadge sku="K269-B-01" />
<SkuBadge sku="K269-B" />
<SkuBadge sku="K269-B-02" />
<SkuBadge sku="K269-B-03" />
<SkuBadge sku="DEK269" />
<SkuBadge sku="USK269-A" />

<ImageGallery :columns="3" :images="[
  { src: '/products/t-echo-series/t-echo-plus/index/image/t-echo-plus-1.jpg', alt: 'T-Echo-Plus front view' },
  { src: '/products/t-echo-series/t-echo-plus/index/image/t-echo-plus-2.jpg', alt: 'T-Echo-Plus back view' },
  { src: '/products/t-echo-series/t-echo-plus/index/image/t-echo-plus-3.jpg', alt: 'T-Echo-Plus dimensions' },
  { src: '/products/t-echo-series/t-echo-plus/index/image/t-echo-plus-info.jpg', alt: 'T-Echo-Plus specifications' },
]" />

## Overview

LILYGO T-Echo-Plus is an upgraded version of the T-Echo, designed with Meshtastic mesh networking in mind. It is powered by the **Nordic nRF52840** MCU with Bluetooth 5.0 and NFC, paired with a **Semtech SX1262 LoRa** transceiver (433/868/915 MHz). The board features a **1.54-inch e-ink display**, **L76K GNSS** receiver, **BHI260AP** intelligent sensor hub (IMU), a buzzer, and a vibration motor — making it ideal for off-grid communication, asset tracking, and portable Meshtastic nodes.

## Quick Start

> See the same-directory [Quick Start Guide](quick-start.md) for detailed steps.

<ProductFirmwareFlasher product-id="t-echo-plus" />

### Example Applications

| Example | PlatformIO/Arduino | ESP-IDF | Description |
| :-----: | :----------------: | :-----: | :---------: |
| [LilyGo-T-Echo](https://github.com/Xinyuan-LilyGO/LilyGo-T-Echo) | ✓ | | LoRa, e-ink, GPS, Meshtastic examples |

### PlatformIO

<!-- Pending verification: add the PlatformIO configuration or mark this platform not applicable. -->

### Arduino

1. Install [Arduino IDE](https://www.arduino.cc/en/software)
2. Add the **Adafruit nRF52** board package URL in Preferences
3. Install **Adafruit nRF52** boards from Board Manager
4. In **Tools → Board**, select **Adafruit Feather nRF52840 Express** or the T-Echo specific board
5. Upload

### Development Platforms

<!-- Pending verification: list supported development platforms or mark them not applicable. -->

### Meshtastic

Flash Meshtastic firmware directly from [flasher.meshtastic.org](https://flasher.meshtastic.org/) or use the Meshtastic Android/iOS app.

## Related Videos

- [Introducing the new T-Echo Plus version](https://www.youtube.com/watch?v=dnpQUUoGmmU)

## Key Features

- Nordic nRF52840 @ 64 MHz, Bluetooth 5.0 + NFC
- Semtech SX1262 LoRa (433/868/915 MHz), up to +22 dBm, sensitivity −139 dBm
- 1.54-inch e-ink display (ultra-low power, sunlight-readable)
- L76K GNSS (GPS/BeiDou/GLONASS/QZSS)
- BHI260AP intelligent sensor hub (6-axis IMU)
- Buzzer + vibration motor (upgraded vs. standard T-Echo)
- 2 MB Flash, 256 KB RAM (nRF52840)
- Li-Po battery support with charging
- Meshtastic compatible

## Specifications

| Parameter | Value |
| --- | --- |
| MCU | Nordic nRF52840, 64 MHz, Bluetooth 5.0 + NFC |
| Flash | 2 MB (MCU internal) |
| RAM | 256 KB |
| Wireless (LoRa) | SX1262, 433/868/915 MHz, +22 dBm |
| Wireless (BLE) | Bluetooth 5.0 |
| Display | 1.54-inch e-ink |
| GNSS | L76K (GPS/BeiDou/GLONASS/QZSS) |
| IMU | BHI260AP sensor hub |
| Alerts | Buzzer + vibration motor |
| USB | 1 × USB-C |
| Battery | Li-Po with charging |

![T-Echo-Plus Specifications](/products/t-echo-series/t-echo-plus/index/image/t-echo-plus-info.jpg)

## Pinout

<img src="/products/t-echo-series/t-echo-plus/index/image/t-echo-plus-pinout.jpg" alt="T-Echo-Plus Pinout" width=100%>

### Pin Mapping

#### LoRa

| SX1262   | MISO  | MOSI  | SCLK  | CS    | RST   | DIO1  | BUSY  | DIO3  |
| :------: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| nRF52840 | P0.23 | P0.22 | P0.19 | P0.24 | P0.25 | P0.20 | P0.17 | P0.21 |

#### GNSS

| L76K     | TX    | RX    | Wake  | Reset | PPS   |
| :------: | :---: | :---: | :---: | :---: | :---: |
| nRF52840 | P1.08 | P1.09 | P1.02 | P1.05 | P1.04 |

#### E-Paper Display

| E-Paper  | MISO  | MOSI  | SCLK  | CS    | DC    | RST   | BUSY  | BL    |
| :------: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| nRF52840 | P1.06 | P0.29 | P0.31 | P0.30 | P0.28 | P0.02 | P0.03 | P1.11 |

#### Buzzer

| Buzzer   | BUZZER |
| :------: | :----: |
| nRF52840 | P0.06  |

#### Vibration Motor

| Motor    | EN    |
| :------: | :---: |
| nRF52840 | P0.08 |

The motor driver uses I2C. Only the enable pin is labeled for the motor in the diagram.

#### IMU

| BHI260AP | SDA   | SCL   |
| :------: | :---: | :---: |
| nRF52840 | P0.26 | P0.27 |

#### RTC

| RTC      | RTC   |
| :------: | :---: |
| nRF52840 | P0.16 |

#### Battery Measurement

| Battery  | ADC   |
| :------: | :---: |
| nRF52840 | P0.04 |

#### Power

| Power    | EN    |
| :------: | :---: |
| nRF52840 | P0.12 |

## Dimensions

<!-- PCB and enclosure dimension diagrams. -->

## Package Contents


![Packaging contents image 1](/products/t-echo-series/t-echo-plus/index/image/package-contents-1.jpg)


## Schematic

<!-- Link to public schematic PDF or image. -->

## Datasheets

* [nRF52840 Datasheet](/datasheet/nRF52840_PS_v1.11.pdf)
* [SX1262 Datasheet](/datasheet/DS_SX1261_SX1262.pdf)

## Software Development

* [LilyGo-T-Echo GitHub Repository](https://github.com/Xinyuan-LilyGO/LilyGo-T-Echo)
* [Meshtastic Firmware](https://github.com/meshtastic/firmware)

## FAQ

* **Q. How do I flash Meshtastic?**
  A. Use the official Meshtastic flasher at [flasher.meshtastic.org](https://flasher.meshtastic.org/) and select the T-Echo device.

* **Q. What is the difference from the standard T-Echo?**
  A. The T-Echo-Plus adds a BHI260AP intelligent sensor hub, buzzer, and vibration motor compared to the standard T-Echo.

## Changelog

| Version | Date | Notes |
| --- | --- | --- |
| V1.0 | | Initial release with BHI260AP, buzzer, vibration motor |
