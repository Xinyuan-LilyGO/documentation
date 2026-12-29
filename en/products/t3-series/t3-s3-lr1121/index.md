---
title: T3-S3 LR1121
show_source: false
tags: ESP32-S3, LR1121, LoRa, Dual-Band, OLED, IoT
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t3-s3-lr1121" />
<SkuBadge sku="H750" />
<ImageGallery :columns="3" :images="[
  { src: '/products/t3-series/t3-s3-lr1121/index/image/t3-s3-lr1121-1.jpg', alt: 'T3-S3 LR1121 front view' },
  { src: '/products/t3-series/t3-s3-lr1121/index/image/t3-s3-lr1121-2.jpg', alt: 'T3-S3 LR1121 physical image' },
  { src: '/products/t3-series/t3-s3-lr1121/index/image/t3-s3-lr1121-3.jpg', alt: 'T3-S3 LR1121 pin diagram' }
]" />

## Overview

LILYGO T3-S3 LR1121 is a highly integrated IoT development board based on **ESP32-S3FH4R2**, supporting **dual-band LoRa** communication at 2.4 GHz and 830–945 MHz via the **LR1121** chip, covering long-distance transmission requirements (10 km+) and compatible with spectrum regulations worldwide. The onboard **1.3-inch I2C OLED** displays data in real-time; a **PCF85063ATL RTC** provides timekeeping; and a TF card slot enables storage expansion. Combined with Wi-Fi/Bluetooth 5.0, it enables multi-protocol interconnection. Suitable for smart agriculture monitoring, industrial equipment management, emergency communication networks, and smart home gateways.

## Quick Start

> See the same-directory [Quick Start Guide](quick-start.md) for detailed steps.


### Example Applications

