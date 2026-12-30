---
title: LILYGO T-Knob
show_source: false
tags: ESP32-C6, BLDC, Knob, MT6701, TMC6300, HMI
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t-knob" />
<SkuBadge sku="H718" />
<SkuBadge sku="H718-01" />

<ImageGallery :columns="3" :images="[
  { src: '/products/other/t-knob/index/image/t-knob-1.jpg', alt: 'T-Knob with and without the expansion board' },
  { src: '/products/other/t-knob/index/image/t-knob-2.jpg', alt: 'Angled view of both T-Knob configurations and their USB Type-C ports' },
  { src: '/products/other/t-knob/index/image/t-knob-pin-en.jpg', alt: 'T-Knob pin diagram' }
]" />

## Overview

LILYGO T-Knob is a rotary controller built around the ESP32-C6-MINI-1U wireless module. An MT6701 Hall sensor measures the knob’s angle, while a TMC6300 driver controls the torque of a brushless DC (BLDC) motor to provide haptic feedback. The USB Type-C port supplies power and carries data. You can use T-Knob to build responsive, low-power interfaces for adjusting volume and lighting in smart homes or operating industrial equipment.

## Quick Start

> See the [Quick Start Guide](quick-start.md) for step-by-step instructions.

<ProductFirmwareFlasher product-id="t-knob" />

### Example Applications

For more examples, see the [T-Knob GitHub repository](https://github.com/Xinyuan-LilyGO/T-Knob).

### PlatformIO

<!-- Pending verification. Add the PlatformIO configuration or mark it as not applicable. -->

### Arduino

1. Install [Arduino IDE](https://www.arduino.cc/en/software) for your operating system.
2. Open **Tools** → **Board** → **Boards Manager**, search for `esp32`, and install the package by Espressif Systems.
3. In the **Tools** menu, select the settings shown below.

| Arduino IDE Setting | Value |
| :-----: | :---: |
| Board | ESP32C6 Dev Module |
| Upload Speed | 921600 |
| CPU Frequency | 160 MHz |
| Flash Mode | QIO |
| Flash Size | 4MB (32Mb) |
| Partition Scheme | Huge APP (3MB No OTA/1MB SPIFFS) |
| Core Debug Level | None |
| USB DFU On Boot | Disabled |

4. Select the correct port and click **Upload** (<kbd>→</kbd>) to flash the board.

### Development Platforms

1. [VS Code](https://code.visualstudio.com/)
2. [Arduino IDE](https://www.arduino.cc/en/software)
3. [ESP-IDF](https://www.espressif.com/en/products/sdks/esp-idf)

## Related Videos

<!-- Pending verification. Add authoritative product information here. -->

## Key Features

- ESP32-C6-MINI-1U with 4 MB flash, Wi-Fi 6, Bluetooth 5 LE, and IEEE 802.15.4
- BLDC motor and MT6701 Hall sensor for precise rotary input
- TMC6300 motor driver for torque control and haptic feedback
- 4 programmable LEDs, 1 buzzer, and a QWIIC expansion port
- USB Type-C port for power and data

## Specifications

<img src="/products/other/t-knob/index/image/t-knob-info-en.jpg" alt="T-Knob specifications for the controller, motor driver, and Hall sensor" width=100%>

| Component | Description |
| :--: | :--: |
| MCU | ESP32-C6-MINI-1U |
| Flash | 4 MB |
| Wireless | Wi-Fi 6, Bluetooth 5 (LE), IEEE 802.15.4 |
| Motor | BLDC motor driven by the TMC6300 |
| Hall sensor | MT6701 |
| LEDs | 4 × programmable LEDs |
| Buzzer | 1 × |
| USB | USB Type-C |
| Expansion port | 1 × QWIIC |
| Buttons | RST + BOOT |
| Power | 5 V / 500 mA |
| Locating hole | 1 × 2 mm |
| Dimensions | 32 × 32 × 34 mm |

## Pinout

<img src="/products/other/t-knob/index/image/t-knob-pin-en.jpg" alt="T-Knob pin diagram" width=100%>

### Pin Mapping

#### Buzzer

| Buzzer | OUT |
| :------: | :----: |
| ESP32-C6 | GPIO18 |

#### Hall Sensor

| MT6701 | MAG_CS | MAG_CLK | MAG_DIO |
| :------: | :----: | :----: | :----: |
| ESP32-C6 | GPIO7 | GPIO14 | GPIO15 |

#### Brushless DC Motor

| TMC6300 | UH_PIN | UL_PIN | VH_PIN | VL_PIN | WH_PIN | WL_PIN |
| :------: | :----: | :----: | :----: | :----: | :----: | :----: |
| ESP32-C6 | GPIO6 | GPIO5 | GPIO1 | GPIO3 | GPIO0 | GPIO4 |

## Dimensions

<img src="/products/other/t-knob/index/image/t-knob-dimensions.jpg" alt="T-Knob dimensions, 34 mm wide and 32 mm high" width=100%>

## Package Contents

- **H718** includes an expansion board.
- **H718-01** comes without an expansion board.

## Schematic

* [T-Knob V1.0 Schematic](/products/other/t-knob/index/hardware/T-MotorDriver-C6-V1.0.pdf)

## Datasheets

* [TMC6300 Datasheet](/datasheet/TMC6300_datasheet_rev1.08.pdf)
* [MT6701 Datasheet](/datasheet/MT6701_Rev.1.0.pdf)

## Software Development

* [T-Knob GitHub Repository](https://github.com/Xinyuan-LilyGO/T-Knob)

## FAQ

* **Q. Which operating modes does T-Knob support?**<br>
  A. T-Knob supports continuous rotation, position control, and torque feedback. See the examples in the GitHub repository for implementation details.

* **Q. Why do uploads keep failing?**<br>
  A. Hold down the **BOOT** button and try uploading again.

## Changelog

| Version | Release Date | Update Description |
| :-----: | :----------: | :----------------: |
| T-Knob V1.0 | — | Initial version |
