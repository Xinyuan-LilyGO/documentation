---
title: T-CAN485-C5
show_source: false
tags: ESP32-C5, CAN, RS485, Ethernet, Industrial
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t-can485-c5" />

<ImageGallery :columns="3" :images="[
  { src: '/products/industrial-series/t-can485-c5/index/image/t-can485-c5-1.jpg', alt: 'T-CAN485-C5 front and back' },
  { src: '/products/industrial-series/t-can485-c5/index/image/t-can485-c5-2.jpg', alt: 'T-CAN485-C5 dimensions' },
  { src: '/products/industrial-series/t-can485-c5/index/image/t-can485-c5-3.jpg', alt: 'T-CAN485-C5 side views' }
]" />

## Overview

T-CAN485-C5 is an ESP32-C5 development board for industrial and embedded communication. It integrates CAN and RS485 interfaces, W5500-based Ethernet, a microSD card slot, USB-C, an ADC input, an optocoupler-isolated digital input, and an addressable RGB LED.

## Quick Start

### ESP-IDF

Install [ESP-IDF 5.x](https://docs.espressif.com/projects/esp-idf/en/latest/esp32c5/get-started/index.html), then clone the repository with its driver submodule:

```bash
git clone --recursive https://github.com/Xinyuan-LilyGO/T-CAN485-C5.git
cd T-CAN485-C5
idf.py set-target esp32c5
idf.py menuconfig
idf.py build
idf.py flash monitor
```

In `menuconfig`, choose the desired project under **Example Configuration > Select the example to build**.

### Examples

- [General board test](https://github.com/Xinyuan-LilyGO/T-CAN485-C5/tree/main/main/examples/general_test)
- [CAN and RS485](https://github.com/Xinyuan-LilyGO/T-CAN485-C5/tree/main/main/examples/rs485_can)
- [Ethernet throughput](https://github.com/Xinyuan-LilyGO/T-CAN485-C5/tree/main/main/examples/ethernet_iperf)
- [microSD card](https://github.com/Xinyuan-LilyGO/T-CAN485-C5/tree/main/main/examples/sd)
- [ADC and digital input](https://github.com/Xinyuan-LilyGO/T-CAN485-C5/tree/main/main/examples/adc_digital_input)
- [RGB LED](https://github.com/Xinyuan-LilyGO/T-CAN485-C5/tree/main/main/examples/ws2812)

## Key Features

- ESP32-C5 with dual-band Wi-Fi 6, Bluetooth 5 LE, and IEEE 802.15.4
- CAN interface with SN65HVD251DR transceiver and RS485 interface with MAX13487E transceiver
- W5500 SPI Ethernet, microSD storage, ADC input, and optocoupler-isolated digital input
- WS2812B RGB LED and USB-C programming interface

## Specifications

| Parameter | Value |
| :---: | :---: |
| MCU | ESP32-C5-WROOM-1U-N16R8 |
| Flash / PSRAM | 16 MB / 8 MB |
| Wireless | 2.4/5 GHz Wi-Fi 6, Bluetooth 5 LE, IEEE 802.15.4 |
| CAN transceiver | SN65HVD251DR (TWAI, up to 1 Mb/s) |
| RS485 transceiver | MAX13487E (UART) |
| Ethernet | W5500 (SPI, no PoE) |
| Storage | microSD card slot (SPI) |
| Inputs | ADC and optocoupler-isolated digital input |
| Power | USB 5 V or DC 7-24 V (per product pin map) |
| Dimensions | 128 x 62 x 17 mm |

## Pin Diagram

<img src="/products/industrial-series/t-can485-c5/index/image/t-can485-c5-pin.jpg" alt="T-CAN485-C5 pin diagram" width="100%" />

Mappings follow the board's [config.h](https://github.com/Xinyuan-LilyGO/lilygo_device_driver/blob/main/src/device/t_can485_c5/config.h).

### CAN

| SN65HVD251DR | TX | RX |
| :---: | :---: | :---: |
| ESP32-C5 | GPIO8 | GPIO9 |

### RS485

| MAX13487E | TX | RX |
| :---: | :---: | :---: |
| ESP32-C5 | GPIO0 | GPIO1 |

### Ethernet and microSD

| Device | MISO | MOSI | SCK | CS | INT | RESET |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| W5500 | GPIO2 | GPIO7 | GPIO6 | GPIO23 | GPIO27 | GPIO5 |
| microSD | GPIO2 | GPIO7 | GPIO6 | GPIO10 | | |

### Inputs and RGB LED

| Device | Signal |
| :---: | :---: |
| ADC input | GPIO4 |
| Optocoupler input | GPIO24 |
| WS2812B | GPIO3 |

## Dimensions

<img src="/products/industrial-series/t-can485-c5/index/image/t-can485-c5-2.jpg" alt="T-CAN485-C5 dimensions" width="100%" />

## Schematic

- [T-CAN485-C5 V1.0 schematic (PDF)](https://github.com/Xinyuan-LilyGO/T-CAN485-C5/blob/main/project/T-CAN485-C5-V1.0.pdf)

## Datasheets

- [ESP32-C5-WROOM-1/1U](https://www.espressif.com/en/products/modules/esp32-c5-wroom-1)
- [SN65HVD251](https://www.ti.com/lit/ds/symlink/sn65hvd251.pdf)
- [MAX13487E](https://github.com/Xinyuan-LilyGO/T-CAN485-C5/blob/main/docs/MAX13487E_Datasheet.pdf)
- [W5500](https://github.com/Xinyuan-LilyGO/T-CAN485-C5/blob/main/docs/W5500_Datasheet.pdf)

## Software Development

- [T-CAN485-C5 repository](https://github.com/Xinyuan-LilyGO/T-CAN485-C5)
- [LILYGO device driver](https://github.com/Xinyuan-LilyGO/lilygo_device_driver)
- [Prebuilt general-test firmware](https://github.com/Xinyuan-LilyGO/T-CAN485-C5/tree/main/firmware)

## FAQ

**Flashing fails?** Select the ESP32-C5 target and hold **BOOT** while starting the upload.

**Missing driver components?** Run `git submodule update --init --recursive` in the repository.

> The W5500 Ethernet port does not support Power over Ethernet. Do not supply power through the network cable.

## Changelog

| Version | Date | Notes |
| :---: | :---: | :--- |
| V1.0 | 2026-06-12 | Initial hardware version |
