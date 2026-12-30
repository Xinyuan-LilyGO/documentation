---
title: T-Echo
show_source: false
tags: nRF52840, LoRa, E-Paper, GPS, NFC, Low Power
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t-echo-lilygo" />
<SkuBadge sku="H505" />
<SkuBadge sku="K147" />
<SkuBadge sku="K148" />
<SkuBadge sku="K149" />
<SkuBadge sku="H506" />
<SkuBadge sku="K155" />
<SkuBadge sku="K161" />
<SkuBadge sku="K159" />
<SkuBadge sku="H507" />
<SkuBadge sku="K181" />
<SkuBadge sku="K185" />
<SkuBadge sku="K189" />
<SkuBadge sku="H511" />
<SkuBadge sku="K184" />
<SkuBadge sku="K188" />
<SkuBadge sku="K154" />
<SkuBadge sku="H512" />
<SkuBadge sku="K183" />
<SkuBadge sku="K187" />
<SkuBadge sku="K152" />
<SkuBadge sku="H513" />
<SkuBadge sku="K182" />
<SkuBadge sku="K186" />
<SkuBadge sku="K190" />
<SkuBadge sku="K259-03" />
<SkuBadge sku="K259-02" />
<SkuBadge sku="K259" />
<SkuBadge sku="K259-01" />
<SkuBadge sku="K258-03" />
<SkuBadge sku="K258-02" />
<SkuBadge sku="K258" />
<SkuBadge sku="K258-01" />
<SkuBadge sku="USK147" />
<SkuBadge sku="K148US" />
<SkuBadge sku="USK149" />
<SkuBadge sku="H511US" />
<SkuBadge sku="N148US" />
<SkuBadge sku="N150US" />
<SkuBadge sku="DEK155" />
<SkuBadge sku="DEK161" />
<SkuBadge sku="DEK159" />
<SkuBadge sku="K149CA" />
<ImageGallery :columns="3" :images="[
  { src: '/products/t-echo-series/t-echo/index/image/t-echo1.jpg', alt: 'T-Echo front view' },
  { src: '/products/t-echo-series/t-echo/index/image/t-echo2.jpg', alt: 'T-Echo physical image' },
  { src: '/products/t-echo-series/t-echo/index/image/t-echo-info-en.jpg', alt: 'T-Echo component overview' }
]" />

## Overview

T-Echo is a multi-functional LoRa communication device based on the nRF52840 chip, integrating an E-Paper screen, GPS positioning, NFC functionality, and multiple sensors. The device supports Arduino and nRF5-SDK development environments, making it an ideal platform for developing LoRa communication, IoT nodes, and low-power applications.

T-Echo is compatible with multiple open-source firmware projects, including SoftRF and Meshtastic, and can be used to build decentralized communication networks. The device features low-power design and supports various power-saving modes, making it suitable for outdoor communication, environmental monitoring, and other application scenarios.

## Quick Start

> See the same-directory [Quick Start Guide](quick-start.md) for detailed steps.

<ProductFirmwareFlasher />

### Example Applications

