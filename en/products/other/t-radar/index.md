---
title: T-Radar
show_source: false
tags: Radar, 60GHz, A121, High Precision, IoT, Sensing
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t-radar" />
<SkuBadge sku="H746" />
<ImageGallery :columns="3" :images="[
  { src: '/products/other/t-radar/index/image/t-radar-1.jpg', alt: 'T-Radar front view' },
  { src: '/products/other/t-radar/index/image/t-radar-pin.jpg', alt: 'T-Radar pin diagram' },
  { src: '/products/other/t-radar/index/image/t-radar-set.jpg', alt: 'T-Radar installation diagram' }
]" />

## Overview

LILYGO T-Radar V1.0 is a high-precision proximity detection expansion board based on the **60 GHz A121 radar chip** using **Pulsed Coherent Radar (PCR) technology**. Enables distance measurement up to **20 meters** with **millimeter-level absolute accuracy** and **micrometer-level relative accuracy**. Suitable for motion sensing, material identification, object tracking, and vital sign detection (breathing, heart rate). T-Radar requires an external host board for power, communication, and data processing, and cannot run an application independently.

## Quick Start

> See the same-directory [Quick Start Guide](quick-start.md) for detailed steps.

<ProductFirmwareFlasher product-id="t-radar" />

### Example Applications

| Example | PlatformIO/Arduino | ESP-IDF | Description |
| :-----: | :----------------: | :-----: | :---------: |

### PlatformIO

<!-- Pending verification: add the PlatformIO configuration or mark this platform not applicable. -->

### Arduino

<!-- Pending verification: add the Arduino configuration or mark this platform not applicable. -->

### Development Platforms

1. [Visual Studio Code](https://code.visualstudio.com/)
2. [Arduino IDE](https://www.arduino.cc/en/software)

### Installation

1. Connect T-Radar to a compatible LILYGO mainboard (e.g., T3, T-Beam) via pin headers
2. Ensure the mainboard provides sufficient I/O and power (3.3 V / 5 V)
3. Download and install the radar driver library
4. Initialize via I²C or SPI interface
5. Configure measurement mode (distance, motion, vital signs)
6. Read radar data and apply filtering as needed


## Related Videos

<!-- Pending verification. Add authoritative product information here. -->

## Key Features

- A121 60 GHz Pulsed Coherent Radar (PCR)
- Maximum measurement range: 20 meters
- Absolute accuracy: millimeter level; relative accuracy: micrometer level
- Supports: motion detection, material classification, object tracking, breathing, heart rate
- Configurable I²C / SPI communication interface
- Plug-and-play expansion board, compatible with major LILYGO mainboards

## Specifications

| Feature | Specification |
| :------------------------------: | :------------------------------: |
| Radar Chip | A121 60 GHz PCR |
| Maximum Range | 20 meters |
| Absolute Accuracy | Millimeter level (mm) |
| Relative Accuracy | Micrometer level (µm) |
| Communication | I²C / SPI (jumper configurable) |
| Power Supply | 3.3 V / 5 V |
| Required host | Compatible LILYGO mainboard |

## Pinout
<img src="/products/other/t-radar/index/image/t-radar-pin.jpg" alt="T-Radar pin diagram" width=100%>




### Interface Description

The official pinout image labels the board header and side connector signals from top to bottom:

#### Board Header

| Pin | Signal | Notes |
| :--: | :--: | :-- |
| 1 | 3V3 | 3.3 V power input |
| 2 | GND | Ground |
| 3 | CS | SPI chip select |
| 4 | CLK | SPI clock |
| 5 | MISO | SPI MISO |
| 6 | MOSI | SPI MOSI |
| 7 | INTERRUPT | Radar interrupt |
| 8 | ENABLE | Module enable |

#### Side Connector

| Pin | Signal | Notes |
| :--: | :--: | :-- |
| 1 | VIN | Power input |
| 2 | CS | SPI chip select |
| 3 | CLK | SPI clock |
| 4 | MISO | SPI MISO |
| 5 | MOSI | SPI MOSI |
| 6 | INT | Radar interrupt (labeled INTERRUPT on silkscreen) |
| 7 | EN | Module enable (labeled ENABLE on silkscreen) |
| 8 | GND | Ground |

> GPIO numbers are determined by the selected external host. Assign suitable GPIOs for SPI, interrupt, and enable in the host project, and verify power and logic-level compatibility.

## Dimensions

<!-- Pending verification. Add authoritative product information here. -->

## Package Contents


![Packaging contents image 1](/products/other/t-radar/index/image/package-contents-1.jpg)


## Schematic

<!-- Pending verification. Add authoritative product information here. -->

## Datasheets

* [A121 Datasheet](/datasheet/A121.pdf)
* [A121 Distance Detector User Guide](/datasheet/A121-distance.pdf)
* [A121 Presence Detector User Guide](/datasheet/A121-presence.pdf)

## Software Development

### Dependent Libraries

## FAQ

* **Q. Can T-Radar be used outdoors?**
  A. Yes. 60 GHz radar is less affected by weather, though heavy rain or snow may cause slight signal attenuation.

* **Q. Does it support multi-target detection?**
  A. The current version is designed for single-target high-precision ranging. Multi-target identification requires additional algorithm processing.

* **Q. What is the maximum refresh rate?**
  A. Depends on the host MCU and interface. Typically supports data updates above 100 Hz.

* **Q. Can it detect objects behind glass or walls?**
  A. Radar can penetrate thin non-metallic materials; metallic materials block the signal completely.

## Changelog

| Version | Release Date | Update Description |
| :-----: | :----------: | :----------------: |
| T-Radar V1.0 | — | Initial version |
