---
title: T-Watch S3
show_source: false
tags: T-Watch, ESP32-S3, Smart Watch, LoRa
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t-watch-s3" />
<SkuBadge sku="K214" />
<SkuBadge sku="K215" />
<SkuBadge sku="K216" />
<SkuBadge sku="K217" />
<SkuBadge sku="K221" />
<SkuBadge sku="K222" />
<SkuBadge sku="K264" />
<SkuBadge sku="L914" />
<SkuBadge sku="K250" />
<SkuBadge sku="K251" />
<SkuBadge sku="DEK215" />
<SkuBadge sku="USK222" />

<ImageGallery :columns="3" :images="[
  { src: '/products/t-watch-series/t-watch-s3/index/image/t-watch-s3-1.jpg', alt: 'T-Watch S3 front view' },
  { src: '/products/t-watch-series/t-watch-s3/index/image/t-watch-s3-3.jpg', alt: 'T-Watch S3 pin diagram' },
  { src: '/products/t-watch-series/t-watch-s3/index/image/t-watch-s3-info.jpg', alt: 'T-Watch S3 information' }
]" />

## Overview

T-Watch S3 is a multifunctional smart wearable device integrating high-performance hardware with wireless communication technology, suitable for sports health monitoring, remote interaction, and audio scenarios. Core features include a **1.54-inch 240 × 240 LCD**, **BMA423** 3-axis sensor, capacitive touch, **Max98357A** audio amplifier and PDM microphone. Available in **SX1262** and **SX1280** LoRa versions. **51.5 × 42 × 20 mm** (without strap).

## Quick Start

> See the same-directory [Quick Start Guide](quick-start.md) for detailed steps.

<ProductFirmwareFlasher product-id="t-watch-s3" />

### Example Applications

