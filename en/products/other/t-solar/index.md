---
title: T-Solar
show_source: false
tags: Solar, Low Power, Charging, Outdoor, IoT
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t-solar-kit" />
<SkuBadge sku="K267" />
<ImageGallery :columns="3" :images="[
  { src: '/products/other/t-solar/index/image/t-solar-1.jpg', alt: 'T-Solar Kit front view' },
  { src: '/products/other/t-solar/index/image/t-solar-board-info.jpg', alt: 'T-Solar panel specifications' },
  { src: '/products/other/t-solar/index/image/t-solar-set.jpg', alt: 'T-Solar installation diagram' }
]" />

## Overview

The **T-Solar Kit** is a solar charging expansion solution designed for outdoor IoT devices. Provides stable off-grid power for low-power devices (environmental sensors, agricultural monitoring stations, field positioning terminals, etc.) via a **5.4 W peak solar panel** with a wide input range of 4.4–6 V. Uses a standard JST2.0 interface for quick installation. Includes all mounting screws and hardware (SUS304 stainless steel). Compatible with T3, T-Beam, T-Echo Lite, and other mainstream LILYGO mainboards. It is a power expansion kit without a host controller and requires a compatible mainboard to operate.

## Quick Start

> See the same-directory [Quick Start Guide](quick-start.md) for detailed steps.

<ProductFirmwareFlasher />

### Example Applications

| Example | PlatformIO/Arduino | ESP-IDF | Description |
| :-----: | :----------------: | :-----: | :---------: |

### PlatformIO

<!-- Pending verification: add the PlatformIO configuration or mark this platform not applicable. -->

### Arduino

<!-- Pending verification: add the Arduino configuration or mark this platform not applicable. -->

### Development Platforms

### Installation

<img src="/products/other/t-solar/index/image/t-solar-all.jpg" alt="T-Solar installation steps" width=100%>

1. Connect the solar panel's JST2.0 interface to the expansion board
2. Secure the expansion board using the provided M4/M5 screws
3. Connect the expansion board's output to a compatible mainboard
4. Position the solar panel facing sunlight and verify charging status


### Antenna Installation Options

**M12 Interface:**

<img src="/products/other/t-solar/index/image/t-solar-m12.jpg" alt="M12 adapter" width=100%>

**M16 Interface:**

<img src="/products/other/t-solar/index/image/t-solar-m16.jpg" alt="M16 adapter" width=100%>


## Related Videos

- [How to set up T-Solar with T3, T-Beam, T-Echo Lite or T-SIM](https://www.youtube.com/watch?v=XsTiWup02gw)

## Key Features

- 5.4 W peak solar panel (Vmp = 5.7 V, Imp = 947 mA)
- Wide input voltage: 4.4–6 V
- Standard JST2.0 interface for quick connection
- SUS304 stainless steel accessories for outdoor environments
- M12/M16 IPEX antenna adapter options
- Compatible with T3, T-Beam, T-Echo Lite, and more
- Power expansion kit that requires a compatible mainboard and does not run applications independently

## Specifications

| Parameter | Value |
| :-------: | :---: |
| Peak Power (Pmax) | 5.4 W |
| Peak Voltage (Vmp) | 5.7 V |
| Peak Current (Imp) | 947 mA |
| Open Circuit Voltage (Voc) | 6.9 V |
| Short Circuit Current (Isc) | 994 mA |
| Input Voltage Range | 4.4–6 V |
| Output Interface | JST2.0 |
| Battery Type | 3.7 V Li-ion / LiPo |

### Kit Contents

- T-Solar Charging Expansion Board × 1
- Solar Panel Connection Cable (JST2.0) × 1
- M4×8×7 Machine Screws × 2
- M5×10 Flat Head Self-Tapping Screws × 2
- SUS304 Stainless Steel Washers × 2
- IPEX Adapter (M12/M16 optional) × 1

## Pinout

### Interface Description

> **Pending verification:** The current information image shows solar-panel specifications and compatible mainboards, but no JST2.0 pin definition or host GPIO mapping. Connector polarity and GPIO assignments are therefore not inferred.

## Dimensions

<!-- Pending verification. Add authoritative product information here. -->

## Package Contents

- 2 × brackets (200 mm)
- 2 × holding rings (0–300 mm)
- 4 × screws


![Packaging contents image 1](/products/other/t-solar/index/image/package-contents-1.jpg)

![Packaging contents image 2](/products/other/t-solar/index/image/package-contents-2.png)

## Schematic

<!-- Pending verification. Add authoritative product information here. -->

## Datasheets

<!-- Pending verification. Add authoritative product information here. -->

## Software Development

<!-- Pending verification. Add authoritative product information here. -->

## FAQ

* **Q. Can I connect a higher-power solar panel?**
  A. This product is designed for 5.4 W peak input. Solar panels exceeding 6 W are not recommended.

* **Q. Can it charge on cloudy or rainy days?**
  A. Supports 4.4 V low-voltage input, allowing charging in low-light environments at reduced efficiency.

* **Q. What battery types are supported?**
  A. Supports 3.7 V Lithium-ion / Lithium-polymer batteries with built-in intelligent charging protection.

* **Q. Are special tools required for installation?**
  A. Only a Phillips screwdriver is needed — all hardware is included in the kit.

## Changelog

| Version | Release Date | Update Description |
| :-----: | :----------: | :----------------: |
| T-Solar Kit V1.0 | — | Initial version |
