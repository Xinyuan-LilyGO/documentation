---
title: T-PCIE
show_source: false
tags: ESP32, PCIe, Cellular, 4G, LTE, AXP2101, IoT, Modem
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/a-t-pcie" />
<SkuBadge sku="Q415" />

<ImageGallery :columns="3" :images="[
  { src: '/products/t-sim-series/t-pcie/index/image/t-pcie-1.jpg', alt: 'T-PCIE front view' },
  { src: '/products/t-sim-series/t-pcie/index/image/t-pcie-2.jpg', alt: 'T-PCIE back view' },
  { src: '/products/t-sim-series/t-pcie/index/image/t-pcie-3.jpg', alt: 'T-PCIE dimensions' },
]" />

## Overview

LILYGO T-PCIE is an ESP32-based cellular development board featuring a **Mini PCIe (mPCIe) socket** for interchangeable cellular modem modules. Powered by the **ESP32-WROVER-E** (dual-core Xtensa LX6, 240 MHz, 4 MB / 16 MB Flash, 8 MB PSRAM) with Wi-Fi and Bluetooth 4.2. Compatible modem modules include **SIM7000G** (NB-IoT/Cat-M), **SIM7600X** (LTE Cat-4), **A7608X**, **SIM7670G**, and **SIM7080G**. The **AXP2101 PMU** manages power for both the ESP32 and the modem. Suitable for cellular IoT gateways, remote monitoring nodes, and portable LTE/NB-IoT data devices.

## Quick Start

> See the same-directory [Quick Start Guide](quick-start.md) for detailed steps.

<ProductFirmwareFlasher product-id="a-t-pcie" />

### Example Applications

