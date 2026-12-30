---
title: T-Beam
show_source: false
tags: ESP32, LoRa, SX1276, SX1278, GPS, OLED, AXP192, Meshtastic, IoT
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t-beam" />
<SkuBadge sku="Q395+L206" />
<SkuBadge sku="Q408" />
<SkuBadge sku="Q401+L206" />
<SkuBadge sku="Q410" />
<SkuBadge sku="Q398+L206" />
<SkuBadge sku="Q407" />
<SkuBadge sku="Q399+L206" />
<SkuBadge sku="Q409" />
<SkuBadge sku="Q435+L206" />
<SkuBadge sku="USQ407" />
<SkuBadge sku="DEQ410" />

<ImageGallery :columns="3" :images="[
  { src: '/products/t-beam-series/t-beam/index/image/t-beam-1.jpg', alt: 'T-Beam front view' },
  { src: '/products/t-beam-series/t-beam/index/image/t-beam-2.jpg', alt: 'T-Beam back view' },
  { src: '/products/t-beam-series/t-beam/index/image/t-beam-3.jpg', alt: 'T-Beam dimensions' },
]" />

## Overview

LILYGO T-Beam is a feature-rich ESP32-based development board combining LoRa long-range wireless communication, GPS positioning, and battery management in a single compact form factor. Based on the **ESP32** dual-core LX6 processor with Wi-Fi and Bluetooth 4.2, it integrates an **SX1276/SX1278 LoRa** module (433/868/915 MHz), a **GPS module** (NEO-6M or compatible), a **0.96-inch SSD1306 OLED** display (128×64), and an **AXP192 PMU** with 18650 battery holder. Widely used for Meshtastic mesh networking, APRS tracking, LoRaWAN nodes, and portable IoT applications.

## Quick Start

> See the same-directory [Quick Start Guide](quick-start.md) for detailed steps.

<ProductFirmwareFlasher product-id="t-beam" />

### Example Applications

