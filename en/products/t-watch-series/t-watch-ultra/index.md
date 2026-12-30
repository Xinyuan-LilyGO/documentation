---
title: T-Watch Ultra
show_source: false
tags: Smart Watch, ESP32-S3, LoRa, GNSS, AMOLED, AI Sensor, NFC
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t-watch-ultra" />
<SkuBadge sku="K253-01" />
<SkuBadge sku="K253-02" />
<SkuBadge sku="K253-04" />
<ImageGallery :columns="3" :images="[
  { src: '/products/t-watch-series/t-watch-ultra/index/image/t-watch-ultra-1.jpg', alt: 'T-Watch Ultra front view' },
  { src: '/products/t-watch-series/t-watch-ultra/index/image/t-watch-ultra-2.jpg', alt: 'T-Watch Ultra physical image' },
  { src: '/products/t-watch-series/t-watch-ultra/index/image/t-watch-ultra-pin.jpg', alt: 'T-Watch Ultra pin diagram' }
]" />

## Overview

T-Watch Ultra is a high-performance smart watch development module based on **ESP32-S3**, with 16 MB QSPI Flash and 8 MB QSPI PSRAM. It integrates a **2.06-inch CO5300 AMOLED** display (410 × 502, QSPI), CST9217 touch, BHI260AP smart sensor, MIA-M10Q GNSS, ST25R3916 NFC, a selectable radio module, T3902 PDM microphone, MAX98357A amplifier, DRV2605 haptic driver, AXP2101 PMU, XL9555 IO expander, and a MicroSD slot. The built-in battery is 1100 mAh. The enclosure measures **63.5 × 49 × 22 mm** without the strap.

## Quick Start

> See the same-directory [Quick Start Guide](quick-start.md) for detailed steps.

<ProductFirmwareFlasher product-id="t-watch-ultra" />

### Example Applications