| Example | PlatformIO/Arduino | ESP-IDF | Description |
| :-----: | :----------------: | :-----: | :---------: |
| [LilyGo-Modem-Series](https://github.com/Xinyuan-LilyGO/LilyGo-Modem-Series) | ✓ | | Cellular AT commands, MQTT, HTTP examples |

### PlatformIO

1. Install the **CH9102 USB bridge** driver ([Windows](https://www.wch-ic.com/downloads/CH343SER_ZIP.html) / [Mac OS](https://www.wch-ic.com/downloads/CH34XSER_MAC_ZIP.html))
2. Install [Visual Studio Code](https://code.visualstudio.com/) and [Python](https://www.python.org/)
3. Search for and install the **PlatformIO IDE** extension in VS Code, then restart
4. Open the `LilyGo-Modem-Series` project folder
5. Open `platformio.ini`, uncomment the `default_envs = T-PCIE-XXXX` line matching your modem
6. Uncomment one `src_dir = examples/xxx` line for the example you want to run
7. Click **✓** to compile, connect via USB-C, click **→** to upload

### Arduino

1. Install the **CH9102 USB bridge** driver ([Windows](https://www.wch-ic.com/downloads/CH343SER_ZIP.html) / [Mac OS](https://www.wch-ic.com/downloads/CH34XSER_MAC_ZIP.html))
2. Install [Arduino IDE](https://www.arduino.cc/en/software) and [Arduino ESP32](https://docs.espressif.com/projects/arduino-esp32/en/latest/)
3. Copy all folders from the project `lib/` directory into your Arduino `libraries/` folder
4. Configure **Tools** → **Board**:

| Arduino IDE Setting | Value |
| :-----------------: | :---: |
| Board | **ESP32 Dev Module** |
| CPU Frequency | 240 MHz (WiFi/BT) |
| Flash Frequency | 80 MHz |
| Flash Mode | QIO |
| Flash Size | **4MB (32Mb)** |
| Partition Scheme | **Huge APP (3MB No OTA/1MB SPIFFS)** |
| PSRAM | **Enable** |
| Upload Speed | 921600 |

6. Click **Upload**

> **Note:** Do not update libraries when prompted in Arduino IDE — updated versions may break compatibility or overwrite default configurations (e.g. TinyGSM).

### Development Platforms

1. [PlatformIO](https://platformio.org/)
2. [Arduino IDE](https://www.arduino.cc/en/software)
3. [ESP-IDF](https://www.espressif.com/en/products/sdks/esp-idf)


## Related Videos

<!-- Pending verification. Add authoritative product information here. -->

## Key Features

- ESP32-WROVER-E dual-core Xtensa LX6 @ 240 MHz, Wi-Fi 2.4 GHz + Bluetooth 4.2
- Mini PCIe (mPCIe) socket — swap modem modules without rework
- Compatible with SIM7000G, SIM7600X, A7608X, SIM7670G, SIM7080G
- AXP2101 PMU for ESP32 and modem power management
- Nano SIM card slot
- USB-C for programming and power
- 4 MB or 16 MB Flash, 8 MB PSRAM
- 18650 battery holder + solar charging

## Specifications

| Parameter | Value |
| :-------: | :---: |
| SOC | ESP32-WROVER-E, dual-core LX6 @ 240 MHz |
| Flash | 4 MB or 16 MB (Quad-SPI) |
| PSRAM | 8 MB (Quad-SPI) |
| Wi-Fi | 2.4 GHz 802.11 b/g/n |
| Bluetooth | 4.2 |
| Cellular | Via mPCIe module (SIM7000G / SIM7600X / A7608X / SIM7670G / SIM7080G) |
| PMU | AXP2101 |
| SIM | Nano SIM |
| USB | 1 × USB-C |
| Battery | 18650 holder + JST solar input |


## Pinout

<!-- Pending verification: add the authoritative pin diagram. -->

### Pin Mapping

#### mPCIe Modem

| mPCIe | DC Boost EN | TX     | RX     | PWRKEY | DTR    | RING   |
| :---: | :---------: | :----: | :----: | :----: | :----: | :----: |
| ESP32 | GPIO25      | GPIO27 | GPIO26 | GPIO4  | GPIO32 | GPIO33 |

Drive **GPIO25 high** to power the modem. Leave the GPIO4, GPIO25, GPIO32 and GPIO33 header positions unwired. These pins are reserved for the modem.

#### Onboard LED

| LED   | LED    |
| :---: | :----: |
| ESP32 | GPIO12 |

#### Power Management

| AXP2101 | IRQ    | SDA    | SCL    |
| :-----: | :----: | :----: | :----: |
| ESP32   | GPIO35 | GPIO21 | GPIO22 |

Only SDA and SCL are marked as available. External I2C devices must share these fixed pins with the AXP2101. GPIO35 is input-only.

## Dimensions

<!-- Pending verification. Add authoritative product information here. -->

## Package Contents


![Packaging contents image 1](/products/t-sim-series/t-pcie/index/image/package-contents-1.jpg)

![Packaging contents image 2](/products/t-sim-series/t-pcie/index/image/package-contents-2.jpg)

![Packaging contents image 3](/products/t-sim-series/t-pcie/index/image/package-contents-3.jpg)


## Schematic

* [T-PCIE V1.2 Schematic](/products/t-sim-series/t-pcie/index/hardware/T-PCIE-V1.2.pdf)

## Datasheets

* [ESP32 Datasheet](/datasheet/esp32_datasheet_en.pdf)
* [AXP2101 Datasheet](/datasheet/AXP2101_Datasheet_V1.4_en.pdf)

## Software Development

* [LilyGo-Modem-Series GitHub Repository](https://github.com/Xinyuan-LilyGO/LilyGo-Modem-Series)

### Modem Module Pages

* [T-PCIE SIM7600E](sim7600e/index.md)

### Dependent Libraries

* [TinyGSM](https://github.com/vshymanskyy/TinyGSM)
* [XPowersLib](https://github.com/lewisxhe/XPowersLib)
* [PubSubClient](https://github.com/knolleary/pubsubclient)

## FAQ

* **Q. Cannot upload sketch.**
  A. Short GND and GPIO0, press RST, release RST, disconnect GPIO0 from GND, then upload. Alternatively hold BOOT and press RST.

* **Q. SIM card not detected.**
  A. Insert the SIM card before powering on. Hot-inserting may cause detection failure.

* **Q. Which cellular modules are compatible?**
  A. Tested with SIM7000G, SIM7600X, A7608X, SIM7670G, and SIM7080G in standard mPCIe form factor.

* **Q. Does the mPCIe slot carry PCIe signals?**
  A. No — the mPCIe connector uses UART signals routed to the ESP32. This is the standard approach for cellular modem integration.

* **Q. Cannot put the modem into sleep mode.**
  A. The T-PCIE series requires removing the VBUS inductor/resistor on the board to enable modem sleep mode.

* **Q. The board resets when switching between USB and battery.**
  A. Expected behavior — no seamless power switching. Cannot be changed in software.

## Changelog

| Version | Date | Notes |
| :-----: | :--: | :---- |
| V1.2 | — | Current version |


## Modem Module Compatibility

| Modem | Standard | Notes |
| :---: | :------: | :---- |
| SIM7000G | NB-IoT / LTE Cat-M / GPRS | GPS included |
| SIM7600X | LTE Cat-4 | Multiple regional variants |
| A7608X | LTE Cat-4 / Cat-1 | Multiple regional variants |
| SIM7670G | LTE Cat-1 | Multiple regional variants |
| SIM7080G | NB-IoT / Cat-M | GPS included |



## DIP Switch

| Name | GPIO | ON | OFF |
| :--: | :--: | :- | :-- |
| Pin 1 | 27 | Connect Modem TX to ESP | Disconnect |
| Pin 2 | 26 | Connect Modem RX to ESP | Disconnect |
| Pin 3 | NC | No connect | No connect |
| Pin 4 | PWRKEY | Modem power controlled by ESP | Auto power-on at startup |

**ESP programming mode** — Pin 1 & 2 ON, Pin 4 OFF: modem UART routed to ESP32, ESP controls modem power.

**USB Modem mode** — Pin 1 & 2 OFF, Pin 4 ON: modem connected directly to USB for firmware update or dial-up internet.


## Electrical Parameters

| Parameter | Value |
| :-------: | :---: |
| USB-C Input Voltage | 5 V |
| USB-C Charge Max Current | 1000 mA |
| Battery Voltage | 3.7 V |

> The charging current can be configured via the AXP2101 PMU, up to 1 A.



## Button Description

| Button | Function |
| :----: | :------- |
| EN (near USB-C) | Reset the device |
| PWR | Hold 1 s to power on; hold 6 s to power off |



## Antenna

| Connector | Function |
| :-------: | :------- |
| SIM / MAIN | LTE main antenna |
| GPS / GNSS | Active GPS antenna |



## LED Description

| LED | Color | Location |
| :-: | :---: | :------- |
| Modem Status | Red | On the modem module |
| Modem Network | Red | On the modem module |
| Charge | Blue | Near board LED |

> Modem Status and Network LEDs cannot be turned off in software.
