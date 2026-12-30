---
title: LILYGO LoRa32
show_source: false
tags: ESP32, LoRa, SX1276, SX1278, OLED, IoT
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/lora3" />
<SkuBadge sku="Q168" />

<ImageGallery :columns="3" :images="[
  { src: '/products/t3-series/t3-lora32/index/image/lora32-1.jpg', alt: 'LoRa32 正面图' },
  { src: '/products/t3-series/t3-lora32/index/image/lora32-2.jpg', alt: 'LoRa32 实物图' },
  { src: '/products/t3-series/t3-lora32/index/image/lora32-pin.jpg', alt: 'LoRa32 引脚图' }
]" />

## Overview

The LILYGO T3_V1.6.1 (LoRa32 V2.1.6) is a multi-protocol IoT development board integrating an ESP32 main controller (4 MB Flash), a 0.96-inch SSD1306 I²C OLED display (128×64), and a low-power LoRa module.

The board supports SX1276/SX1278 dual-band LoRa, providing Wi-Fi + Bluetooth 4.2 + BLE wireless connectivity. It supports dual power modes (USB or 3.7 V Li-Po battery with a power switch) and features a TF card slot plus hardware RESET/BOOT buttons. The LoRa module delivers +14 dBm transmit power and 9.9 mA ultra-low receive current, making it ideal for long-range environmental monitoring, LoRaWAN end nodes, low-power sensor gateways, and other IoT applications.

## Quick Start

> See the same-directory [Quick Start Guide](quick-start.md) for detailed steps.

<ProductFirmwareFlasher />

### Example Applications