| Example | Arduino IDE | Description |
| :-----: | :---------: | :---------- |
| [Watch UI](https://github.com/Xinyuan-LilyGO/LilyGoLib) | ✓ | Watch interface example |
| [GNSS Tracking](https://github.com/Xinyuan-LilyGO/LilyGoLib) | ✓ | Satellite positioning |
| [LoRa Communication](https://github.com/Xinyuan-LilyGO/LilyGoLib) | ✓ | Radio communication test |
| [AI Sensor](https://github.com/Xinyuan-LilyGO/LilyGoLib) | ✓ | Motion recognition |
| [NFC Reader](https://github.com/Xinyuan-LilyGO/LilyGoLib) | ✓ | NFC function demo |

### PlatformIO

PlatformIO does not currently support the Arduino-ESP32 3.x setup used by the main LilyGoLib repository. For PlatformIO development, use the separate [LilyGoLib-PlatformIO](https://github.com/Xinyuan-LilyGO/LilyGoLib-PlatformIO) repository, which uses Arduino-ESP32 2.0.17 (ESP-IDF 4.4.7).

### Arduino

1. Install [Arduino IDE](https://www.arduino.cc/en/software)
2. Install [Arduino ESP32 **V3.3.0-alpha1** or higher](https://docs.espressif.com/projects/arduino-esp32/en/latest/installing.html)
   - Boards Manager URL: `https://espressif.github.io/arduino-esp32/package_esp32_dev_index.json`
3. [Download LilyGoLib](https://github.com/Xinyuan-LilyGO/LilyGoLib/archive/refs/heads/master.zip) and install via **Sketch → Include Library → Add .ZIP Library**
4. Download [LilyGoLib-ThirdParty](https://github.com/Xinyuan-LilyGO/LilyGoLib-ThirdParty), then copy the folders inside it into your Arduino `libraries` folder. Do not copy only the outer `LilyGoLib-ThirdParty` folder.
5. Open **File** → **Examples** → **LilyGoLib** → **helloworld**.
6. Select **Tools** → **Board** → **esp32** → **LilyGo T-Watch-Ultra**, then configure:

| Arduino IDE Setting | Value |
| :-----------------: | :---: |
| Board | **LilyGo T-Watch-Ultra** |
| Port | Device port |
| Upload Speed | 921600 |
| Upload Mode | **UART0 / Hardware CDC** |
| USB Mode | **Hardware CDC and JTAG** |
| USB CDC On Boot | Enabled |
| USB Firmware MSC On Boot | Disabled |
| USB DFU On Boot | Disabled |
| CPU Frequency | 240 MHz (WiFi) |
| Core Debug Level | None |
| Erase All Flash Before Sketch Upload | Disabled |
| JTAG Adapter | Disabled |
| Partition Scheme | **16M Flash (3MB APP/9.9MB FATFS)** |
| Board Revision | **Radio-SX1262** (or per your RF module) |
| Arduino Runs On | Core 1 |
| Events Run On | Core 1 |

   Board Revision options: `Radio-SX1262` / `Radio-SX1280` / `Radio-CC1101` / `Radio-LR1121` / `Radio-SI4432`

7. Click **Upload**.

> Do not upgrade the libraries supplied by LilyGoLib-ThirdParty until the factory example works. If there is no serial output, confirm that **USB CDC On Boot** is **Enabled**.
>
> If upload fails or the USB port repeatedly connects and disconnects, enter download mode: connect USB-C, hold **BOOT**, press and release **RST**, release **BOOT**, upload, then press **RST** to exit download mode.

### Development Platforms

1. [Arduino IDE](https://www.arduino.cc/en/software) with Arduino-ESP32 3.3.0-alpha1 or later
2. [PlatformIO](https://platformio.org/) through the separate [LilyGoLib-PlatformIO](https://github.com/Xinyuan-LilyGO/LilyGoLib-PlatformIO) repository and Arduino-ESP32 2.0.17


## Related Videos

<!-- Pending verification. Add authoritative product information here. -->

## Key Features

- ESP32-S3 @ 240 MHz, 16 MB QSPI Flash, 8 MB QSPI PSRAM, Wi-Fi + Bluetooth 5.0
- 2.06-inch CO5300 AMOLED (410 × 502, 600 nit, QSPI), CST9217 capacitive touch
- Selectable SX1262, SX1280, CC1101, LR1121, or SI4432 radio; MIA-M10Q GNSS; ST25R3916 NFC
- BHI260AP smart sensor, T3902 PDM microphone, MAX98357A amplifier, and DRV2605 haptic driver
- AXP2101 power management, 1100 mAh battery, and MicroSD up to 32 GB (FAT32)

## Specifications

| Feature | Specification |
| :------------------------------: | :------------------------------: |
| MCU | ESP32-S3 @ Dual-core LX7, 240 MHz |
| Flash | 16 MB (QSPI) |
| PSRAM | 8 MB (QSPI) |
| Wi-Fi | 2.4 GHz 802.11 b/g/n |
| Bluetooth | Bluetooth 5.0 LE |
| Display | 2.06-inch CO5300 AMOLED, 410 × 502, 600 nit, 60000:1 contrast (QSPI) |
| Touch | CST9217 Capacitive |
| Radio options | SX1262 / SX1280 / CC1101 / LR1121 / SI4432 |
| GNSS | MIA-M10Q Multi-constellation |
| NFC | ST25R3916 |
| AI Sensor | BHI260AP Motion Sensor |
| Audio Output | MAX98357A (I2S) |
| Microphone | T3902 (PDM) |
| Haptic Motor | DRV2605 |
| Power Management | AXP2101 |
| RTC | PCF85063A |
| IO Expander | XL9555 (16 IOs) |
| Storage | MicroSD, maximum 32 GB (FAT32) |
| Battery | 3.7 V, 1100 mAh (4.07 Wh) |
| USB | 1 × USB-C for charging and programming; no external power output |
| Buttons | POWER (hold 1 s to turn on / 6 s to turn off) + BOOT (GPIO0) |
| Display Operating Temperature | -20 ~ 70 °C |
| Dimensions | 63.5 × 49 × 22 mm (without strap) |


## Pinout

<img src="/products/t-watch-series/t-watch-ultra/index/image/t-watch-ultra-pin.jpg" alt="T-Watch Ultra pin diagram" width=100%>

### Pin Mapping

The SD card, NFC reader and LoRa radio share SPI. The touch panel, sensor, RTC, PMU, haptic driver and XL9555 share I2C. The XL9555 rows list expander ports. Blank cells indicate signals handled by the other device.

#### Display

| CO5300   | CS     | DATA0  | DATA1  | DATA2  | DATA3  | SCK    | TE    | RESET  | Power EN |
| :------: | :----: | :----: | :----: | :----: | :----: | :----: | :---: | :----: | :------: |
| ESP32-S3 | GPIO41 | GPIO38 | GPIO39 | GPIO42 | GPIO45 | GPIO40 | GPIO6 | GPIO37 |          |
| XL9555   |        |        |        |        |        |        |       |        | P07      |

#### Touch Panel

| CST9217  | SDA   | SCL   | INT    | RESET |
| :------: | :---: | :---: | :----: | :---: |
| ESP32-S3 | GPIO3 | GPIO2 | GPIO12 |       |
| XL9555   |       |       |        | P10   |

#### SD Card

| SD       | MOSI   | MISO   | SCK    | CS     | Card Detect |
| :------: | :----: | :----: | :----: | :----: | :---------: |
| ESP32-S3 | GPIO34 | GPIO33 | GPIO35 | GPIO21 |             |
| XL9555   |        |        |        |        | P12         |

#### Real-Time Clock

| PCF85063A | SDA   | SCL   | INT   |
| :-------: | :---: | :---: | :---: |
| ESP32-S3  | GPIO3 | GPIO2 | GPIO1 |

#### NFC

| ST25R3916 | MOSI   | MISO   | SCK    | CS    | INT   |
| :-------: | :----: | :----: | :----: | :---: | :---: |
| ESP32-S3  | GPIO34 | GPIO33 | GPIO35 | GPIO4 | GPIO5 |

#### Inertial Sensor

| BHI260AP | SDA   | SCL   | INT   |
| :------: | :---: | :---: | :---: |
| ESP32-S3 | GPIO3 | GPIO2 | GPIO8 |

#### PDM Microphone

| T3902    | SCK    | DATA   |
| :------: | :----: | :----: |
| ESP32-S3 | GPIO17 | GPIO18 |

#### Audio Amplifier

| MAX98357A | BCLK  | WCLK   | DOUT   |
| :-------: | :---: | :----: | :----: |
| ESP32-S3  | GPIO9 | GPIO10 | GPIO11 |

#### GNSS

| MIA-M10Q | TX     | RX     | PPS    |
| :------: | :----: | :----: | :----: |
| ESP32-S3 | GPIO43 | GPIO44 | GPIO13 |

#### LoRa

| SX1262 / SX1280 | MOSI   | MISO   | SCK    | RST    | BUSY   | CS     | INT    |
| :-------------: | :----: | :----: | :----: | :----: | :----: | :----: | :----: |
| ESP32-S3        | GPIO34 | GPIO33 | GPIO35 | GPIO47 | GPIO48 | GPIO36 | GPIO14 |

#### Power Management

| AXP2101  | SDA   | SCL   | INT   |
| :------: | :---: | :---: | :---: |
| ESP32-S3 | GPIO3 | GPIO2 | GPIO7 |

#### Haptic Driver

| DRV2605  | SDA   | SCL   | EN    |
| :------: | :---: | :---: | :---: |
| ESP32-S3 | GPIO3 | GPIO2 |       |
| XL9555   |       |       | P06   |

#### I/O Expander

| XL9555   | SDA   | SCL   |
| :------: | :---: | :---: |
| ESP32-S3 | GPIO3 | GPIO2 |

#### Buttons

| Button   | BOOT  |
| :------: | :---: |
| ESP32-S3 | GPIO0 |

All of these pins are assigned to onboard peripherals.

## Dimensions

<!-- Pending verification. Add authoritative product information here. -->

## Package Contents


![Packaging contents image 1](/products/t-watch-series/t-watch-ultra/index/image/package-contents-1.jpg)


## Schematic

* [T-Watch Ultra V1.0 Schematic](/products/t-watch-series/t-watch-ultra/index/hardware/T-Watch-Ultra-V1.0-SCH-25-07-24.pdf)

## Datasheets

* [ESP32-S3 Datasheet](/datasheet/esp32-s3_datasheet_en.pdf)
* [SX1262 Datasheet](/datasheet/DS_SX1261_SX1262.pdf)
* [MIA-M10Q GNSS Datasheet](/datasheet/MIA-M10Q_DataSheet_UBX-22015849.pdf)
* [BHI260AP Datasheet](/datasheet/bst-bhi260ap-ds000.pdf)
* [AXP2101 Datasheet](/datasheet/AXP2101_Datasheet_V1.4_en.pdf)

## Software Development

* [LilyGoLib GitHub Repository](https://github.com/Xinyuan-LilyGO/LilyGoLib)

### Dependent Libraries

* [LilyGoLib](https://github.com/Xinyuan-LilyGO/LilyGoLib)
* [LilyGoLib-ThirdParty](https://github.com/Xinyuan-LilyGO/LilyGoLib-ThirdParty)
* [Arduino_GFX](https://github.com/moononournation/Arduino_GFX)
* [LVGL](https://lvgl.io/)
* [RadioLib](https://github.com/jgromes/RadioLib)
* [TinyGPSPlus](https://github.com/mikalhart/TinyGPSPlus)

## FAQ

* **Q. What advantages does T-Watch Ultra have over other versions?**
  A. The Ultra features a larger AMOLED screen, BHI260AP AI motion sensor, multi-constellation GNSS, NFC, and a larger 1100 mAh battery.

* **Q. How to power on and off?**
  A. Press and hold the POWER button for 1 second to power on, and hold it for 6 seconds to power off.

* **Q. Which GNSS constellations are supported?**
  A. The MIA-M10Q supports GPS, GLONASS, Galileo, BeiDou, and more.

* **Q. Why does my board keep failing to upload programs?**
  A. Enter download mode: hold **BOOT** → press **RST** → release **RST** → release **BOOT** → upload → press **RST** to exit.

* **Q. No serial output?**
  A. Ensure **USB CDC On Boot** is set to **Enabled**.


## Changelog

| Version | Release Date | Update Description |
| :-----: | :----------: | :----------------: |
| T-Watch-Ultra V1.0 | — | Initial version |


## Electrical Parameters

| Feature | Details |
| :-- | :-- |
| USB-C Input Voltage | 3.9 V - 6 V |
| Charge Current | 0 - 1024 mA (programmable) |
| Battery Voltage | 3.7 V |
| Battery Capacity | 1100 mAh (4.07 Wh) |

> Recommended charging current: **< 500 mA**. Excessive charging current may cause the PMU temperature to become too high. The charging current should not exceed half of the battery capacity.


## Power Consumption Reference

| Mode | Wake-Up Source | Current |
| :-- | :-- | :-- |
| Light sleep | Power + BOOT buttons + touch panel | 4.6 mA |
| Light sleep | Power + BOOT buttons | 2.1 mA |
| Deep sleep | Power + BOOT buttons (backup power on) | 1.1 mA |
| Deep sleep | Power + BOOT buttons (backup power off) | 840 µA |
| Deep sleep | Touch panel | 3.34 mA |
| Deep sleep | Timer (backup power off) | 850 µA |
| Deep sleep | Timer (backup power on) | 1.1 mA |
| Power off | Backup power only | 77 µA |

> Reference measurements from the [official T-Watch Ultra hardware documentation](https://github.com/Xinyuan-LilyGO/LilyGoLib/blob/master/docs/hardware/lilygo-t-watch-ultra.md#-power-consumption-reference). Actual current depends on firmware and enabled peripherals.
