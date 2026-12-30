---
title: T-TWR
show_source: false
tags: ESP32-S3, GNSS, Walkie-Talkie, OLED
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t-twr-rev2-1?variant=44505308528821" />
<SkuBadge sku="H709" />
<SkuBadge sku="H710" />
<ImageGallery :columns="3" :images="[
  { src: '/products/t-twr-series/t-twr/index/image/t-twr-1.jpg', alt: 'T-TWR front view' },
  { src: '/products/t-twr-series/t-twr/index/image/t-twr-2.jpg', alt: 'T-TWR physical image' },
  { src: '/products/t-twr-series/t-twr/index/image/t-twr-3.jpg', alt: 'T-TWR pin diagram' }
]" />

## Overview

T-TWR REV2.1 is a portable walkie-talkie and GNSS development board based on **ESP32-S3-WROOM-1-N16R8** (16 MB Flash, 8 MB OPI PSRAM). Features **SA868** UHF (400–480 MHz) or VHF (134–174 MHz) walkie-talkie module, **L76K GNSS** (GPS/BDS/GLONASS + AGNSS), **1.3-inch SH1106 OLED** (128 × 64, I²C), **AXP2102 PMU**, WS2812 RGB LED, TF card, and microphone. Supports 21700/18650 battery, USB, PTT button, and rotary encoder. 126 × 39 × 29 mm.

> T-TWR has UHF (400–480 MHz) and VHF (134–174 MHz) versions. **The RF antenna must be connected before powering on** — operating without an antenna may damage the SA868 module and trigger PMU auto-shutdown.

> **REV2.1 requires a battery for radio operation.** USB alone cannot supply sufficient current for the RF unit; connect a 21700 or 18650 battery.

## Quick Start

> See the same-directory [Quick Start Guide](quick-start.md) for detailed steps.

<ProductFirmwareFlasher product-id="t-twr" />

### Example Applications

