---
title: T-Watch 2021
show_source: false
tags: ESP32, Smartwatch, AXP202, BMA423, TFT, Wi-Fi, Bluetooth, IoT
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t-watch-2021" />
<SkuBadge sku="N/A" />

<ImageGallery :columns="3" :images="[
  { src: '/products/t-watch-series/t-watch-2021/index/image/t-watch-2021-1.jpg', alt: 'T-Watch 2021 front view' },
  { src: '/products/t-watch-series/t-watch-2021/index/image/t-watch-2021-2.jpg', alt: 'T-Watch 2021 back view' },
  { src: '/products/t-watch-series/t-watch-2021/index/image/t-watch-2021-info.jpg', alt: 'T-Watch 2021 specifications' },
]" />

## Overview

LILYGO T-Watch 2021 is an open-source ESP32-based smart watch development platform. Powered by the **ESP32** dual-core Xtensa LX6 @ 240 MHz with Wi-Fi and Bluetooth 4.2, it features a **1.54-inch ST7789V TFT touchscreen** (240 × 240) with capacitive touch, an **AXP202 PMU** for battery management, a **BMA423 accelerometer** for step counting and gesture detection, an **S76G GNSS module** for GPS positioning, and a built-in microphone. The 380 mAh LiPo battery and USB-C charging make it a complete wearable development solution. Compatible with PlatformIO, Arduino, and the open-source TTGO_TWatch_Library.

## Quick Start

> See the same-directory [Quick Start Guide](quick-start.md) for detailed steps.

<ProductFirmwareFlasher product-id="t-watch-2021" />

### Example Applications