| Example | PlatformIO/Arduino | ESP-IDF | Description |
| :-----: | :----------------: | :-----: | :---------: |
| [LilyGo-LoRa-Series](https://github.com/Xinyuan-LilyGO/LilyGo-LoRa-Series) | ✓ | | LR1121 Dual-band, OLED, RTC, SD Card examples |

### PlatformIO

1. Install [Visual Studio Code](https://code.visualstudio.com/) and [Python](https://www.python.org/)
2. Search for and install the **PlatformIO IDE** extension in VS Code
3. After restarting VS Code, click **File** → **Open Folder** → select the `LilyGo-LoRa-Series` directory
4. Wait for dependency libraries to install
5. Open `platformio.ini`, under `default_envs` uncomment your board name
6. Uncomment one `src_dir = xxxx` line (only one active at a time)
7. Click **✓** to compile, connect via USB-C, click **→** to upload

### Arduino

1. Install [Arduino IDE](https://www.arduino.cc/en/software)
2. Install [Arduino ESP32](https://docs.espressif.com/projects/arduino-esp32/en/latest/)
3. Copy all folders from the `lib` directory to your Arduino libraries folder:
   - Windows: `C:\Users\{Username}\Documents\Arduino`
   - macOS: `/Users/{Username}/Documents/Arduino`
   - Linux: `/home/{Username}/Arduino`
4. Open the example `.ino` file from the `examples` directory
5. In **Tools** → **Board**, configure:

| Arduino IDE Setting | Value |
| :-----------------: | :---: |
| Board | **LilyGo T3-S3** |
| Port | Your port |
| USB CDC On Boot | Enable |
| CPU Frequency | 240 MHz (WiFi) |
| Core Debug Level | None |
| USB DFU On Boot | Disable |
| Erase All Flash Before Sketch Upload | Disable |
| Events Run On | Core1 |
| Arduino Runs On | Core1 |
| USB Firmware MSC On Boot | Disable |
| Partition Scheme | **Default 4MB with spiffs (1.2MB APP/1.5MB SPIFFS)** |
| PSRAM | **QSPI PSRAM** |
| Board Revision | **Radio-LR1121** |
| Upload Mode | **UART0/Hardware CDC** |
| Upload Speed | 921600 |
| USB Mode | **CDC and JTAG** |
| Programmer | **Esptool** |

6. Click **Upload**

> If upload fails: hold **BOOT**, press **RST**, release RST, then click Upload.

### Development Platforms

1. [MicroPython](https://micropython.org/)
2. [Arduino IDE](https://www.arduino.cc/en/software)
3. [PlatformIO](https://platformio.org/)
4. [Visual Studio Code](https://code.visualstudio.com/)


## Related Videos

<!-- Pending verification. Add authoritative product information here. -->

## Key Features

- ESP32-S3FH4R2 dual-core LX7 @ 240 MHz, Wi-Fi + Bluetooth 5.0
- LR1121 dual-band LoRa: 830–945 MHz + 2.4 GHz (up to 10 km+)
- 1.3-inch I2C OLED display
- PCF85063ATL Real-time Clock (I2C)
- 4 MB Flash + 2 MB QSPI PSRAM + TF card slot
- USB-C power (5 V / 500 mA) + 1.25 mm battery interface
- 2 × QWIIC interfaces, 2.54mm 2×20 GPIO expansion

## Specifications

| Feature | Specification |
| :------------------------------: | :------------------------------: |
| MCU | ESP32-S3FH4R2 @ Dual-core LX7, 240 MHz |
| Flash | 4 MB |
| PSRAM | 2 MB (QSPI) |
| Wi-Fi | 2.4 GHz 802.11 b/g/n |
| Bluetooth | Bluetooth 5.0 |
| LoRa | LR1121, 400–520 MHz / 830–945 MHz / 2400–2500 MHz |
| Display | 1.3-inch OLED, I2C |
| RTC | PCF85063ATL (I2C) |
| Storage | TF card slot |
| USB | 1 × Type-C |
| Battery | 1.25 mm connector, 3.7 V |
| Expansion | 2 × QWIIC, 2.54mm 2×20 GPIO |
| Power Input | 5 V / 500 mA |
| Mounting Holes | 2 × M2 |
| Dimensions | 66 × 27 × 15 mm |

## Pinout

<img src="/products/t3-series/t3-s3-lr1121/index/image/t3-s3-lr1121-3.jpg" alt="T3-S3 LR1121 pin diagram" width=100%>

### Pin Mapping

#### OLED Display

| SSD1306  | SDA    | SCL    |
| :------: | :----: | :----: |
| ESP32-S3 | GPIO18 | GPIO17 |

#### TF Card

| TF       | CS     | MOSI   | MISO  | SCK    |
| :------: | :----: | :----: | :---: | :----: |
| ESP32-S3 | GPIO13 | GPIO11 | GPIO2 | GPIO14 |

#### QWIIC (UART)

| QWIIC    | TX     | RX     |
| :------: | :----: | :----: |
| ESP32-S3 | GPIO43 | GPIO44 |

The second QWIIC connector exposes GPIO10 and GPIO21. Both connectors provide 3V3 and GND.

#### LoRa

| LR1121   | SCK   | MISO  | MOSI  | RST   | DIO9   | BUSY   | CS    |
| :------: | :---: | :---: | :---: | :---: | :----: | :----: | :---: |
| ESP32-S3 | GPIO5 | GPIO3 | GPIO6 | GPIO8 | GPIO36 | GPIO34 | GPIO7 |

#### Button

| Button   | BOOT  |
| :------: | :---: |
| ESP32-S3 | GPIO0 |

#### Battery Measurement

| Battery  | ADC   |
| :------: | :---: |
| ESP32-S3 | GPIO1 |

#### Onboard LED

| LED      | LED    |
| :------: | :----: |
| ESP32-S3 | GPIO37 |

## Dimensions

<!-- Pending verification. Add authoritative product information here. -->

## Package Contents


> **Pending verification:** No package list is recorded in this repository snapshot.

<img src="/products/t3-series/t3-s3-lr1121/index/image/t3-s3-lr1121-dimensions.jpg" alt="T3-S3 LR1121 dimensions" width="100%" />

## Schematic

* [T3-S3-LR1121 V1.3 Schematic](/products/t3-series/t3-s3-v1.3/index/hardware/T3_S3_V1.3.pdf)

## Datasheets

* [LR1121 Datasheet](/datasheet/LR1121_V2_1_data_sheet.pdf)
* [ESP32-S3 Datasheet](/datasheet/esp32-s3_datasheet_en.pdf)
* [PCF85063ATL Datasheet](/datasheet/PCF85063A.pdf)

## Software Development

* [LilyGo-LoRa-Series GitHub Repository](https://github.com/Xinyuan-LilyGO/LilyGo-LoRa-Series)

### Dependent Libraries

* [RadioLib](https://github.com/jgromes/RadioLib)
* [u8g2](https://github.com/olikraus/u8g2)
* [XPowersLib](https://github.com/lewisxhe/XPowersLib)
* [LoRa](https://github.com/sandeepmistry/arduino-LoRa)

## FAQ

* **Q. How to adjust the external antenna resistor?**
  A. Refer to the image below for resistor direction adjustment:
  <img src="/products/t3-series/t3-s3-lr1121/index/image/t3-s3-lr1121-4.jpg" alt="Antenna resistor adjustment" width=100%>

* **Q. What advantages does LR1121 have over traditional LoRa chips?**
  A. LR1121 supports dual-band (Sub-GHz + 2.4 GHz), providing greater deployment flexibility and better anti-interference capability.

* **Q. Can dual bands work simultaneously?**
  A. LR1121 supports band switching but cannot transmit and receive data on both bands simultaneously.

* **Q. What factors affect communication distance?**
  A. Communication distance is affected by environmental obstacles, antenna gain, transmission power, data rate, and other factors.

* **Q. Upload fails?**
  A. Hold **BOOT**, press and release **RST**, then click Upload.

## Changelog

| Version | Release Date | Update Description |
| :-----: | :----------: | :----------------: |
| T3-S3-LR1121_V1.3 | 2024-03-25 | Initial hardware version |
| T3-S3-LR1121_V1.4 | 2024-06-18 | Software optimization update |

---




## Related Tests

### RF Performance

| Frequency Band | Communication Distance | Data Rate |
| :------------: | :--------------------: | :-------: |
| 830–945 MHz | 10 km+ | 0.3–50 kbps |
| 2.4 GHz | 2 km+ | 0.3–50 kbps |

### LR1121 Specifications

| Feature | Details |
| :-----: | :-----: |
| RF Module | LR1121 |
| Frequency Range | 400–520 MHz / 830–945 MHz / 2400–2500 MHz |
| Transfer Rate (LoRa Sub-1GHz) | 0.018–62.5 kbps |
| Transfer Rate (FSK Sub-1GHz) | 0.6–300 kbps |
| Transfer Rate (LoRa 2.4 GHz) | 0.476–101.5 kbps |
| Modulation | LoRa, FSK, LR-HFSS |

### Power and Interface

| Feature | Details |
| :-----: | :-----: |
| USB-C Input Voltage | 5 V |
| Solar Input Voltage (V1.3 only) | 4.5–5.6 V |
| Charge Current | 500 mA |
| Battery Voltage | 3.7 V |
| Battery Connector | PH 2.0 mm |
| QWIIC Connector | JST 1.0 mm |