| Example | PlatformIO/Arduino | ESP-IDF | Description |
| :-----: | :----------------: | :-----: | :---------: |
| [Factory](https://github.com/Xinyuan-LilyGO/T-TWR/tree/master/examples/Factory) | ✓ | | Factory application |
| [GPS_Basic_Example](https://github.com/Xinyuan-LilyGO/T-TWR/tree/master/examples/GPS_Basic_Example) | ✓ | | Basic GPS example |
| [SA868_ATDebug_Example](https://github.com/Xinyuan-LilyGO/T-TWR/tree/master/examples/SA868_ATDebug_Example) | ✓ | | SA868 AT command debug |
| [SA868_ESPSendAudio_Example](https://github.com/Xinyuan-LilyGO/T-TWR/tree/master/examples/SA868_ESPSendAudio_Example) | ✓ | | Radio audio transmission |
| [U8g2_GraphicsTest_Example](https://github.com/Xinyuan-LilyGO/T-TWR/tree/master/examples/U8g2_GraphicsTest_Example) | ✓ | | OLED graphics test |

### PlatformIO

1. Install [Visual Studio Code](https://code.visualstudio.com/) and [Python](https://www.python.org/)
2. Search for and install the **PlatformIO IDE** extension in VS Code
3. Clone the [T-TWR](https://github.com/Xinyuan-LilyGO/T-TWR) repository and open the project folder
4. Open `platformio.ini` and uncomment the desired example under `[platformio]`
5. Click **✓** to compile, click **→** to upload

### Arduino

1. Install [Arduino IDE](https://www.arduino.cc/en/software)
2. Install [Arduino ESP32](https://docs.espressif.com/projects/arduino-esp32/en/latest/)
3. Copy all folders from `T-TWR/lib` to your Arduino libraries folder
4. In **Tools** → **Board**, configure:

| Arduino IDE Setting | Value |
| :-----------------: | :---: |
| Board | **ESP32S3 Dev Module** |
| Upload Speed | 921600 |
| USB Mode | **Hardware CDC and JTAG** |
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

5. Click **Upload**

### Development Platforms

1. [PlatformIO](https://platformio.org/)
2. [Arduino IDE](https://www.arduino.cc/en/software)


## Related Videos

<!-- Pending verification. Add authoritative product information here. -->

## Key Features

- ESP32-S3-WROOM-1-N16R8 @ 240 MHz, 16 MB Flash, 8 MB OPI PSRAM, Wi-Fi + BT 5.0
- SA868 walkie-talkie module: UHF 400–480 MHz or VHF 134–174 MHz
- L76K GNSS (GPS/BDS/GLONASS + AGNSS)
- 1.3-inch SH1106 OLED (128 × 64), AXP2102 PMU, WS2812 RGB
- 21700/18650 battery, TF card, PTT button, rotary encoder, 126 × 39 × 29 mm

## Specifications

| Feature | Specification |
| :------------------------------: | :------------------------------: |
| MCU | ESP32-S3-WROOM-1-N16R8 |
| Flash | 16 MB |
| PSRAM | 8 MB (Octal SPI) |
| Wi-Fi | 2.4 GHz 802.11 b/g/n |
| Bluetooth | Bluetooth 5.0 LE |
| Display | 1.3-inch SH1106 OLED, 128 × 64, I²C |
| Radio | SA868 UHF (400–480 MHz) or VHF (134–174 MHz) |
| GNSS | L76K (GPS/BDS/GLONASS + AGNSS) |
| Power Management | AXP2102 PMU |
| Battery | 21700 / 18650 (spring holder) |
| Audio | RS2257XC6, built-in condenser microphone |
| LED | WS2812 RGB |
| Storage | TF card slot |
| USB | 1 × Type-C (USB + OTG) |
| Expansion | 2 × STEMMA QT/QWIIC (1 mm 4-pin) + 2 × 15-pin IO |
| Buttons | RESET + BOOT + PWR + PTT |
| Mounting Holes | 2 × 2 mm |
| Dimensions | 126 × 39 × 29 mm + 200 mm antenna |


## Pinout

<img src="/products/t-twr-series/t-twr/index/image/t-twr-3.jpg" alt="T-TWR pin diagram" width=100%>

### Pin Mapping

#### PTT Button

| Button   | PTT   |
| :------: | :---: |
| ESP32-S3 | GPIO3 |

#### Radio Module

| SA868    | TX     | RX     | PTT    | PD     | RF     | AU    |
| :------: | :----: | :----: | :----: | :----: | :----: | :---: |
| ESP32-S3 | GPIO39 | GPIO48 | GPIO41 | GPIO40 | GPIO38 | GPIO1 |

The board view labels RF as **GPIO38**. The module view at the top right labels RF as **GPIO39**, which it also labels TX. Check the schematic for your revision before use.

#### Microphone

| Microphone | MIC    |
| :--------: | :----: |
| ESP32-S3   | GPIO18 |

#### SPI

| SPI      | MOSI   | MISO   | SCK    | CS     |
| :------: | :----: | :----: | :----: | :----: |
| ESP32-S3 | GPIO11 | GPIO13 | GPIO12 | GPIO10 |

#### OLED Display

| SH1106   | SDA   | SCL   |
| :------: | :---: | :---: |
| ESP32-S3 | GPIO8 | GPIO9 |

#### Power Management

| AXP2102  | SDA   | SCL   | IRQ   |
| :------: | :---: | :---: | :---: |
| ESP32-S3 | GPIO8 | GPIO9 | GPIO4 |

#### QWIIC (I2C)

| QWIIC    | SDA   | SCL   |
| :------: | :---: | :---: |
| ESP32-S3 | GPIO8 | GPIO9 |

The OLED, power management IC and QWIIC connector share the I2C bus. LDO1, LDO2, LDO3, DC1 and DC5 are power outputs.

#### GNSS

| L76K     | TX    | RX    | PPS   |
| :------: | :---: | :---: | :---: |
| ESP32-S3 | GPIO6 | GPIO5 | GPIO7 |

#### Battery Measurement

| Battery  | ADC    |
| :------: | :----: |
| ESP32-S3 | GPIO15 |

#### Rotary Encoder

| Encoder  | A      | B      | OK     |
| :------: | :----: | :----: | :----: |
| ESP32-S3 | GPIO47 | GPIO46 | GPIO21 |

#### RGB LED

| WS2812   | DATA   |
| :------: | :----: |
| ESP32-S3 | GPIO42 |

#### Clock Outputs

| Clock    | CLK_OUT1 | CLK_OUT2 |
| :------: | :------: | :------: |
| ESP32-S3 | GPIO43   | GPIO44   |

#### UART

| UART     | U0CTS  | U0RTS  |
| :------: | :----: | :----: |
| ESP32-S3 | GPIO16 | GPIO15 |

GPIO15 is labeled both BAT ADC and U0RTS. Account for this when using UART hardware flow control.

## Dimensions

<!-- Pending verification. Add authoritative product information here. -->

## Package Contents


> **Pending verification:** No package list is recorded in this repository snapshot.

## Schematic

* [T-TWR-Plus Rev2.1 Schematic](/products/t-twr-series/t-twr-plus/index/hardware/T-TWR-Plus_Rev2.1.pdf)

## Datasheets

* [ESP32-S3 Datasheet](/datasheet/esp32-s3_datasheet_en.pdf)

## Software Development

* [T-TWR GitHub Repository](https://github.com/Xinyuan-LilyGO/T-TWR)

### Dependent Libraries

* [AceButton](https://github.com/bxparks/AceButton)
* [Adafruit_NeoPixel](https://github.com/adafruit/Adafruit_NeoPixel)
* [ESP8266Audio](https://github.com/earlephilhower/ESP8266Audio)
* [SdFat - Adafruit Fork](https://github.com/adafruit/SdFat)
* [TinyGPSPlus](https://github.com/mikalhart/TinyGPSPlus)
* [U8g2](https://github.com/olikraus/u8g2)
* [XPowersLib](https://github.com/lewisxhe/XPowersLib)

## FAQ

* **Q. Why does my board keep failing to upload programs?**
  A. Press **PWR** to power on, then hold **BOOT**, press **RST** once and release, then release **BOOT** and start uploading.

* **Q. Can I power the board with USB alone?**
  A. For REV2.1, USB alone cannot supply sufficient current for RF operation. Connect a 21700 or 18650 battery for radio use.

* **Q. The RF antenna must always be connected?**
  A. Yes. Always connect the glue-stick (RF) antenna before powering on. Without an antenna, the SA868 module may be damaged, and the PMU will automatically cut power to the RF unit.

* **Q. How do I power on/off?**
  A. Press **PWR** for 1 second to power on; hold **PWR** for 6 seconds to shut down. On REV2.1, inserting the battery auto-powers the board.

## Changelog

| Version | Release Date | Update Description |
| :-----: | :----------: | :----------------: |
| T-TWR REV2.0 | — | Initial version with NiceRF/OpenRTX firmware options |
| T-TWR REV2.1 | — | Current version; removed external mic jack; auto power-on with battery |


## Power Consumption Reference

| Hardware | Mode / Test Firmware | Current |
| :-- | :-- | :-- |
| T-TWR Rev2.1 | Deep sleep / `Factory` example | About 680 µA |

> Reference measurement published in the [official T-TWR repository](https://github.com/Xinyuan-LilyGO/T-TWR#faq). Radio transmit current is substantially higher and depends on the selected power level; use a battery capable of supplying the required peak current.
