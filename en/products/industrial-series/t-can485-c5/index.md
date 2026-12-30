---
title: T-CAN485-C5
show_source: false
tags: ESP32-C5, CAN, RS485, Ethernet, Industrial
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t-can485-c5" />
<SkuBadge sku="Q331-A" />

<ImageGallery :columns="3" :images="[
  { src: '/products/industrial-series/t-can485-c5/index/image/t-can485-c5-1.jpg', alt: 'T-CAN485-C5 front and back' },
  { src: '/products/industrial-series/t-can485-c5/index/image/t-can485-c5-2.jpg', alt: 'T-CAN485-C5 dimensions' },
  { src: '/products/industrial-series/t-can485-c5/index/image/t-can485-c5-3.jpg', alt: 'T-CAN485-C5 side views' }
]" />

## Overview

T-CAN485-C5 is an ESP32-C5 development board for industrial and embedded communication. It integrates CAN and RS485 interfaces, W5500-based Ethernet, a microSD card slot, USB-C, an ADC input, an optocoupler-isolated digital input, and an addressable RGB LED.

## Quick Start

<ProductFirmwareFlasher />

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

### Example Applications

- [General board test](https://github.com/Xinyuan-LilyGO/T-CAN485-C5/tree/main/main/examples/general_test)
- [CAN and RS485](https://github.com/Xinyuan-LilyGO/T-CAN485-C5/tree/main/main/examples/rs485_can)
- [Ethernet throughput](https://github.com/Xinyuan-LilyGO/T-CAN485-C5/tree/main/main/examples/ethernet_iperf)
- [microSD card](https://github.com/Xinyuan-LilyGO/T-CAN485-C5/tree/main/main/examples/sd)
- [ADC and digital input](https://github.com/Xinyuan-LilyGO/T-CAN485-C5/tree/main/main/examples/adc_digital_input)
- [RGB LED](https://github.com/Xinyuan-LilyGO/T-CAN485-C5/tree/main/main/examples/ws2812)

### PlatformIO

<!-- Pending verification: add the PlatformIO configuration or mark this platform not applicable. -->

### Arduino

<!-- Pending verification: add the Arduino configuration or mark this platform not applicable. -->

### Development Platforms

<!-- Pending verification: list supported development platforms or mark them not applicable. -->


## Related Videos

<!-- Pending verification. Add authoritative product information here. -->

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

## Pinout

<img src="/products/industrial-series/t-can485-c5/index/image/t-can485-c5-pin.jpg" alt="T-CAN485-C5 pin diagram" width=100% />

### Pin Mapping

#### CAN

| SN65HVD251DR | TX    | RX    |
| :----------: | :---: | :---: |
| ESP32-C5     | GPIO8 | GPIO9 |

#### RS485

| MAX13487E | TX    | RX    |
| :-------: | :---: | :---: |
| ESP32-C5  | GPIO0 | GPIO1 |

#### Ethernet

| W5500    | MISO  | MOSI  | SCK   | CS     | INT    | RESET |
| :------: | :---: | :---: | :---: | :----: | :----: | :---: |
| ESP32-C5 | GPIO2 | GPIO7 | GPIO6 | GPIO23 | GPIO27 | GPIO5 |

#### microSD

| microSD  | MISO  | MOSI  | SCK   | CS     |
| :------: | :---: | :---: | :---: | :----: |
| ESP32-C5 | GPIO2 | GPIO7 | GPIO6 | GPIO10 |

The W5500 and microSD share the SPI bus. The V1.0 schematic connects W5500 CS to GPIO23 and microSD CS to **GPIO10**. The diagram above labels both as GPIO23.

#### Analog Input

| ADC      | IN    |
| :------: | :---: |
| ESP32-C5 | GPIO4 |

#### Optocoupler Input

| Optocoupler | IN     |
| :---------: | :----: |
| ESP32-C5    | GPIO24 |

#### RGB LED

| WS2812B  | DATA  |
| :------: | :---: |
| ESP32-C5 | GPIO3 |

#### QWIIC (UART)

| QWIIC    | TX     | RX     |
| :------: | :----: | :----: |
| ESP32-C5 | GPIO11 | GPIO12 |

#### Buttons

| Button   | BOOT   |
| :------: | :----: |
| ESP32-C5 | GPIO28 |

## Dimensions

<img src="/products/industrial-series/t-can485-c5/index/image/t-can485-c5-2.jpg" alt="T-CAN485-C5 dimensions" width=100% />

## Package Contents

- 1 × T-CAN485-C5
- 1 × antenna


![Packaging contents image 1](/products/industrial-series/t-can485-c5/index/image/package-contents-1.jpg)

## Schematic

- [T-CAN485-C5 V1.0 schematic (PDF)](/products/industrial-series/t-can485-c5/index/hardware/T-CAN485-C5-V1.0.pdf)

## Datasheets

- [ESP32-C5-WROOM-1/1U](/datasheet/esp32-c5-wroom-1_wroom-1u_datasheet_en.pdf)
- [SN65HVD251](/datasheet/sn65hvd251.pdf)
- [MAX13487E](/datasheet/MAX13487E_Datasheet.pdf)
- [W5500](/datasheet/W5500_Datasheet.pdf)

## Software Development

- [T-CAN485-C5 repository](https://github.com/Xinyuan-LilyGO/T-CAN485-C5)
- [LILYGO device driver](https://github.com/Xinyuan-LilyGO/lilygo_device_driver)
- [Prebuilt general-test firmware](https://github.com/Xinyuan-LilyGO/T-CAN485-C5/tree/main/firmware)

## FAQ

* **Q. What should I do if flashing fails?**<br>
  A. Select the ESP32-C5 target and hold **BOOT** while starting the upload.

* **Q. What should I do if driver components are missing?**<br>
  A. Run `git submodule update --init --recursive` in the repository.

* **Q. Does the W5500 Ethernet interface support PoE?**<br>
  A. No. Do not supply power through the network cable.

## Changelog

| Version | Date | Notes |
| :---: | :---: | :--- |
| V1.0 | 2026-06-12 | Initial hardware version |