| Example | PlatformIO/Arduino | nRF5-SDK | Description |
| :-----: | :----------------: | :------: | :---------: |
| [T-Echo Examples](https://github.com/Xinyuan-LilyGO/T-Echo/tree/main/examples) | ✓ | ✓ | Official example programs |
| [SoftRF](https://github.com/lyusupov/SoftRF/wiki/Badge-Edition) | ✓ | | Aircraft collision avoidance firmware |
| [Meshtastic](https://github.com/meshtastic/Meshtastic-device/tree/v1.2.42.2759c8d) | ✓ | | LoRa mesh communication firmware |

### PlatformIO

1. Install [Visual Studio Code](https://code.visualstudio.com/) and [Python](https://www.python.org/)
2. Search for and install the **PlatformIO IDE** extension in VS Code
3. After restarting VS Code, click **File** → **Open Folder** → select the LilyGO-T-ECHO folder
4. Click the **✓** at the bottom to compile, **→** to upload

### Arduino

<!-- Pending verification: add the Arduino configuration or mark this platform not applicable. -->

### Development Platforms

1. [Arduino IDE](https://www.arduino.cc/en/software) — Supports Adafruit nRF52
2. [PlatformIO](https://platformio.org/) — Cross-platform development
3. [nRF5-SDK](https://www.nordicsemi.com/Products/Development-software/nrf5-sdk/download) — Nordic official SDK

### Arduino IDE

1. Download [Arduino IDE](https://www.arduino.cc/en/software)
2. Open Preferences, add `https://www.adafruit.com/package_adafruit_index.json` to the Board Manager URL list
3. Open the Board Manager, wait for the index to update, select **Adafruit nRF52 by Adafruit** and click Install
4. After installation is complete, select **Nordic nRF52840 (PCA10056)** from the board list
5. Copy all folders in the `lib` directory to the Arduino library folder
6. Open the sketch, select the correct port, then click Upload

> When using USB to download firmware, double-click the reset button to enter DFU mode.

### nRF5-SDK

1. Download [nRF5-SDK](https://www.nordicsemi.com/Products/Development-software/nrf5-sdk/download)
2. Use nRF5-SDK for programming, supporting advanced features like NFC

> **Note:** NFC functionality is not supported in Adafruit_nRF52_Arduino. Use nRF5-SDK for NFC-related development.


## Related Videos

- [How to assemble the optional T-Echo battery pack](https://www.youtube.com/watch?v=6KkTvHnoo_0)
- [How to replace the T-Echo enclosure](https://www.youtube.com/watch?v=vcFyTp8kk_c)
- [Getting started with LoRa, Bluetooth and GPS on T-Echo](https://www.youtube.com/watch?v=Whs9BMJpvaM)
- [How to install Meshtastic on T-Echo](https://www.youtube.com/watch?v=mhN_YwUloM0)

## Key Features

- nRF52840 ARM Cortex-M4 MCU with Bluetooth 5.0
- SX1262 LoRa module, supports multiple frequency bands, output power −17 to 22 dBm
- E-Paper display with ultra-low power consumption
- GPS module for global positioning
- NFC (Near Field Communication) support
- Compatible with SoftRF and Meshtastic open-source firmware
- Multiple power-saving modes, suitable for battery-powered outdoor use

## Specifications

| Feature | Specification |
| :------------------------------: | :------------------------------: |
| MCU | nRF52840 @ ARM Cortex-M4 |
| Flash | MX25R1635FZUIL0 or ZD25WQ16B (selected based on supply conditions) |
| Wireless (BLE) | Bluetooth 5.0 |
| LoRa | SX1262, multiple frequency bands, −17 to 22 dBm |
| Display | E-Paper, low power |
| GPS | Supported |
| NFC | Supported |


## Pinout

<img src="/products/t-echo-series/t-echo/index/image/t-echo_mesh.jpg" alt="T-Echo pinout" width=100%>

### Pin Mapping

#### I2C (Optional BME280)

| BME280   | SDA   | SCL   |
| :------: | :---: | :---: |
| nRF52840 | P0.26 | P0.27 |

#### LoRa

| SX1262   | MISO  | MOSI  | SCLK  | CS    | RST   | DIO1  | DIO3  | BUSY  |
| :------: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| nRF52840 | P0.23 | P0.22 | P0.19 | P0.24 | P0.25 | P0.20 | P0.21 | P0.17 |

#### GPS

| GPS      | TX    | RX    | Wake  | Reset | PPS   |
| :------: | :---: | :---: | :---: | :---: | :---: |
| nRF52840 | P1.08 | P1.09 | P1.02 | P1.05 | P1.04 |

#### 1.54-inch E-Paper Display

| E-Paper  | MISO  | MOSI  | SCLK  | CS    | DC    | RST   | BUSY  | BL    |
| :------: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| nRF52840 | P1.06 | P0.29 | P0.31 | P0.30 | P0.28 | P0.02 | P0.03 | P1.11 |

#### Flash

| Flash    | CS    | MISO  | MOSI  | SCK   |
| :------: | :---: | :---: | :---: | :---: |
| nRF52840 | P1.15 | P1.13 | P1.12 | P1.14 |

#### LED

| LED      | Red   | Green | Blue  |
| :------: | :---: | :---: | :---: |
| nRF52840 | P1.03 | P1.01 | P0.14 |

#### RTC

| RTC      | INT   |
| :------: | :---: |
| nRF52840 | P0.16 |

#### Battery Measurement

| Battery  | ADC   |
| :------: | :---: |
| nRF52840 | P0.04 |

#### Power

| Power    | EN    |
| :------: | :---: |
| nRF52840 | P0.12 |

#### Touch Button

| Touch    | KEY   |
| :------: | :---: |
| nRF52840 | P0.11 |

#### Buttons

| Button   | Button1 / RST | Button2 |
| :------: | :-----------: | :-----: |
| nRF52840 |               | P1.10   |

Button1 (RST) has no GPIO number in the diagram. The blank cell does not mean NC. P1.05 resets the GPS module.

## Dimensions

<!-- Pending verification. Add authoritative product information here. -->

## Package Contents


> **Pending verification:** No package list is recorded in this repository snapshot.

## Schematic

* [T-Echo Schematic](/products/t-echo-series/t-echo/index/hardware/T-Echo_Schematic.pdf)

## Datasheets

<!-- Pending verification. Add authoritative product information here. -->

## Software Development

* [T-Echo GitHub Repository](https://github.com/Xinyuan-LilyGO/T-Echo)
* [SoftRF — Badge Edition](https://github.com/lyusupov/SoftRF/wiki/Badge-Edition)
* [Meshtastic Firmware](https://github.com/meshtastic/Meshtastic-device)

### Dependent Libraries

- [`arduino-lmic`](https://github.com/mcci-catena/arduino-lmic)
- `AceButton`
- `Adafruit_BME280_Library`
- `Adafruit_BusIO`
- `Adafruit_EPD`
- `Adafruit-GFX-Library`
- `Button2`
- `GxEPD`
- `PCF8563_Library`
- `RadioLib`
- `SerialFlash_ID539`
- `SoftSPI`
- `TinyGPSPlus`

## FAQ

* **Q. FLASH model varies between boards?**
  A. FLASH will be selected as MX25R1635FZUIL0 or ZD25WQ16B based on supply conditions. Pay attention to the distinction during use.

* **Q. NFC is not working with Arduino?**
  A. NFC functionality is not supported in Adafruit_nRF52_Arduino. Please use [nRF5-SDK](https://www.nordicsemi.com/Products/Development-software/nrf5-sdk/download) for NFC programming.

* **Q. How to enter DFU (download) mode?**
  A. Double-click the reset button to enter DFU mode when using USB to download firmware.

* **Q. LoRa output power configuration?**
  A. After setting LoRa output power, current limit configuration is required:

```cpp
// Set output power to 22 dBm (range: -17 to 22 dBm)
radio.setOutputPower(22);

// Set over-current protection limit to 80 mA (range: 45–240 mA)
// Setting to 0 disables over-current protection
radio.setCurrentLimit(80);
```

* **Q. What open-source firmware is compatible with T-Echo?**
  A. T-Echo supports [SoftRF](https://github.com/lyusupov/SoftRF/wiki/Badge-Edition) (aircraft collision avoidance) and [Meshtastic](https://github.com/meshtastic/Meshtastic-device) (LoRa mesh communication).

## Changelog

| Version | Release Date | Update Description |
| :-----: | :----------: | :----------------: |
| T-Echo V1.0 | — | Initial release |


## Electrical Parameters

| Feature | Details |
| :-- | :-- |
| USB-C Input Voltage | 4.8 V - 5.5 V |
| Charge Current | 500 mA (fixed) |
| Battery Voltage | 3.7 V |
| Battery Capacity | 850 mAh / 2400 mAh |
| Battery Connector | MX 1.25 mm |
| Charge Temperature | 0 - 60°C |

> When USB is connected, the battery starts charging and ADC battery-voltage readings may be inaccurate. A USB-A to USB-C cable is required for power supply; some USB-C to USB-C supplies may refuse to power the device.
