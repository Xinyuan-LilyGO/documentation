---
title: T-Beam 1W
show_source: false
tags: LoRa, GPS, ESP32-S3, OLED, AXP2101
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t-beam-1w" />
<SkuBadge sku="H768-01" />
<SkuBadge sku="H768" />
<SkuBadge sku="H768-04" />
<SkuBadge sku="H768-03" />
<SkuBadge sku="H768-02" />
<ImageGallery :columns="3" :images="[
  { src: '/products/t-beam-series/t-beam-1w/index/image/t-beam-1w-1.jpg', alt: 'T-Beam 1W front view' },
  { src: '/products/t-beam-series/t-beam-1w/index/image/t-beam-1w-2.jpg', alt: 'T-Beam 1W physical image' },
  { src: '/products/t-beam-series/t-beam-1w/index/image/t-beam-1w-info-en.jpg', alt: 'T-Beam 1W component overview' }
]" />

## Overview

T-Beam-1W is a high-performance IoT development board integrating **ESP32-S3** dual-core processor, **LoRa SX1262** module (max 32 dBm output power), **GPS L76K** positioning module, **SH1106 OLED screen**, and **AXP2101 power management chip**. Onboard TF card slot, QWIIC interface, and external antenna interface; supports Wi-Fi, Bluetooth 5.0, and LoRa communication. Suitable for long-distance communication, positioning tracking, environmental monitoring, and other application scenarios.

> **Usage Notes:**
> 1. This board does not charge external 7.4V batteries — powered by battery only.
> 2. Always connect the antenna before transmission to avoid damaging the RF module.
> 3. GPIOs marked ❌ in the pin table are already connected to internal modules and cannot be reused.
> 4. The maximum output power of the RF module on this board is 32 dBm.

## Quick Start

> See the same-directory [Quick Start Guide](quick-start.md) for detailed steps.


### Example Applications