| Example | PlatformIO/Arduino | ESP-IDF | Description |
| :------ | :----------------: | :-----: | :---------- |
| [LoRaSender](https://github.com/Xinyuan-LilyGO/LilyGo-LoRa-Series) | ✓ | | LoRa transmit (SX1276/SX1278) |
| [LoRaReceiver](https://github.com/Xinyuan-LilyGO/LilyGo-LoRa-Series) | ✓ | | LoRa receive (SX1276/SX1278) |
| [RadioLib Examples](https://github.com/Xinyuan-LilyGO/LilyGo-LoRa-Series) | ✓ | | RadioLib communication examples |
| [LoRaWAN OTAA](https://github.com/Xinyuan-LilyGO/LilyGo-LoRa-Series) | ✓ | | LoRaWAN OTAA join |
| [OLED Display](https://github.com/Xinyuan-LilyGO/LilyGo-LoRa-Series) | ✓ | | OLED display example |
| [Factory Test](https://github.com/Xinyuan-LilyGO/LilyGo-LoRa-Series) | ✓ | | Factory test |

### PlatformIO

1. First-time use requires installing the CH9102 USB driver: [Windows](https://www.wch-ic.com/downloads/CH343SER_ZIP.html) / [macOS](https://www.wch-ic.com/downloads/CH34XSER_MAC_ZIP.html)
2. Install [Visual Studio Code](https://code.visualstudio.com/) and the **PlatformIO IDE** extension; restart after installation.
3. Download the [LilyGo-LoRa-Series project](https://github.com/Xinyuan-LilyGO/LilyGo-LoRa-Series) from GitHub and open it in VS Code.
4. Uncomment the target example in `platformio.ini`, click **✓** to compile, connect the device, then click **→** to flash.

### Arduino

1. First-time use requires installing the CH9102 USB driver.
2. Install [Arduino IDE](https://www.arduino.cc/en/software) and [Arduino ESP32](https://docs.espressif.com/projects/arduino-esp32/en/latest/).
3. Copy all folders from the `lib` directory to the Arduino libraries folder (`~/Documents/Arduino/libraries`).
4. In **Tools**, configure the board settings as shown below.

| Arduino IDE Setting | Value |
| :-----------------: | :---: |
| Board | **ESP32 Dev Module** |
| Upload Speed | 921600 |
| CPU Frequency | 240MHz (WiFi/BT) |
| Flash Mode | QIO |
| Flash Frequency | 80MHz |
| Flash Size | **4MB (32Mb)** |
| Core Debug Level | None |
| Partition Scheme | **Huge APP (3MB No OTA/1MB SPIFFS)** |
| PSRAM | Enabled |
| Arduino Runs On | Core 1 |
| Events Run On | Core 1 |

5. In `utilities.h`, uncomment the line matching your board variant (e.g. `T3_V1_3_SX1276` or `T3_V1_3_SX1278`).
6. Select the correct port and upload.

### Development Platforms

1. [PlatformIO](https://platformio.org/)
2. [Arduino IDE](https://www.arduino.cc/en/software)
3. [VS Code](https://code.visualstudio.com/)
4. [MicroPython](https://micropython.org/)


## Related Videos

<!-- Product promo videos and tutorial videos. -->

## Key Features

- ESP32: 4 MB Flash, Wi-Fi + Bluetooth 4.2 + BLE
- SX1276 (868/915/923 MHz) or SX1278 (433 MHz) LoRa, +14 dBm TX, 9.9 mA RX
- 0.96-inch SSD1306 OLED (128×64, I²C)
- CH9102 USB-to-serial, MicroSD (TF) card slot
- Dual power: Micro USB or 3.7 V Li-Po (with power switch)

## Specifications

| Component | Description |
| :-------: | :---------: |
| MCU | ESP32 (Xtensa LX6 dual-core) |
| Flash | 4 MB |
| Display | 0.96-inch SSD1306 OLED (128×64) |
| LoRa | SX1276 (868/915/923 MHz) / SX1278 (433 MHz) |
| USB-Serial | CH9102 |
| Storage | TF card slot |
| Wireless | 2.4 GHz Wi-Fi + Bluetooth 4.2 + BLE |
| USB | 1 × Micro USB |
| Expansion | 3D Wi-Fi antenna + LoRa antenna + 1.25 mm JST GH battery |
| I/O | 2.54 mm 2×13 expansion header |
| Buttons | RESET + BOOT |
| Mounting holes | 2 × 2 mm |
| Dimensions | 66 × 36 × 15 mm |

## Pinout

<img src="/products/t3-series/t3-lora32/index/image/lora32-pin.jpg" alt="LoRa32 pin diagram" width=100%>

### Pin Mapping

The diagram shows V1.6.1. The tables distinguish V1.3, V1.6.1 and V3.0 TCXO using the [LoRa32 example configuration](https://github.com/Xinyuan-LilyGO/LilyGo-LoRa-Series/blob/master/examples/ArduinoLoRa/LoRaSender/utilities.h).

#### OLED Display

| SSD1306 | SDA    | SCL    |
| :-----: | :----: | :----: |
| ESP32   | GPIO21 | GPIO22 |

#### LoRa (V1.3)

| SX1276 / SX1278 | SCK   | MISO   | MOSI   | RST    | DIO0   | DIO1   | DIO2   | CS     |
| :-------------: | :---: | :----: | :----: | :----: | :----: | :----: | :----: | :----: |
| ESP32           | GPIO5 | GPIO19 | GPIO27 | GPIO14 | GPIO26 | GPIO33 | GPIO32 | GPIO18 |

#### LoRa (V1.6.1)

| SX1276 / SX1278 | SCK   | MISO   | MOSI   | RST    | DIO0   | DIO1   | DIO2   | CS     |
| :-------------: | :---: | :----: | :----: | :----: | :----: | :----: | :----: | :----: |
| ESP32           | GPIO5 | GPIO19 | GPIO27 | GPIO23 | GPIO26 | GPIO33 | GPIO32 | GPIO18 |

#### LoRa (V3.0 TCXO)

| SX1276 | SCK   | MISO   | MOSI   | RST    | DIO0   | DIO1   | CS     | TCXO EN    |
| :----: | :---: | :----: | :----: | :----: | :----: | :----: | :----: | :--------: |
| ESP32  | GPIO5 | GPIO19 | GPIO27 | GPIO23 | GPIO26 | GPIO32 | GPIO18 | **GPIO12** |

On V3.0 TCXO, **drive GPIO12 high** before initializing the LoRa radio.

#### TF Card (V1.6.1 and V3.0 TCXO)

| TF    | CS     | MOSI   | MISO  | SCK    |
| :---: | :----: | :----: | :---: | :----: |
| ESP32 | GPIO13 | GPIO15 | GPIO2 | GPIO14 |

Remove the TF card before uploading firmware to avoid upload failures.

#### Battery Measurement

| Battery | ADC    |
| :-----: | :----: |
| ESP32   | GPIO35 |

GPIO35 is input-only.

#### Onboard LED (V1.6.1 and V3.0 TCXO)

| LED   | LED    |
| :---: | :----: |
| ESP32 | GPIO25 |

## Dimensions

<!-- PCB and enclosure dimension diagrams. -->

## Package Contents


![Packaging contents image 1](/products/t3-series/t3-lora32/index/image/package-contents-1.jpg)


## Schematic

* [LoRa32 T3_V1.3 Schematic](/products/t3-series/t3-lora32/index/hardware/T3_V1.3.pdf)
* [LoRa32 T3_V1.6.1 Schematic](/products/t3-series/t3-lora32/index/hardware/T3_V1.6.1.pdf)
* [LoRa32 T3_TCXO Schematic](/products/t3-series/t3-txco/index/hardware/T3_V3.0.pdf)

## Datasheets

* [ESP32 Datasheet (English)](/datasheet/esp32_datasheet_en.pdf)
* [ESP32 Datasheet (Chinese)](/datasheet/esp32_datasheet_cn.pdf)
* [SX1276/SX1278 Datasheet](/datasheet/SX1276-7-8-9_Datasheet.pdf)
* [SSD1306 Datasheet](/datasheet/SSD1306.pdf)
* [CH9102 Datasheet (English)](/datasheet/CH9102DS1-en.pdf)
* [CH9102 Datasheet (Chinese)](/datasheet/CH9102DS1.pdf)

## Software Development

* [LilyGo-LoRa-Series GitHub Repository](https://github.com/Xinyuan-LilyGO/LilyGo-LoRa-Series)

### Dependent Libraries

* [arduino-LoRa](https://github.com/sandeepmistry/arduino-LoRa)
* [RadioLib](https://github.com/jgromes/RadioLib)
* [U8g2](https://github.com/olikraus/u8g2)
* [Adafruit_SSD1306](https://github.com/adafruit/Adafruit_SSD1306)

## FAQ

* **Q. What is the difference between LoRa32 and T3-S3?**
  A. LoRa32 uses ESP32 + SX1276/78; T3-S3 uses ESP32-S3 + SX1262/80. Both the processor and LoRa chip are different.

* **Q. How do I choose between SX1276 and SX1278?**
  A. Choose based on your regional frequency regulations: SX1276 supports 868/915/923 MHz; SX1278 supports 433 MHz.

* **Q. The OLED display is not showing anything?**
  A. Check the I²C address (SSD1306 is typically 0x3C) and confirm SDA=GPIO21, SCL=GPIO22 wiring.

* **Q. Firmware upload fails?**
  A. Ensure the CH9102 driver is correctly installed. Hold the BOOT button and press RESET to enter download mode.

## Changelog

| Version | Release Date | Notes |
| :-----: | :---------: | :---- |
| T3_V1.6.1 (LoRa32 V2.1.6) | — | Multi-protocol IoT development board |