| Example | PlatformIO/Arduino | ESP-IDF | Description |
| :-----: | :----------------: | :-----: | :---------: |
| [TTGO_TWatch_Library](https://github.com/Xinyuan-LilyGO/TTGO_TWatch_Library) | ✓ | | Watch UI, GPS, BLE, accelerometer examples |

### PlatformIO

1. Install [Visual Studio Code](https://code.visualstudio.com/) and [Python](https://www.python.org/)
2. Search for and install the **PlatformIO IDE** extension in VS Code
3. Open the `TTGO_TWatch_Library` project folder
4. Open `platformio.ini`, select the `LILYGO_WATCH_2021` environment
5. Click **✓** to compile, connect via USB-C, click **→** to upload

### Arduino

1. Install [Arduino IDE](https://www.arduino.cc/en/software)
2. Install [Arduino ESP32](https://docs.espressif.com/projects/arduino-esp32/en/latest/)
3. Copy the `TTGO_TWatch_Library` folder to your Arduino libraries folder
4. In **Tools** → **Board**, configure:

| Arduino IDE Setting | Value |
| :-----------------: | :---: |
| Board | **ESP32 Dev Module** |
| CPU Frequency | 240 MHz (WiFi) |
| Flash Size | **4MB (32Mb)** |
| Partition Scheme | **Default 4MB with spiffs (1.2MB APP/1.5MB SPIFFS)** |
| PSRAM | **Enabled** |
| Upload Speed | 921600 |

5. Click **Upload**

### Development Platforms

1. [Arduino IDE](https://www.arduino.cc/en/software)
2. [PlatformIO](https://platformio.org/)


## Related Videos

- [T-Watch 2021 smartwatch overview](https://www.youtube.com/watch?v=qosHKgTNLYc)

## Key Features

- ESP32 dual-core Xtensa LX6 @ 240 MHz, Wi-Fi + Bluetooth 4.2
- 1.54-inch ST7789V TFT touchscreen (240 × 240) with FT6236 capacitive touch
- AXP202 PMU for power management and battery monitoring
- BMA423 3-axis accelerometer with step counter and gesture detection
- S76G GNSS module (GPS/GLONASS/BeiDou)
- Built-in PDM microphone
- 380 mAh LiPo battery with USB-C charging
- Vibration motor for haptic feedback
- 4 MB Flash, 8 MB PSRAM

## Specifications

| Parameter | Value |
| --- | --- |
| SOC | ESP32, Dual-core Xtensa LX6 @ 240 MHz |
| Flash | 4 MB |
| PSRAM | 8 MB |
| Wireless | Wi-Fi 802.11 b/g/n, Bluetooth 4.2 |
| Display | 1.54-inch ST7789V TFT, 240 × 240 |
| Touch | FT6236 capacitive touch |
| PMU | AXP202 |
| IMU | BMA423 (accelerometer + step counter) |
| GNSS | S76G (GPS/GLONASS/BeiDou) |
| Microphone | PDM MEMS microphone |
| Vibration | Vibration motor |
| Battery | 380 mAh LiPo |
| USB | USB-C |

![T-Watch 2021 Specifications](/products/t-watch-series/t-watch-2021/index/image/t-watch-2021-info.jpg)

## Pinout

<img src="/products/t-watch-series/t-watch-2021/index/image/t-watch-2021-pinout.jpg" alt="T-Watch 2021 pinout diagram" width=100%>

### Pin Mapping

#### Display

| GC9A01 | MOSI   | DC     | CLK    | CS     | RST    | BL     |
| :----: | :----: | :----: | :----: | :----: | :----: | :----: |
| ESP32  | GPIO13 | GPIO19 | GPIO14 | GPIO15 | GPIO27 | GPIO21 |

The diagram shows the round GC9A01. It does not provide a pin mapping for the ST7789V listed in the specifications. Check the display model before use.

#### Touch Panel

| Touch | SDA    | SCL    | RST    | INT    |
| :---: | :----: | :----: | :----: | :----: |
| ESP32 | GPIO26 | GPIO25 | GPIO33 | GPIO32 |

#### Magnetometer

| QMC5883L | SDA    | SCL    | DRDY       |
| :------: | :----: | :----: | :--------: |
| ESP32    | GPIO26 | GPIO25 | **GPIO12** |

Keep the DRDY output disabled as indicated in the diagram.

#### Real-Time Clock

| RTC   | SDA    | SCL    |
| :---: | :----: | :----: |
| ESP32 | GPIO26 | GPIO25 |

#### Accelerometer

| BMA423 | SDA    | SCL    | INT1   | INT2   |
| :----: | :----: | :----: | :----: | :----: |
| ESP32  | GPIO26 | GPIO25 | GPIO22 | GPIO39 |

The touch panel, QMC5883L, RTC and BMA423 share the I2C bus.

#### Vibration Motor

| Motor | Motor |
| :---: | :---: |
| ESP32 | GPIO4 |

#### Power and Monitoring

| Power | Power | Charge Status | Battery Voltage |
| :---: | :---: | :-----------: | :-------------: |
| ESP32 | GPIO5 | GPIO2         | GPIO36          |

## Dimensions

<!-- PCB and enclosure dimension diagrams. -->

## Package Contents


> **Pending verification:** No package list is recorded in this repository snapshot.

## Schematic

- [T-Watch 2021 Schematic](/products/t-watch-series/t-watch-2021/index/hardware/T-Watch-2021.pdf)

## Datasheets

- [ESP32 Datasheet](/datasheet/esp32_datasheet_en.pdf)
- [AXP202 Datasheet](/datasheet/AXP202_Datasheet_v1.0_en.pdf)
- [BMA423 Datasheet](/datasheet/BMA423.PDF)

## Software Development

- [TTGO_TWatch_Library GitHub Repository](https://github.com/Xinyuan-LilyGO/TTGO_TWatch_Library)

### Dependent Libraries

- [TFT_eSPI](https://github.com/Bodmer/TFT_eSPI)
- [XPowersLib](https://github.com/lewisxhe/XPowersLib)
- [LVGL](https://github.com/lvgl/lvgl)

## FAQ

* **Q. How do I configure the watch in Arduino?**
  A. In your sketch, include `LilyGoWatch.h` and define `LILYGO_WATCH_2021` before the include. This configures pin assignments for the 2021 model automatically.

* **Q. The touchscreen is not responding. What should I check?**
  A. Confirm I2C address for FT6236 is 0x38. Check that SDA = GPIO26 and SCL = GPIO25. Ensure AXP202 powers the display backlight before touch initialization.

* **Q. Can I replace the watch strap?**
  A. Yes. The T-Watch uses a standard 20 mm watch strap. Any 20 mm quick-release strap is compatible.

## Changelog

| Version | Date | Notes |
| --- | --- | --- |
| T-Watch 2020 | — | Original design |
| T-Watch 2021 | — | Revised with S76G GNSS, BMA423, improved PMU |
