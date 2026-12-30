---
title: LILYGO T-BHI260AP
show_source: false
tags: BHI260AP, IMU, AI, Motion, Sensor
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t-bhi260ap" />
<SkuBadge sku="H769" />

<ImageGallery :columns="3" :images="[
  { src: '/products/other/t-bhi260ap/index/image/t-bhi260ap-1.jpg', alt: 'T-BHI260AP front view' },
  { src: '/products/other/t-bhi260ap/index/image/t-bhi260ap-2.jpg', alt: 'T-BHI260AP physical image' },
  { src: '/products/other/t-bhi260ap/index/image/t-bhi260ap-3.jpg', alt: 'T-BHI260AP specifications image' }
]" />

## Overview

T-BHI260AP is a multifunctional motion-monitoring sensor module that integrates a self-learning AI algorithm with a 6-axis IMU consisting of an accelerometer and gyroscope. It supports real-time pedestrian positioning and tracking, personalized fitness data analysis such as movement accuracy and calorie consumption, and swimming metrics such as stroke efficiency and stroke frequency. The module exposes I2C and INT signals to an external host and does not include a host controller for running user applications independently. The external host processes the sensor data and provides any connection to a phone or other platform.

## Quick Start

> See the same-directory [Quick Start Guide](quick-start.md) for detailed steps.

<ProductFirmwareFlasher product-id="t-bhi260ap" />

### Example Applications

<!-- Pending verification. Add authoritative example links or mark this section as not applicable. -->

### PlatformIO

<!-- Pending verification. Add the PlatformIO configuration or mark it as not applicable. -->

### Arduino

<!-- Pending verification. Add the Arduino configuration or mark it as not applicable. -->

### Development Platforms

## Related Videos

<!-- Pending verification. Add authoritative product information here. -->

## Key Features

- BHI260AP with an AI algorithm and a 6-axis IMU consisting of an accelerometer and gyroscope
- Self-learning AI algorithm for motion recognition and personalized analysis
- Real-time pedestrian positioning and tracking, plus swimming metrics
- Waterproof design and low power consumption
- I2C (SDA/SCL) interface and INT interrupt for an external host

## Specifications

| Component | Description |
| :--: | :--: |
| Sensor | BHI260AP (6-axis IMU + AI) |
| Functions | Motion monitoring, pedestrian positioning, and fitness data analysis |
| Host interface | I2C (SDA/SCL) and INT, external host required |
| Dimensions | 11 × 6 × 2 mm |

## Pinout

<img src="/products/other/t-bhi260ap/index/image/t-bhi260ap-1.jpg" alt="T-BHI260AP module interface pins" width=100%>

### Interface Description

From top to bottom as shown in the image, the 5 edge pads on the module carry the following signals:

| Pin | Signal | Notes |
| :--: | :--: | :-- |
| 1 | SDA | I2C data |
| 2 | SCL | I2C clock |
| 3 | 3V3 | 3.3 V power input |
| 4 | GND | Ground |
| 5 | INT | Sensor interrupt |

> GPIO numbers are determined by the selected external host. Assign suitable GPIOs for I2C and interrupt in the host project, and verify 3.3 V logic-level compatibility.

## Dimensions

<img src="/products/other/t-bhi260ap/index/image/t-bhi260ap-dimensions.jpg" alt="T-BHI260AP dimensions" width=100%>

## Package Contents

![Packaging contents image 1](/products/other/t-bhi260ap/index/image/package-contents-1.jpg)

## Schematic

<!-- Pending verification. Add authoritative product information here. -->

## Datasheets

<!-- Pending verification. Add authoritative product information here. -->

## Software Development

<!-- Pending verification. Add authoritative product information here. -->

## FAQ

## Changelog

| Version | Update date | Update description |
| :-----: | :---------: | :----------------: |
| T-BHI260AP_V1.0 | — | Initial version |

## Application References

| Product | Link |
| :--: | :--: |
| T-Deck | [T-Deck](https://lilygo.cc/products/t-deck) |
| T-Display-S3 | [T-Display-S3](https://lilygo.cc/products/t-display-s3) |
| T-Display-S3-Pro | [T-Display-S3-Pro](https://lilygo.cc/products/t-display-s3-pro) |
| T-Echo | [T-Echo](https://lilygo.cc/products/t-echo-lilygo) |
