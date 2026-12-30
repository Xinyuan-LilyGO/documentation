---
title: LILYGO T-Display K230 Kit
show_source: false
tags: K230, AIoT, LoRa, AMOLED, RISC-V
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t-display-k230-kit" />

<SkuBadge sku="K256-03" />
<SkuBadge sku="K277" />

<ImageGallery :columns="3" :images="[
  { src: '/products/t-display-series/t-display-k230-kit/index/image/t-display-k230-kit-1.jpg', alt: 'T-Display K230 Kit product image' },
  { src: '/products/t-display-series/t-display-k230-kit/index/image/t-display-k230-kit-2.jpg', alt: 'T-Display K230 Kit front and back' },
  { src: '/products/t-display-series/t-display-k230-kit/index/image/t-display-k230-kit-3.jpg', alt: 'T-Display K230 Kit enclosure dimensions' }
]" />

## Overview

T-Display K230 Kit is an AIoT terminal kit based on the K230 AI chip. It integrates a 4.1-inch AMOLED display, 2MP camera, microphone, speaker, nRF52840 BLE, Ethernet, HDMI, USB, TF card, QWIIC, and nRF52840 expansion headers. The enclosure provides structural protection and interface cutouts, making it suitable for AI vision, edge computing, handheld demos, and peripheral expansion tests. Like T-Display-CM0, it supports the [T-Display Keyboard Expansion](../t-display-keyboard-expansion/). See [T-Display K230](../t-display-k230/) for the bare PCB version.

## Quick Start

> See the same-directory [Quick Start Guide](quick-start.md) for detailed steps.

<ProductFirmwareFlasher />

### Example Applications

<!-- Pending verification: add authoritative examples or mark this product not applicable. -->

### PlatformIO

<!-- Pending verification: add the PlatformIO configuration or mark this platform not applicable. -->

### Arduino

<!-- Pending verification: add the Arduino configuration or mark this platform not applicable. -->

### Development Platforms

<!-- Pending verification: list supported development platforms or mark them not applicable. -->

## Related Videos