| Example | PlatformIO/Arduino | ESP-IDF | Description |
| :-----: | :----------------: | :-----: | :---------: |
| [TTGO_TWatch_Library Examples](https://github.com/Xinyuan-LilyGO/TTGO_TWatch_Library/tree/t-watch-s3) | ✓ | | Watch UI, sensor, and LoRa examples |

### PlatformIO

1. Install [Visual Studio Code](https://code.visualstudio.com/) and [Python](https://www.python.org/)
2. Search for and install the **PlatformIO IDE** extension in VS Code
3. Clone the [TTGO_TWatch_Library](https://github.com/Xinyuan-LilyGO/TTGO_TWatch_Library/tree/t-watch-s3) repository (branch: `t-watch-s3`)
4. Open `platformio.ini` and under `[platformio]` uncomment the desired environment
5. Click **✓** to compile, click **→** to upload

### Arduino

1. Install [Arduino IDE](https://www.arduino.cc/en/software)
2. Add ESP32 boards URL: `https://espressif.github.io/arduino-esp32/package_esp32_index.json`
3. In **Tools** → **Board**, configure:

| Arduino IDE Setting | Value |
| :-----------------: | :---: |
| Board | **ESP32S3 Dev Module** |
| Upload Speed | 921600 |
| USB Mode | **UART0/Hardware CDC** |
| USB CDC On Boot | Enabled |
| USB Firmware MSC On Boot | Disabled |
| USB DFU On Boot | Disabled |
| CPU Frequency | 240 MHz (WiFi) |
| Flash Mode | **QIO 80 MHz** |
| Flash Size | **16MB (128Mb)** |
| Core Debug Level | None |
| Partition Scheme | **16M Flash (3MB APP/9.9MB FATFS)** |
| PSRAM | **OPI PSRAM** |
| Arduino Runs On | Core 1 |
| Events Run On | Core 1 |

4. Click **Upload**

### Development Platforms

1. [PlatformIO](https://platformio.org/)
2. [Arduino IDE](https://www.arduino.cc/en/software)
3. [ESP-IDF](https://www.espressif.com/en/products/sdks/esp-idf)
4. [MicroPython](https://micropython.org/)


## Related Videos

- [Getting started with T-Watch S3](https://www.youtube.com/watch?v=RCYUN5yAnUk)

## Key Features

- ESP32-S3 @ 240 MHz, 16 MB Flash, 8 MB OPI PSRAM, Wi-Fi + BT 5.0
- 1.54-inch LCD (240 × 240), BMA423 accelerometer, capacitive touch
- SX1262/SX1280 LoRa (433–923 MHz), Max98357A audio + PDM mic
- DRV2605 haptic motor, AXP2101 PMU, 51.5 × 42 × 20 mm (without strap)

## Specifications

| Feature | Specification |
| :------------------------------: | :------------------------------: |
| MCU | ESP32-S3 @ Dual-core LX7, 240 MHz |
| Flash | 16 MB |
| PSRAM | 8 MB (OPI) |
| Wi-Fi | 2.4 GHz 802.11 b/g/n |
| Bluetooth | Bluetooth 5.0 LE |
| Display | 1.54-inch LCD, 240 × 240 (SPI) |
| Touch | Capacitive touchscreen (I2C) |
| Accelerometer | BMA423 (I2C) |
| LoRa | SX1262 / SX1280, 433–923 MHz (selectable) |
| Haptic Motor | DRV2605 (I2C) |
| Power Management | AXP2101 |
| Audio Output | Max98357A amplifier |
| Audio Input | PDM Microphone |
| USB | 1 × USB + OTG (Micro connector) |
| Buttons | POWER (hold 2 s on / 6 s off) + BOOT (built-in) |
| Power Input | 5 V / 500 mA |
| Dimensions | 51.5 × 42 × 20 mm (without strap) |


## Pinout

<img src="/products/t-watch-series/t-watch-s3/index/image/t-watch-s3-pinout.jpg" alt="T-Watch S3 pin diagram" width=100%>

### Pin Mapping

The touch panel uses a dedicated I2C bus. The RTC, accelerometer, PMU and haptic driver share GPIO10 and GPIO11.

#### Display

| ST7789V3 | MOSI   | SCLK   | CS     | DC     | BL     |
| :------: | :----: | :----: | :----: | :----: | :----: |
| ESP32-S3 | GPIO13 | GPIO18 | GPIO12 | GPIO38 | GPIO45 |

The display MISO and RESET signals and the touch panel RESET are unconnected.

#### Touch Panel

| FT6336U  | SDA    | SCL    | INT    |
| :------: | :----: | :----: | :----: |
| ESP32-S3 | GPIO39 | GPIO40 | GPIO16 |

#### Real-Time Clock

| PCF8563  | SDA    | SCL    | INT    |
| :------: | :----: | :----: | :----: |
| ESP32-S3 | GPIO10 | GPIO11 | GPIO17 |

#### Accelerometer

| BMA423   | SDA    | SCL    | INT    |
| :------: | :----: | :----: | :----: |
| ESP32-S3 | GPIO10 | GPIO11 | GPIO14 |

#### Power Management

| AXP2101  | SDA    | SCL    | INT    |
| :------: | :----: | :----: | :----: |
| ESP32-S3 | GPIO10 | GPIO11 | GPIO21 |

#### Haptic Driver

| DRV2605  | SDA    | SCL    |
| :------: | :----: | :----: |
| ESP32-S3 | GPIO10 | GPIO11 |

#### LoRa

| SX1262 / SX1280 | SCK   | MISO  | MOSI  | CS    | DIO1  | RST   | BUSY  |
| :-------------: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| ESP32-S3        | GPIO3 | GPIO4 | GPIO1 | GPIO5 | GPIO9 | GPIO8 | GPIO7 |

#### Audio Amplifier

| MAX98357A | BCLK   | WCLK   | DOUT   |
| :-------: | :----: | :----: | :----: |
| ESP32-S3  | GPIO48 | GPIO15 | GPIO46 |

#### PDM Microphone

| SPM1423HM4H | SCK    | DATA   |
| :---------: | :----: | :----: |
| ESP32-S3    | GPIO44 | GPIO47 |

#### Infrared Transmitter

| IR       | TX    |
| :------: | :---: |
| ESP32-S3 | GPIO2 |

No host GPIO has been confirmed for a buzzer.

## Dimensions

<img src="/products/t-watch-series/t-watch-s3/index/image/t-watch-s3-info.jpg" alt="T-Watch S3 Dimension" width=100%>


## Package Contents


> **Pending verification:** No package list is recorded in this repository snapshot.

## Schematic

* [T-Watch S3 Schematic](/products/t-watch-series/t-watch-s3/index/hardware/T_WATCH_S3.pdf)

## Datasheets

* [ESP32-S3 Datasheet](/datasheet/esp32-s3_datasheet_en.pdf)

## Software Development

* [TTGO_TWatch_Library GitHub Repository](https://github.com/Xinyuan-LilyGO/TTGO_TWatch_Library/tree/t-watch-s3)

### Dependent Libraries

* [TTGO_TWatch_Library](https://github.com/Xinyuan-LilyGO/TTGO_TWatch_Library/tree/t-watch-s3)

## FAQ

* **Q. How to power on and off?**
  A. Press and hold the POWER button for 2 seconds to power on, hold for 6 seconds to power off.

* **Q. Why does my board keep failing to upload programs?**
  A. Hold **BOOT** and press **RST** once, release RST while still holding BOOT, then start the upload.

* **Q. Which LoRa versions are available?**
  A. SX1262 (Sub-GHz, 433–923 MHz) and SX1280 (2.4 GHz). Choose according to regional regulations.


## Changelog

| Version | Release Date | Update Description |
| :-----: | :----------: | :----------------: |
| T-Watch-S3 V1.0 | — | Initial version |


## Electrical Parameters

| Feature | Details |
| :-- | :-- |
| MicroUSB Input Voltage | 3.9 V - 6 V |
| Charge Current | 0 - 1024 mA (programmable) |
| Battery Voltage | 3.8 V |
| Battery Capacity | 470 mAh |

> Recommended charging current: **< 130 mA**. Excessive charging current may damage the battery. If the watch will not be used for an extended period, turn the battery switch to OFF.



## Product Comparison

<img src="/products/t-watch-series/t-watch-s3/index/image/t-watch-s3-compare.jpg" alt="T-Watch S3 product comparison" width=100%>


## Power Consumption Reference

| Mode | Wake-Up Source | Current |
| :-- | :-- | :-- |
| Light sleep | Power + BOOT buttons + touch panel | 2.38 mA |
| Light sleep | Power + BOOT buttons | N/A |
| Deep sleep | Power + BOOT buttons (backup power on) | 530 µA |
| Deep sleep | Power + BOOT buttons (backup power off) | 460 µA |
| Deep sleep | Touch panel | 1.08 mA |
| Deep sleep | Timer (backup power on) | 510 µA |
| Deep sleep | Timer (backup power off) | 460 µA |
| Power off | Backup power only | 50 µA |

> Reference measurements from the [official T-Watch S3 hardware documentation](https://github.com/Xinyuan-LilyGO/LilyGoLib/blob/master/docs/hardware/lilygo-t-watch-s3.md#-power-consumption-reference). Actual current depends on firmware and enabled peripherals. The touch reset pin is not connected; putting the touch controller to sleep disables touch wake-up.
