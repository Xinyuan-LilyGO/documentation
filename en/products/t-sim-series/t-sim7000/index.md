---
title: T-SIM7000G
show_source: false
tags: ESP32, SIM7000G, NB-IoT, LTE-M, GPRS, GPS, IoT, Cellular
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t-sim7000g" />
<SkuBadge sku="Q141" />

<ImageGallery :columns="3" :images="[
  { src: '/products/t-sim-series/t-sim7000/index/image/t-sim7000-1.jpg', alt: 'T-SIM7000G front view' },
  { src: '/products/t-sim-series/t-sim7000/index/image/t-sim7000-2.jpg', alt: 'T-SIM7000G back view' },
]" />

## Overview

LILYGO T-SIM7000G integrates the **ESP32** microcontroller with the **SIMCom SIM7000G** multi-band LTE Cat-M/NB-IoT/GPRS module plus an integrated **GNSS** receiver. Powered by the **ESP32-WROVER-B** (dual-core Xtensa LX6, 240 MHz, 4 MB Flash, 8 MB PSRAM) with Wi-Fi and Bluetooth 4.2, it supports global LTE Cat-M1 (eMTC) and NB-IoT (NB1/NB2) bands plus a GPRS fallback. The SIM7000G's integrated GPS/GLONASS/BeiDou/Galileo GNSS makes this a complete cellular + GPS solution for asset tracking, remote environmental monitoring, predictive maintenance, and smart agriculture applications. Connects via Micro USB and supports a 3.7 V LiPo battery.

## Quick Start

> See the same-directory [Quick Start Guide](quick-start.md) for detailed steps.

<ProductFirmwareFlasher product-id="t-sim7000g" />

### Example Applications