| Example | PlatformIO/Arduino | ESP-IDF | Description |
| :-----: | :----------------: | :-----: | :---------: |
| [LilyGo-LoRa-Series](https://github.com/Xinyuan-LilyGO/LilyGo-LoRa-Series) | ✓ | | LoRa, GPS, OLED, PMU examples |

### PlatformIO

1. Install [Visual Studio Code](https://code.visualstudio.com/) and [Python](https://www.python.org/)
2. Search for and install the **PlatformIO IDE** extension in VS Code
3. Open the `LilyGo-LoRa-Series` project folder
4. Open `platformio.ini`, uncomment the T-Beam environment under `default_envs`
5. Click **✓** to compile, connect via USB, click **→** to upload

### Arduino

1. Install [Arduino IDE](https://www.arduino.cc/en/software)
2. Install [Arduino ESP32](https://docs.espressif.com/projects/arduino-esp32/en/latest/)
3. Copy all folders from the `lib` directory to your Arduino libraries folder
4. In **Tools** → **Board**, configure:

| Arduino IDE Setting | Value |
| :-----------------: | :---: |
| Board | **ESP32 Dev Module** |
| Port | Your port |
| CPU Frequency | 240 MHz (WiFi) |
| Flash Mode | **QIO** |
| Flash Size | **4MB (32Mb)** |
| Partition Scheme | **Default 4MB with spiffs** |
| Upload Speed | 921600 |

5. In `utilities.h`, uncomment your board model, then click **Upload**

### Development Platforms

1. [Arduino IDE](https://www.arduino.cc/en/software)
2. [PlatformIO](https://platformio.org/)
3. [ESP-IDF](https://www.espressif.com/en/products/sdks/esp-idf)
4. [MicroPython](https://micropython.org/)


## Related Videos

- [Connecting T-Beam to the Helium network](https://www.youtube.com/watch?v=3lfPhitbWgI)
- [Installing Meshtastic 2.0 on T-Beam](https://www.youtube.com/watch?v=8fH5VAM0KaI)
- [How to install Meshtastic on T-Beam](https://www.youtube.com/watch?v=uqYUobcShoE)
- [Troubleshooting common T-Beam issues](https://www.youtube.com/watch?v=Xf1Wf-aTSmc)
- [Connecting T-Beam to a Meshtastic network](https://www.youtube.com/watch?v=NvFH3ri3R5o)

## Key Features

- ESP32 dual-core LX6 @ 240 MHz, Wi-Fi 802.11 b/g/n + Bluetooth 4.2 BLE
- SX1276 / SX1278 LoRa (433/868/915 MHz), long-range low-power communication
- GPS module (NEO-6M or compatible) for location tracking
- 0.96-inch SSD1306 OLED display (128×64, I2C)
- AXP192 PMU — 18650 battery holder with charging
- Micro USB for programming and power
- Meshtastic compatible

## Specifications

| Parameter | Value |
| --- | --- |
| SOC | ESP32, Dual-core LX6 @ 240 MHz |
| Flash | 4 MB |
| Wireless | Wi-Fi 2.4 GHz 802.11 b/g/n, Bluetooth 4.2 + BLE |
| LoRa | SX1276 / SX1278, 433/868/915 MHz |
| GPS | NEO-6M or compatible |
| Display | 0.96-inch SSD1306 OLED, 128×64, I2C |
| PMU | AXP192 |
| Battery | 18650 Li-Ion holder |
| USB | 1 × Micro USB |

![T-Beam specifications](/products/t-beam-series/t-beam/index/image/t-beam-info.jpg)

## Pinout

<img src="/products/t-beam-series/t-beam/index/image/t-beam-pinout.jpg" alt="T-Beam pin diagram" width=100%>

### Pin Mapping

#### UART

| UART  | TXD   | RXD   |
| :---: | :---: | :---: |
| ESP32 | GPIO1 | GPIO3 |

#### VSPI

| VSPI  | MOSI   |
| :---: | :----: |
| ESP32 | GPIO23 |

#### LoRa

| SX1276 / SX1278 | SCK   | CS     | DIO0   | DIO1   | DIO2   | RST    | MOSI   | MISO   |
| :-------------: | :---: | :----: | :----: | :----: | :----: | :----: | :----: | :----: |
| ESP32           | GPIO5 | GPIO18 | GPIO26 | GPIO33 | GPIO32 | GPIO23 | GPIO27 | GPIO19 |

GPIO23 is labeled both VSPI_MOSI and LoRa RST. LoRa MOSI uses GPIO27. The diagram leaves the Lora_GPIO1 and Lora_GPIO2 header pins unassigned. Their connections remain pending verification.

#### Touch

| Touch | TOUCH0 | TOUCH1 |
| :---: | :----: | :----: |
| ESP32 | GPIO4  | GPIO0  |

#### I2C (QWIIC)

| I2C   | SDA    | SCL    |
| :---: | :----: | :----: |
| ESP32 | GPIO21 | GPIO22 |

#### Power Management (V1.1)

| AXP192 | SDA    | SCL    | IRQ    |
| :----: | :----: | :----: | :----: |
| ESP32  | GPIO21 | GPIO22 | GPIO35 |

DCDC1 is a power output on the AXP192.

#### GNSS

| NEO GPS | TX     | RX     |
| :-----: | :----: | :----: |
| ESP32   | GPIO34 | GPIO12 |

GNSS TX and RX refer to the module and connect to ESP32 RX and TX, respectively.

## Dimensions

![T-Beam pin diagram](/products/t-beam-series/t-beam/index/image/t-beam-3.jpg)
<!-- PCB and enclosure dimension diagrams. -->

## Package Contents


> **Pending verification:** No package list is recorded in this repository snapshot.

## Schematic

* [T-Beam V1.0 Schematic](/products/t-beam-series/t-beam/index/hardware/LilyGo_TBeam_V1.0.pdf)
* [T-Beam V1.1 Schematic](/products/t-beam-series/t-beam/index/hardware/LilyGo_TBeam_V1.1.pdf)

## Datasheets

* [ESP32 Datasheet](/datasheet/esp32_datasheet_en.pdf)
* [SX1276 Datasheet](/datasheet/SX1276-7-8-9_Datasheet.pdf)

## Software Development

* [LilyGo-LoRa-Series GitHub Repository](https://github.com/Xinyuan-LilyGO/LilyGo-LoRa-Series)

### Dependent Libraries

* [RadioLib](https://github.com/jgromes/RadioLib)
* [TinyGPSPlus](https://github.com/mikalhart/TinyGPSPlus)
* [U8g2](https://github.com/olikraus/u8g2)
* [XPowersLib](https://github.com/lewisxhe/XPowersLib)

## FAQ

* **Q. Which LoRa frequency should I use?**
  A. 433 MHz is common in Asia; 868 MHz in Europe; 915 MHz in North America. Match the frequency to your region's regulations.

* **Q. Cannot flash firmware?**
  A. Hold the **BOOT** button, press and release **RST**, then click Upload.

## Changelog

| Version | Date | Notes |
| --- | --- | --- |
| V1.0 | | Initial release |
| V1.1 | | Added AXP192 PMU |
