---
title: T5 V2.4
show_source: false
tags: ESP32, E-Paper, 2.13inch, T5 V2.4, DEPG0213BN, GDEM0213B74, CH9102, Wi-Fi, Bluetooth, Ultra-Low-Power, IoT
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t5-v2-4?variant=42366871666869" />
<SkuBadge sku="Q299-A" />

<ImageGallery :columns="3" :images="[
  { src: '/products/t5-series/t5-epaper-2.13inch/index/image/t5-epaper-2.13inch-1.jpg', alt: 'T5 V2.4 front and back views' },
  { src: '/products/t5-series/t5-epaper-2.13inch/index/image/t5-epaper-2.13inch-2.jpg', alt: 'T5 V2.4 angled view' },
]" />

## Overview

LILYGO T5 V2.4 is a compact ultra-low-power development board combining the **ESP32** dual-core processor with a **2.13-inch SPI e-paper display** (122 × 250 pixels). It supports DEPG0213BN (2 grayscale levels) and GDEM0213B74 (4 grayscale levels) display variants. The display requires power only for refreshing and retains its image when power is removed, making the board suitable for battery-powered name badges, price tags, IoT sensors, and home automation displays. The board features Wi-Fi, Bluetooth 4.2/BLE, a CH9102 USB-UART interface, and a TF card slot.

## Quick Start

> See the same-directory [Quick Start Guide](quick-start.md) for detailed steps.

<ProductFirmwareFlasher />

### Example Applications

| Example | PlatformIO/Arduino | ESP-IDF | Description |
| :-----: | :----------------: | :-----: | :---------: |
| [LilyGo-T5-Epaper-Series](https://github.com/Xinyuan-LilyGO/LilyGo-T5-Epaper-Series) | ✓ | | E-paper display demos, partial refresh, GxEPD2 examples |

### PlatformIO

1. Install [Visual Studio Code](https://code.visualstudio.com/) and [Python](https://www.python.org/)
2. Search for and install the **PlatformIO IDE** extension in VS Code
3. Open the `LilyGo-T5-Epaper-Series` project folder
4. Open `platformio.ini` and select your example
5. Click **✓** to compile, connect via USB, click **→** to upload

### Arduino

1. Install [Arduino IDE](https://www.arduino.cc/en/software)
2. Install [Arduino ESP32](https://docs.espressif.com/projects/arduino-esp32/en/latest/)
3. In **Tools** → **Board**, configure:

| Arduino IDE Setting | Value |
| :-----------------: | :---: |
| Board | **ESP32 Dev Module** |
| Port | Your port |
| Flash Size | **4MB (32Mb)** |
| Partition Scheme | **Default 4MB with spiffs** |
| PSRAM | **Disabled** |
| Upload Speed | 921600 |

4. Click **Upload**

### Development Platforms

1. [ESP-IDF](https://www.espressif.com/en/products/sdks/esp-idf)
2. [Arduino IDE](https://www.arduino.cc/en/software)


## Related Videos

<!-- Product promo videos and tutorial videos. -->

## Key Features

- ESP32 dual-core Xtensa LX6 @ 240 MHz, Wi-Fi + Bluetooth
- 2.13-inch e-paper display, 122 × 250 pixels
- Supports DEPG0213BN (2 grayscale levels) and GDEM0213B74 (4 grayscale levels)
- Display retains image without power (bistable / zero standby power)
- Partial refresh support; full refresh time: ~2 seconds
- Ultra-low power deep sleep mode
- CH9102 USB-UART interface for programming
- TF card slot for local storage
- GPIO12 display power control
- 3.3 V operating voltage
- Operating temperature: 0 °C to 50 °C

## Specifications

<img src="/products/t5-series/t5-epaper-2.13inch/index/image/t5-v2.4-specifications.jpg" alt="T5 V2.4 specifications" width=100%>

| Parameter | Value |
| --- | --- |
| SOC | ESP32 (Xtensa dual-core LX6, 240 MHz) |
| Flash | 4 MB |
| PSRAM | — |
| Wireless | Wi-Fi 802.11 b/g/n, Bluetooth 4.2 |
| Display | 2.13-inch e-paper, 122 × 250; DEPG0213BN (2 grayscale levels) or GDEM0213B74 (4 grayscale levels) |
| Display Interface | SPI |
| Storage | TF card slot |
| USB | CH9102 USB-UART |
| Refresh | Partial refresh supported; full refresh in approximately 2 seconds |
| Power Consumption | Approximately 300 µA |
| Display Power Control | GPIO12 |
| Operating Voltage | 3.3 V |
| Operating Temperature | 0 °C to 50 °C |

## Pinout

<img src="/products/t5-series/t5-epaper-2.13inch/index/image/t5-v2.4-pinmap.jpg" alt="T5 V2.4 pinout diagram" width=100%>

### Pin Mapping

#### E-Paper Display

| EPD   | MOSI   | DC     | CLK    | CS    | RST    | BUSY  | Power EN |
| :---: | :----: | :----: | :----: | :---: | :----: | :---: | :------: |
| ESP32 | GPIO23 | GPIO17 | GPIO18 | GPIO5 | GPIO16 | GPIO4 | GPIO12   |

The diagram labels GPIO17 as MISO. The official example uses GPIO17 for DC, and the display MISO is unconnected. Only V2.4 uses GPIO12 to control display power.

#### TF Card

| TF    | MOSI   | SCLK   | CS     | MISO  |
| :---: | :----: | :----: | :----: | :---: |
| ESP32 | GPIO15 | GPIO14 | GPIO13 | GPIO2 |

#### I2C

| I2C   | SDA    | SCL    |
| :---: | :----: | :----: |
| ESP32 | GPIO21 | GPIO22 |

#### UART

| UART  | TXD   | RXD   |
| :---: | :---: | :---: |
| ESP32 | GPIO1 | GPIO3 |

#### Header Functions

| Header | Available | TOUCH9 / ADC04 | TOUCH8 / ADC05 | DAC1   | DAC2   | TOUCH7 / ADC17 | TOUCH1 / ADC11 |
| :----: | :-------: | :------------: | :------------: | :----: | :----: | :------------: | :------------: |
| ESP32  | GPIO19    | GPIO32         | GPIO33         | GPIO25 | GPIO26 | GPIO27         | GPIO0          |

GPIO0 also serves as the BOOT button.

## Dimensions

<img src="/products/t5-series/t5-epaper-2.13inch/index/image/t5-epaper-2.13inch-3.jpg" alt="T5 V2.4 dimensions" width=100%>

## Package Contents


> **Pending verification:** No package list is recorded in this repository snapshot.

## Schematic

- [T5 V2.4 Schematic](/products/t5-series/t5-epaper-2.13inch/index/hardware/T5_V2.4.pdf)

## Datasheets

<!-- Links to SOC and peripheral datasheets. -->

## Software Development

- [LilyGo-T5-Epaper-Series GitHub Repository](https://github.com/Xinyuan-LilyGO/LilyGo-T5-Epaper-Series)

### Dependent Libraries

- [GxEPD2](https://github.com/ZinggJM/GxEPD2)

## FAQ

## Changelog

| Version | Release Date | Update Description |
| :-----: | :----------: | :----------------: |
| V2.4 | | Updated product images, display variants, and USB-UART chipset |
| V2.3.1 | | Updated board layout |
| V2.3 | | Initial release |