| Example | PlatformIO/Arduino | ESP-IDF | Description |
| :-----: | :----------------: | :-----: | :---------: |
| [LilyGO-T-SIM7000G](https://github.com/Xinyuan-LilyGO/LilyGO-T-SIM7000G) | ✓ | | NB-IoT, MQTT, HTTP, GPS examples |

### PlatformIO

1. Install [Visual Studio Code](https://code.visualstudio.com/) and [Python](https://www.python.org/)
2. Search for and install the **PlatformIO IDE** extension in VS Code
3. Open the `LilyGO-T-SIM7000G` project folder
4. Open `platformio.ini` and select your example
5. Click **✓** to compile, connect via Micro USB, click **→** to upload

### Arduino

1. Install [Arduino IDE](https://www.arduino.cc/en/software)
2. Install [Arduino ESP32](https://docs.espressif.com/projects/arduino-esp32/en/latest/)
3. In **Tools** → **Board**, configure:

| Arduino IDE Setting | Value |
| :-----------------: | :---: |
| Board | **ESP32 Wrover Module** |
| CPU Frequency | 240 MHz (WiFi) |
| Flash Size | **4MB (32Mb)** |
| Partition Scheme | **Huge APP (3MB No OTA/1MB SPIFFS)** |
| PSRAM | **Enabled** |
| Upload Speed | 921600 |

4. Click **Upload**

### Development Platforms

1. [Arduino IDE](https://www.arduino.cc/en/software)
2. [PlatformIO](https://platformio.org/)


## Related Videos

- [How to test network registration on T-SIM7000G](https://www.youtube.com/watch?v=XlEUWIxdaNU)

## Key Features

- ESP32-WROVER-B dual-core Xtensa LX6 @ 240 MHz, Wi-Fi + Bluetooth 4.2
- SIMCom SIM7000G: global LTE Cat-M1, NB-IoT, GPRS
- Integrated GNSS: GPS, GLONASS, BeiDou, Galileo
- Nano SIM card slot
- Micro USB for programming and power
- 3.7 V Li-Po battery connector and charging circuit
- Cellular + GPS antenna connectors (IPEX/U.FL)
- 4 MB Flash, 8 MB PSRAM

## Specifications

| Parameter | Value |
| --- | --- |
| SOC | ESP32-WROVER-B (Xtensa dual-core LX6, 240 MHz) |
| Flash | 4 MB |
| PSRAM | 8 MB |
| Wireless | Wi-Fi 802.11 b/g/n, Bluetooth 4.2 |
| Cellular | SIM7000G — LTE Cat-M1, NB-IoT, GPRS (global multi-band) |
| GNSS | GPS, GLONASS, BeiDou, Galileo |
| SIM | Nano SIM |
| USB | Micro USB |
| Battery | 3.7 V Li-Po connector with charging |
| Antenna | LTE IPEX + GPS IPEX |

## Pinout

<img src="/products/t-sim-series/t-sim7000/index/image/t-sim7000-pinout.jpg" alt="T-SIM7000G-S3 Standard pinout (ESP32-S3)" width=100%>

### Pin Mapping

The image shows the **T-SIM7000G-S3 Standard**. The tables apply to the **ESP32-WROVER-B** version described on this page. The two versions use different pins.

#### Cellular Modem

| SIM7000G | TX     | RX     | PWRKEY | DTR    |
| :------: | :----: | :----: | :----: | :----: |
| ESP32    | GPIO27 | GPIO26 | GPIO4  | GPIO25 |

TX and RX are shown from the ESP32 side. Use an AT command to reset the module. There is no dedicated host GPIO for RESET.

#### I2C

| I2C   | SDA    | SCL    |
| :---: | :----: | :----: |
| ESP32 | GPIO21 | GPIO22 |

#### TF Card

| TF    | SCK    | MISO  | MOSI   | CS     |
| :---: | :----: | :---: | :----: | :----: |
| ESP32 | GPIO14 | GPIO2 | GPIO15 | GPIO13 |

#### Onboard LED

| LED   | LED    |
| :---: | :----: |
| ESP32 | GPIO12 |

#### Voltage Monitoring

| ADC   | Battery | Solar  |
| :---: | :-----: | :----: |
| ESP32 | GPIO35  | GPIO36 |

## Dimensions

<!-- PCB and enclosure dimension diagrams. -->

## Package Contents


> **Pending verification:** No package list is recorded in this repository snapshot.

## Schematic

- [T-SIM7000G (2019-12-27) Schematic](/products/t-sim-series/t-sim7000/index/hardware/SIM7000G_20191227.pdf)
- [T-SIM7000G (2020-04-15) Schematic](/products/t-sim-series/t-sim7000/index/hardware/SIM7000G_20200415.pdf)

## Datasheets

- [ESP32 Datasheet](/datasheet/esp32_datasheet_en.pdf)
- [SIM7000G Hardware Design](/datasheet/SIM7000_Hardware_Design_V1.05.pdf)

## Software Development

- [LilyGO-T-SIM7000G GitHub Repository](https://github.com/Xinyuan-LilyGO/LilyGO-T-SIM7000G)

### Dependent Libraries

- [TinyGSM](https://github.com/vshymanskyy/TinyGSM)
- [TinyGPSPlus](https://github.com/mikalhart/TinyGPSPlus)
- [PubSubClient](https://github.com/knolleary/pubsubclient)
- [ArduinoHttpClient](https://github.com/arduino-libraries/ArduinoHttpClient)

## FAQ

* **Q. What cellular networks does the SIM7000G support?**
  A. The SIM7000G supports LTE Cat-M1 (eMTC) and NB-IoT globally across multiple frequency bands (B1, B2, B3, B4, B5, B8, B12, B13, B18, B19, B20, B26, B28, B85) plus GPRS/EDGE as fallback. Check carrier support in your region.

* **Q. How do I power on the SIM7000G module?**
  A. Pull GPIO4 (PWR KEY) LOW for at least 1 second, then release. You can also use `modem.powerOn()` if using the TinyGSM library.

* **Q. What antennas do I need?**
  A. You need both a cellular LTE antenna (connected to the LTE IPEX connector) and a GPS antenna (connected to the GPS IPEX connector). The module has separate connectors for each.

## Changelog

| Version | Date | Notes |
| --- | --- | --- |
| V1.0 | | Initial release |