| Example | PlatformIO/Arduino | ESP-IDF | Description |
| :-----: | :----------------: | :-----: | :---------: |
| [LilyGo-LoRa-Series](https://github.com/Xinyuan-LilyGO/LilyGo-LoRa-Series) | ✓ | | LoRa, GPS, OLED examples |

### PlatformIO

1. Install [Visual Studio Code](https://code.visualstudio.com/) and [Python](https://www.python.org/)
2. Search for and install the **PlatformIO IDE** extension in VS Code
3. After restarting VS Code, click **File** → **Open Folder** → select the `LilyGo-LoRa-Series` directory
4. Wait for third-party dependency libraries to install
5. Open `platformio.ini`, under `default_envs` uncomment the board name you want to use
6. Uncomment one `src_dir = xxxx` line (only one active at a time)
7. Click **✓** at the bottom left to compile
8. Connect the board via USB-C, click **→** to upload
9. Click the plug symbol to open the serial monitor

### Arduino

1. Install [Arduino IDE](https://www.arduino.cc/en/software)
2. Install [Arduino ESP32](https://docs.espressif.com/projects/arduino-esp32/en/latest/)
3. Copy all folders in the `lib` directory to your Arduino libraries folder:
   - Windows: `C:\Users\{username}\Documents\Arduino`
   - macOS: `/Users/{username}/Documents/Arduino`
   - Linux: `/home/{username}/Arduino`
4. Open the example sketch (`.ino` file) from the `examples` directory
5. In **Tools** → **Board**, configure:

| Arduino IDE Setting | Value |
| :-----------------: | :---: |
| Board | **ESP32S3 Dev Module** |
| Port | Your port |
| USB CDC On Boot | Enable |
| CPU Frequency | 240MHZ(WiFi) |
| Core Debug Level | None |
| USB DFU On Boot | Disable |
| Erase All Flash Before Sketch Upload | Disable |
| Flash Mode | QIO 80Mhz |
| Flash Size | **16MB(128Mb)** |
| Arduino Runs On | Core1 |
| USB Firmware MSC On Boot | Disable |
| Partition Scheme | **16M Flash (3MB APP/9.9MB FATFS)** |
| PSRAM | **OPI PSRAM** |
| Upload Speed | 921600 |
| Programmer | **Esptool** |

6. In `utilities.h`, uncomment your board model (e.g., `T_BEAM_1W`) before compiling
7. Click **Upload**

### Development Platforms

<!-- Pending verification: list supported development platforms or mark them not applicable. -->


## Related Videos

- [Introducing the 1W version of T-Beam](https://www.youtube.com/watch?v=MM8kIs7dl1o)

## Key Features

- ESP32-S3FN8 dual-core LX7 @ 240 MHz, Wi-Fi 2.4 GHz + Bluetooth 5.0 LE
- SX1262 LoRa module, 830–945 MHz, max 32 dBm output power
- L76K GPS module with multi-constellation positioning support
- 1.3-inch SH1106 OLED display (128 × 64)
- AXP2101 power management, USB-C power, 7.4 V battery input
- 16 MB Flash + 8 MB OPI PSRAM + TF card expansion
- QWIIC / I²C expansion interface
- Onboard fan control (GPIO41)

## Specifications

| Feature | Specification |
| :------------------------------: | :------------------------------: |
| MCU | ESP32-S3FN8 @ Dual-core LX7, 240 MHz |
| Flash | 16 MB |
| PSRAM | 8 MB (OPI PSRAM) |
| Wi-Fi | 2.4 GHz 802.11 b/g/n |
| Bluetooth | Bluetooth 5.0 LE |
| LoRa Module | SX1262, 830–945 MHz, max 32 dBm |
| GPS Module | L76K, multi-constellation |
| Display | 1.3-inch SH1106 OLED, 128 × 64 |
| Power Management | AXP2101 |
| USB Input Voltage | 3.9 V – 6 V |
| Battery Voltage | 7.4 V (no charging support) |
| Storage Expansion | TF card slot |
| Dimensions | 133 × 43 × 27 mm |

## Pinout

<img src="/products/t-beam-series/t-beam-1w/index/image/t-beam-1w-pin.jpg" alt="T-Beam 1W pin diagram" width=100%>

### Pin Mapping

#### QWIIC (UART1)

| QWIIC    | TX     | RX     |
| :------: | :----: | :----: |
| ESP32-S3 | GPIO43 | GPIO44 |

Only UART1 TX and RX are marked available. The other signals connect to onboard peripherals.

#### OLED Display

| SH1106   | SDA   | SCL   |
| :------: | :---: | :---: |
| ESP32-S3 | GPIO8 | GPIO9 |

#### TF Card

| microSD  | MOSI   | MISO   | SCK    | CS     |
| :------: | :----: | :----: | :----: | :----: |
| ESP32-S3 | GPIO11 | GPIO12 | GPIO13 | GPIO10 |

#### GNSS

| L76K     | ESP TX | ESP RX | PPS   | WAKE   |
| :------: | :----: | :----: | :---: | :----: |
| ESP32-S3 | GPIO6  | GPIO5  | GPIO7 | GPIO16 |

#### LoRa

| SX1262   | MOSI   | MISO   | SCK    | RST   | DIO1  | CS     | LDO EN | CTRL   | BUSY   |
| :------: | :----: | :----: | :----: | :---: | :---: | :----: | :----: | :----: | :----: |
| ESP32-S3 | GPIO11 | GPIO12 | GPIO13 | GPIO3 | GPIO1 | GPIO15 | GPIO40 | GPIO21 | GPIO38 |

The TF card and SX1262 share the SPI bus. The V1.0 and V1.1 schematics and example code use **MISO = GPIO12 and SCK = GPIO13**. The diagram above swaps these two pins.

Drive LDO EN **high** to power the radio. Set CTRL **high** during reception and **low** during transmission or sleep to control the internal LNA.

#### Buttons

| Button   | BOOT  | User   |
| :------: | :---: | :----: |
| ESP32-S3 | GPIO0 | GPIO17 |

BOOT enters download mode and can also serve as a user button. RST resets the board. Hold PWR for 6 seconds to shut down.

#### Onboard LED

| LED      | User   |
| :------: | :----: |
| ESP32-S3 | GPIO18 |

The PPS LED flashes with the GPS pulse. The USB LED lights when USB is connected.

#### Temperature Measurement

| NTC      | ADC    |
| :------: | :----: |
| ESP32-S3 | GPIO14 |

#### Battery Measurement

| Battery  | ADC   |
| :------: | :---: |
| ESP32-S3 | GPIO4 |

The V1.0 and V1.1 schematics connect GPIO4 to the battery sensing circuit, and the example uses it as an ADC input. The diagram labels GPIO4 as AXP2101 IRQ. Check your board revision.

#### Fan

| Fan      | CTRL   |
| :------: | :----: |
| ESP32-S3 | GPIO41 |

## Dimensions

<!-- Pending verification. Add authoritative product information here. -->

## Package Contents

- 1 × T-Beam 1W
- 1 × 868 MHz antenna
- 2 × pins


![Packaging contents image 1](/products/t-beam-series/t-beam-1w/index/image/package-contents-1.jpg)

![Packaging contents image 2](/products/t-beam-series/t-beam-1w/index/image/package-contents-2.jpg)

<img src="/products/t-beam-series/t-beam-1w/index/image/t-beam-1w-dimensions.jpg" alt="T-Beam 1W dimensions" width="100%" />

## Schematic

* [T-Beam 1W V1.0 Schematic PDF](/products/t-beam-series/t-beam-1w/index/hardware/T-Beam_1W_V1.0.pdf)

## Datasheets

* [SX1262 Datasheet](/datasheet/DS_SX1261_SX1262.pdf)
* [AXP2101 Datasheet](/datasheet/AXP2101_Datasheet_V1.4_en.pdf)

## Software Development

* [LilyGo-LoRa-Series GitHub Repository](https://github.com/Xinyuan-LilyGO/LilyGo-LoRa-Series)

## FAQ

* **Q. USB device keeps flashing during upload?**
  A. Check that the correct board model is selected, and ensure the macro definition in `utilities.h` is enabled (e.g., `#define T_BEAM_1W`).

* **Q. LoRa transmission distance is very short?**
  A. Confirm antenna is connected, RF Switch is correctly switched, and output power is set reasonably.

* **Q. Board does not power on with battery?**
  A. Check battery voltage (should be ~7.4 V) and ensure discharge capability ≥ 2A to handle high-power transmission.

* **Q. GPS positioning slow or no signal?**
  A. Use in an outdoor open environment and check antenna connection.

## Changelog

| Version | Release Date | Update Description |
| :-----: | :----------: | :----------------: |
| T-Beam-1W V1.0 | 2024-06-15 | Initial Version |
| T-Beam-1W V1.1 | 2024-08-22 | Optimized power circuit, added fan control |

---




## Related Tests

### RF Parameters

| Band | Module | Frequency Range | Max Output Power | Modulation |
| :---: | :---: | :---: | :---: | :---: |
| 868 MHz | SX1262 (XY16P35) | 830–950 MHz | 32 dBm | LoRa / FSK / GMSK |
| 433 MHz | SX1262 (XY16P354) | 400–520 MHz | 32 dBm | LoRa / FSK / GMSK |

> **RF Precautions:** Always connect antenna before transmission. Recommended PA stabilization time > 800 µs. Switch RF Switch to TX channel before transmission, otherwise PA may be damaged.

### RF Block Diagram

<img src="/products/t-beam-series/t-beam-1w/index/image/xy16p35.jpg" alt="RF block diagram" width=100%>

### VCC = +5V, 400–520 MHz Output Power and Current

<img src="/products/t-beam-series/t-beam-1w/index/image/currneta.jpg" alt="400-520MHz output power chart" width=100%>

### VCC = +5V, 830–950 MHz Output Power and Current

<img src="/products/t-beam-series/t-beam-1w/index/image/currnetb.jpg" alt="830-950MHz output power chart" width=100%>