- [LILYGO T-Display K230 Quick Start Guide](https://www.youtube.com/watch?v=lxcQWDoruOI)
- [Using T-Display K230 with keyboard on the go](https://www.youtube.com/watch?v=lmuDfnzagDg)

## Key Features

- K230 dual 64-bit RISC-V CPU, CPU1 1.6GHz + CPU0 800MHz
- Integrated KPU, DPU, GPU, and VPU for AI inference and multimedia processing
- 4.1-inch AMOLED display, 568 × 1232 resolution
- Onboard 2MP 1080P camera, microphone, speaker, and 3.5mm headphone jack
- Supports RTL8189FS SDIO Wi-Fi and onboard nRF52840 BLE; also includes RTL8152B 100 Mbps Ethernet, HDMI, USB, TF card, and QWIIC
- Board size 104 × 51 × 15.5mm, enclosure size approx. 110 × 58 × 30mm

## Specifications

<img src="/products/t-display-series/t-display-k230-kit/index/image/t-display-k230-kit-features.jpg" alt="T-Display K230 Kit specifications" width=100%>

<img src="/products/t-display-series/t-display-k230-kit/index/image/t-display-k230-kit-details.jpg" alt="T-Display K230 Kit interface details" width=100%>

| Feature | Specification |
| :--: | :--: |
| Main Processor | K230 dual 64-bit RISC-V CPU |
| CPU | CPU1 1.6GHz + CPU0 800MHz |
| AI / Multimedia | KPU + DPU + GPU + VPU |
| Display | 4.1-inch AMOLED, RGB 568 × 1232 |
| Camera | 2MP 1080P camera |
| Memory | 1 GB LPDDR4 |
| Wireless | RTL8189FS SDIO Wi-Fi; onboard nRF52840 BLE |
| LoRa | Optional SX1262 or LR2021 module |
| Network | RTL8152B 100 Mbps Ethernet |
| Video Output | HDMI 1080P 30FPS |
| Audio | Microphone, speaker, 3.5mm headphone jack |
| Storage | TF card |
| Expansion | QWIIC, nRF52840 GPIO expansion header, AHT20 temperature and humidity sensor |
| Power | USB 5V / 500mA |
| Board Size | 104 × 51 × 15.5mm |
| Enclosure Size | Approx. 110 × 58 × 30mm |

## Pinout

<img src="/products/t-display-series/t-display-k230-kit/index/image/t-display-k230-kit-pinmap.jpg" alt="T-Display K230 Kit pin diagram" width=100%>

### Pin Mapping

#### LoRa (Optional)

| LR2021 / SX1262 | EN     | IRQ    | RST   | CS     | SCK    | MOSI   | MISO   | BUSY   |
| :-------------: | :----: | :----: | :---: | :----: | :----: | :----: | :----: | :----: |
| K230            | GPIO44 | GPIO20 | GPIO5 | GPIO14 | GPIO15 | GPIO16 | GPIO17 | GPIO19 |

#### AMOLED Display

| AMOLED | EN     | RST    |
| :----: | :----: | :----: |
| K230   | GPIO25 | GPIO22 |

#### Touch

| Touch | RST    | INT    | SCL    | SDA    |
| :---: | :----: | :----: | :----: | :----: |
| K230  | GPIO24 | GPIO23 | GPIO36 | GPIO37 |

#### HDMI

| HDMI  | RST    | INT    | SCL    | SDA    |
| :---: | :----: | :----: | :----: | :----: |
| K230  | GPIO24 | GPIO23 | GPIO36 | GPIO37 |

Touch and HDMI share the I2C bus (GPIO36 and GPIO37), reset (GPIO24), and interrupt (GPIO23).

#### SD Card

| SD    | CMD    | CLK    | D0     | D1     | D2     | D3     |
| :---: | :----: | :----: | :----: | :----: | :----: | :----: |
| K230  | GPIO54 | GPIO55 | GPIO56 | GPIO57 | GPIO58 | GPIO59 |

#### Camera Cam0

| Cam0  | SCL    | SDA    |
| :---: | :----: | :----: |
| K230  | GPIO48 | GPIO49 |

#### nRF52840 UART

| nRF52840 | K230 TX → RX | K230 RX ← TX |
| :------: | :----------: | :----------: |
| K230     | GPIO3        | GPIO4        |

K230 TX (GPIO3) connects to nRF52840 RX. K230 RX (GPIO4) connects to nRF52840 TX.

#### Temperature and Humidity Sensor

| AHT20 | SDA (left label) | SDA (right label) |
| :---: | :--------------: | :---------------: |
| K230  | GPIO46           | GPIO47            |

The diagram labels both GPIO46 and GPIO47 as SDA and leaves SCL unassigned. The actual SDA and SCL assignments remain pending verification.

#### Audio Amplifier

| MAX98357A | DOUT   | CLK    | WS     |
| :-------: | :----: | :----: | :----: |
| K230      | GPIO35 | GPIO32 | GPIO33 |

#### nRF52840 Expansion Header

Count the header rows from top to bottom in the rear view. The two rows below list the left and right columns of contacts.

| Header row     | 1     | 2     | 3     | 4     | 5     | 6     | 7     | 8     | 9     | 10    | 11    | 12    | 13    | 14    | 15    | 16    | 17    | 18    | 19    | 20    |
| :------------: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| nRF52840 left  | GND   | P0_09 | P1_06 | P0_24 | P0_22 | P0_20 | P0_03 | P1_12 | P1_07 | P1_03 | P0_19 | P0_23 | P0_16 | P0_31 | P0_02 | P1_13 | P0_27 | P0_07 | P0_26 | GND   |
| nRF52840 right | P0_10 | P1_02 | P1_04 | P0_17 | P0_15 | P0_30 | P0_28 | P1_14 | P1_11 | P1_05 | P1_01 | P0_21 | P0_25 | P0_29 | P1_15 | P1_10 | P0_05 | 5V    | 3.3V  | GND   |

## Dimensions

<img src="/products/t-display-series/t-display-k230-kit/index/image/t-display-k230-kit-3.jpg" alt="T-Display K230 Kit enclosure dimensions" width=100%>

## Package Contents

![T-Display K230 Kit official package contents](https://cdn.shopify.com/s/files/1/0617/7190/7253/files/LILYGO_2_82a2cf5e-7afd-45a8-ab6f-43ee2ced5285.jpg?v=1787205617)

> The image comes from the official LILYGO shop page. Accessories depend on the selected SKU.

## Schematic

* [T-Display K230 V1.0 Schematic](/products/t-display-series/t-display-k230/index/hardware/T-Display-K230_V1.0_Schematic.pdf)

## Datasheets

* [K230 Datasheet (offline edition)](/datasheet/K230_Datasheet.pdf)
* [K230 SDK User Guide (offline edition)](/datasheet/K230_SDK_User_Guide.pdf)

## Software Development

- [T-Display-K230 CanMV/RT-Smart repository](https://github.com/Xinyuan-LilyGO/T-Display-K230_canmv_rt)
- [T-Display-K230 BSP](https://github.com/Xinyuan-LilyGO/T-Display-K230)
- [K230 SDK](https://github.com/kendryte/k230_sdk)
- [K230 CanMV](https://github.com/kendryte/k230_canmv/)

### Dependent Libraries

- [K230 SDK](https://github.com/kendryte/k230_sdk)
- [K230 CanMV](https://github.com/kendryte/k230_canmv/)

## FAQ

* **Q. How does T-Display K230 Kit differ from the bare PCB version?**  
  A. The kit adds the enclosure, nRF52840 BLE, speaker, QWIIC, and AHT20 temperature and humidity sensor. See [T-Display K230](../t-display-k230/) for the bare PCB version.

## Changelog

| Version | Date | Update Description |
| :-----: | :---: | :----------------: |
| — | — | Pending verification |
