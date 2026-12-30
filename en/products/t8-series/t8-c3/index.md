---
title: T8-C3
show_source: false
tags: ESP32-C3, RISC-V, Wi-Fi, Bluetooth, MicroPython, TF card
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t8-c3" />
<!-- SKU pending verification. -->

<ImageGallery :columns="3" :images="[
  { src: '/products/t8-series/t8-c3/index/image/t8-c3-1.jpg', alt: 'T8-C3 front view' },
  { src: '/products/t8-series/t8-c3/index/image/t8-c3-2.jpg', alt: 'T8-C3 back view' },
  { src: '/products/t8-series/t8-c3/index/image/t8-c3-dimensions.jpg', alt: 'T8-C3 dimensions' },
]" />

## Overview

LILYGO T8-C3 is a low-power development board based on ESP32-C3. It uses a single-core RISC-V MCU and provides 2.4 GHz Wi-Fi, Bluetooth 5 LE, a TF card slot, USB Type-C, a Li-Po battery connector, and a 3D antenna. It is suitable for low-power IoT, sensor nodes, and MicroPython applications. T8-C3 and T8-S3 are different hardware designs, so their pin and resource configurations must not be mixed.

The current LILYGO store page uses the T8 product page for related models. Use the [T8-C3 GitHub repository](https://github.com/Xinyuan-LilyGO/T8-C3) for C3-specific hardware and examples.

## Quick Start

- PlatformIO: clone the [T8-C3 GitHub repository](https://github.com/Xinyuan-LilyGO/T8-C3) and use the `esp32-c3-devkitm-1` environment.
- Arduino IDE: select **ESP32C3 Dev Module**.
- MicroPython: download [ESP32-C3 firmware](https://micropython.org/download/esp32c3/) and flash it at address `0x0`.
- Check the pin table below before using USB, the TF card, or the battery. T8-S3 settings do not apply to this board.

See the [Quick Start](./quick-start) page for detailed steps.

<ProductFirmwareFlasher product-id="t8-c3" />

### Example Applications

<!-- Pending verification: add authoritative examples or mark this platform not applicable. -->

### PlatformIO

<!-- Pending verification: add the PlatformIO configuration or mark this platform not applicable. -->

### Arduino

<!-- Pending verification: add the Arduino configuration or mark this platform not applicable. -->

### Development Platforms

<!-- Pending verification: list supported development platforms or mark them not applicable. -->


## Related Videos

<!-- Pending verification. Add an authoritative T8-C3 video link. -->

## Key Features

- ESP32-C3 single-core RISC-V processor up to 160 MHz
- 4 MB Flash with no PSRAM
- 2.4 GHz Wi-Fi 802.11 b/g/n
- Bluetooth 5 LE
- TF card slot with documented SPI pins
- USB Type-C, reset button, BOOT button, and battery switch
- JST-PH 1.25 mm 2-pin Li-Po battery connector
- 3D Wi-Fi antenna with an option for an IPEX external antenna

## Specifications

| Parameter | Value |
| --- | --- |
| SoC | ESP32-C3, single-core RISC-V, up to 160 MHz |
| Flash | 4 MB |
| PSRAM | None |
| Wireless | 2.4 GHz Wi-Fi 802.11 b/g/n, Bluetooth 5 LE |
| Storage | TF card slot in SPI mode |
| USB | 1 × USB Type-C with native ESP32-C3 USB |
| Battery connector | JST-PH 1.25 mm, 2-pin, with Li-Po charging management |
| Antenna | On-board 3D antenna, with IPEX option |
| Dimensions | Approximately 63 × 26 × 13 mm |

## Pinout

<img src="/products/t8-series/t8-c3/index/image/t8-c3-pinout.jpg" alt="T8-C3 pinout" width=100%>

### Pin Mapping

#### TF Card (V1.1)

| TF       | CS    | SCK   | MISO / DAT0 | MOSI  |
| :------: | :---: | :---: | :---------: | :---: |
| ESP32-C3 | GPIO6 | GPIO4 | **GPIO5**   | GPIO7 |

The diagram labels MISO as GPIO2. Both the V1.1 schematic and `example/test/test.ino` use **GPIO5**. Check the matching schematic for other revisions.

#### Button (V1.1)

| Button   | BOOT  |
| :------: | :---: |
| ESP32-C3 | GPIO9 |

The diagram labels BOOT as GPIO8. In the V1.1 schematic, BOOT button K4 connects to GPIO9.

#### Onboard LED

| LED      | LED_PIN |
| :------: | :-----: |
| ESP32-C3 | GPIO3   |

#### Battery Measurement

| Battery  | ADC   |
| :------: | :---: |
| ESP32-C3 | GPIO0 |

#### ADC

| ADC      | ADC1_CH0 | ADC1_CH1 | ADC1_CH2 | ADC1_CH3 | ADC1_CH4 | ADC2_CH0 |
| :------: | :------: | :------: | :------: | :------: | :------: | :------: |
| ESP32-C3 | GPIO0    | GPIO1    | GPIO2    | GPIO3    | GPIO4    | GPIO5    |

#### FSPI

| FSPI     | Q     | HD    | WP    | CLK   | D     | CS0    |
| :------: | :---: | :---: | :---: | :---: | :---: | :----: |
| ESP32-C3 | GPIO2 | GPIO4 | GPIO5 | GPIO6 | GPIO7 | GPIO10 |

#### UART0

| UART0    | RX     | TX     |
| :------: | :----: | :----: |
| ESP32-C3 | GPIO20 | GPIO21 |

#### USB

| USB      | D−     | D+     |
| :------: | :----: | :----: |
| ESP32-C3 | GPIO18 | GPIO19 |

The V1.1 headers expose GPIO0, GPIO1, GPIO2, GPIO3, GPIO9, GPIO10, GPIO20 and GPIO21, plus 3V3, 5V, GND and RST. Native USB pins GPIO18 and GPIO19 are not routed to the headers.

## Dimensions

![T8-C3 dimensions](/products/t8-series/t8-c3/index/image/t8-c3-dimensions.jpg)

Official DXF: [T8-C3_V1.1.dxf](/products/t8-series/t8-c3/index/hardware/T8-C3_V1.1.dxf)

## Package Contents
- 1 × T8-C3
- 2 × PH2.54 pin headers (1 × 15P)
- 1 × JST 1.25 mm 2P cable


![T8-C3 package contents](/products/t8-series/t8-c3/index/image/t8-c3-package.jpg)

## Schematic

- [T8-C3 V1.1 schematic](/products/t8-series/t8-c3/index/hardware/T8-C3_V1.1.pdf)

## Datasheets

- [ESP32-C3 datasheet](/datasheet/esp32-c3_datasheet_en.pdf)

## Software Development

- [T8-C3 examples](https://github.com/Xinyuan-LilyGO/T8-C3)
- [Arduino-ESP32 documentation](https://docs.espressif.com/projects/arduino-esp32/en/latest/)
- [ESP-IDF documentation](https://docs.espressif.com/projects/esp-idf/en/latest/esp32c3/)
- [MicroPython ESP32-C3 downloads](https://micropython.org/download/esp32c3/)

## FAQ

- **Q. Does T8-C3 have PSRAM?**<br>
  A. No. T8-C3 has 4 MB Flash and PSRAM APIs do not apply to this model.
- **Q. Which board should I select in Arduino IDE?**<br>
  A. Select **ESP32C3 Dev Module**. Do not use an ESP32-S3 or ESP32 Wrover configuration.
- **Q. Which pins does the TF card use?**<br>
  A. The V1.1 schematic and repository example use CS=GPIO6, SCK=GPIO4, MISO=GPIO5, and MOSI=GPIO7. The official pinout image labels MISO as GPIO2, so verify the hardware revision before wiring.

## Changelog

| Version | Date | Notes |
| --- | --- | --- |
| V1.1 | | Current publicly available schematic revision |
