---
title: T3-S3 MVSR Board
show_source: false
tags: ESP32-S3, LoRa, Audio, Voice, Vibration, RTC
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t3-s3-mvsr" />
<SkuBadge sku="H594-01" />
<ImageGallery :columns="3" :images="[
  { src: '/products/t3-series/t3-s3-mvsr/index/image/t3-s3_mvsrboard01.jpg', alt: 'T3-S3 MVSR Board front view' },
  { src: '/products/t3-series/t3-s3-mvsr/index/image/t3-s3_mvsrboard02.jpg', alt: 'T3-S3 MVSR Board physical image' },
  { src: '/products/t3-series/t3-s3-mvsr/index/image/t3-s3_mvsrboard.jpg', alt: 'T3-S3 MVSR Board pin diagram' }
]" />

## Overview

The T3-S3 MVSR Board is an expansion baseboard for the **T3-S3 V1.2** main board, adding **vibration motor**, **microphone** (I2S/PDM), **speaker** (MAX98357A I2S), and **RTC** (PCF85063ATL) functions. Its primary use case is **LoRa voice transmission**: the SX1262 version uses FSK modulation; the SX1280 version uses LoRa modulation. It can also be used for AI voice interaction, MP3 playback, and other audio applications. Features extremely low static current (2.77 µA deep sleep).

## Quick Start

> See the same-directory [Quick Start Guide](quick-start.md) for detailed steps.

<ProductFirmwareFlasher product-id="t3-s3-mvsr" />

### Example Applications

| Example | PlatformIO/Arduino | ESP-IDF | Description |
| :-----: | :----------------: | :-----: | :---------: |
| [T3-S3-MVSRBoard](https://github.com/Xinyuan-LilyGO/T3-S3-MVSRBoard) | ✓ | | Audio, LoRa voice, RTC, vibration, SD examples |

<details>
<summary>Available examples</summary>

| Example | Description |
| :-----: | :---------: |
| [DMIC_ReadData](https://github.com/Xinyuan-LilyGO/T3-S3-MVSRBoard/blob/main/examples/DMIC_ReadData) | Digital microphone read |
| [DMIC_SD](https://github.com/Xinyuan-LilyGO/T3-S3-MVSRBoard/blob/main/examples/DMIC_SD) | Microphone → SD card recording |
| [Original_Test](https://github.com/Xinyuan-LilyGO/T3-S3-MVSRBoard/blob/main/examples/Original_Test) | Factory test |
| [PCF85063](https://github.com/Xinyuan-LilyGO/T3-S3-MVSRBoard/blob/main/examples/PCF85063) | RTC read/write |
| [SD_Music](https://github.com/Xinyuan-LilyGO/T3-S3-MVSRBoard/blob/main/examples/SD_Music) | Play MP3 from SD card |
| [Sleep_Wake_Up](https://github.com/Xinyuan-LilyGO/T3-S3-MVSRBoard/blob/main/examples/Sleep_Wake_Up) | Deep sleep & wake |
| [SX126x_Walkie_Talkie](https://github.com/Xinyuan-LilyGO/T3-S3-MVSRBoard/blob/main/examples/SX126x_Walkie_Talkie) | LoRa voice intercom |
| [Voice_Speaker](https://github.com/Xinyuan-LilyGO/T3-S3-MVSRBoard/blob/main/examples/Voice_Speaker) | Voice → speaker |
| [Vibration_Motor](https://github.com/Xinyuan-LilyGO/T3-S3-MVSRBoard/blob/main/examples/Vibration_Motor) | Vibration motor control |

</details>

### PlatformIO

1. Install [Visual Studio Code](https://code.visualstudio.com/) and [Python](https://www.python.org/)
2. Search for and install the **PlatformIO IDE** extension in VS Code
3. Open the `T3-S3-MVSRBoard` project folder
4. Open `platformio.ini`, under `[platformio]` → `default_envs` uncomment the example to flash
5. Click **✓** to compile, connect via USB-C, click **→** to upload

### Arduino

1. Install [Arduino IDE](https://www.arduino.cc/en/software)
2. In **Tools** → **Board Manager**, search for `esp32` and install **esp32 by Espressif Systems**
3. Copy library folders from the project `libraries` directory to your Arduino Sketchbook libraries folder
4. Open the example `.ino` file from the `examples` directory
5. In **Tools** → **Board**, configure:

| Arduino IDE Setting | Value |
| :-----------------: | :---: |
| Board | **ESP32S3 Dev Module** |
| Upload Speed | 921600 |
| USB Mode | **Hardware CDC and JTAG** |
| USB CDC On Boot | Enabled |
| USB Firmware MSC On Boot | Disabled |
| USB DFU On Boot | Disabled |
| CPU Frequency | 240 MHz (WiFi) |
| Flash Mode | QIO 80 MHz |
| Flash Size | **16MB (128Mb)** |
| Core Debug Level | None |
| Partition Scheme | **16M Flash (3MB APP/9.9MB FATFS)** |
| PSRAM | **OPI PSRAM** |
| Arduino Runs On | Core 1 |
| Events Run On | Core 1 |

6. Select the correct port and click **Upload**

> If upload fails: hold **BOOT**, press **RST**, release RST, then click Upload.

### Development Platforms

1. [MicroPython](https://micropython.org/)
2. [Arduino IDE](https://www.arduino.cc/en/software)
3. [PlatformIO](https://platformio.org/)
4. [Visual Studio Code](https://code.visualstudio.com/)


## Related Videos

- [T3-S3 MVSR hardware setup and software configuration](https://www.youtube.com/watch?v=cMuTLZzbknk)

## Key Features

- ESP32-S3FH4R2 dual-core LX7 @ 240 MHz, Wi-Fi + Bluetooth 5.0
- SX1262 (868/915 MHz, FSK) or SX1280 (2.4 GHz, LoRa) — matches T3-S3 main board
- MAX98357A I2S speaker amplifier (9 dB gain default)
- Microphone: MSM261S4030H0R I2S (V1.0) / MP34DT05-A PDM (V1.1)
- PCF85063ATL Real-time Clock (I2C)
- Haptic vibration motor
- TF card slot for storage expansion
- Deep sleep current: 2.77 µA

## Specifications

| Feature | Specification |
| :------------------------------: | :------------------------------: |
| MCU | ESP32-S3FH4R2 @ Dual-core LX7, 240 MHz |
| Flash | 4 MB |
| PSRAM | 2 MB (OPI PSRAM) |
| Wi-Fi | 2.4 GHz 802.11 b/g/n |
| Bluetooth | Bluetooth 5.0 |
| LoRa | SX1262 (868/915 MHz) or SX1280 (2.4 GHz) |
| Speaker | MAX98357A (I2S) |
| Microphone V1.0 | MSM261S4030H0R (I2S) |
| Microphone V1.1 | MP34DT05-A (PDM) |
| RTC | PCF85063ATL (I2C) |
| Vibration | Haptic motor |
| Storage | TF card slot |
| USB | 1 × Type-C |
| Power Input | 5 V / 500 mA |
| Mounting Holes | 2 × M2 |
| Dimensions | 66 × 27 × 15 mm |

## Pinout

<img src="/products/t3-series/t3-s3-mvsr/index/image/t3-s3_mvsrboard.jpg" alt="T3-S3 MVSR Board pin diagram" width=100%>

### Pin Mapping

#### Speaker

| MAX98357A | BCLK   | LRCLK  | DATA   | SD_MODE |
| :-------: | :----: | :----: | :----: | :-----: |
| ESP32-S3  | GPIO40 | GPIO41 | GPIO39 | GPIO38  |

#### Microphone (V1.0, I2S)

| MSM261S4030H0R | BCLK   | WS     | DATA   | EN     |
| :------------: | :----: | :----: | :----: | :----: |
| ESP32-S3       | GPIO47 | GPIO15 | GPIO48 | GPIO35 |

#### Microphone (V1.1, PDM)

| MP34DT05-A | LRCLK  | DATA   | EN     |
| :--------: | :----: | :----: | :----: |
| ESP32-S3   | GPIO15 | GPIO48 | GPIO35 |

#### Vibration Motor

| Motor    | DATA   |
| :------: | :----: |
| ESP32-S3 | GPIO46 |

#### RTC

| PCF85063ATL | SDA    | SCL    | INT    |
| :---------: | :----: | :----: | :----: |
| ESP32-S3    | GPIO42 | GPIO45 | GPIO16 |

#### LoRa (SX126x)

| SX1262   | CS    | RST   | SCLK  | MOSI  | MISO  | DIO1   | BUSY   |
| :------: | :---: | :---: | :---: | :---: | :---: | :----: | :----: |
| ESP32-S3 | GPIO7 | GPIO8 | GPIO5 | GPIO6 | GPIO3 | GPIO33 | GPIO34 |

#### LoRa (SX127x)

| SX127x   | CS    | RST   | SCLK  | MOSI  | MISO  | DIO0  | DIO1   | DIO2   | DIO3   | DIO4   | DIO5   |
| :------: | :---: | :---: | :---: | :---: | :---: | :---: | :----: | :----: | :----: | :----: | :----: |
| ESP32-S3 | GPIO7 | GPIO8 | GPIO5 | GPIO6 | GPIO3 | GPIO9 | GPIO33 | GPIO34 | GPIO21 | GPIO10 | GPIO36 |

#### LoRa (SX128x)

| SX1280   | CS    | RST   | SCLK  | MOSI  | MISO  | DIO1  | BUSY   | TX     | RX     |
| :------: | :---: | :---: | :---: | :---: | :---: | :---: | :----: | :----: | :----: |
| ESP32-S3 | GPIO7 | GPIO8 | GPIO5 | GPIO6 | GPIO3 | GPIO9 | GPIO36 | GPIO10 | GPIO21 |

Use the table for the installed radio. TX and RX apply to the SX1280 variant with a power amplifier.

## Dimensions

<!-- Pending verification. Add authoritative product information here. -->

## Package Contents

- 1 × T3-S3 V1.2
- 1 × antenna
- 1 × cable


![Packaging contents image 1](/products/t3-series/t3-s3-mvsr/index/image/package-contents-1.jpg)

## Schematic

* [T3-S3-MVSRBoard V1.0 Schematic](/products/t3-series/t3-s3-mvsr/index/hardware/T3-S3-MVSRBoard_V1.0.pdf)

## Datasheets

* [MAX98357A Datasheet](/datasheet/MAX98357AETE+T.pdf)
* [MP34DT05-A Datasheet](/datasheet/mp34dt05-a.pdf)
* [MSM261S4030H0R Datasheet](/datasheet/MEMSensing-MSM261S4030H0R.pdf)
* [PCF85063ATL Datasheet](/datasheet/PCF85063ATL-1,118.pdf)
* [ESP32-S3 Datasheet](/datasheet/esp32-s3_datasheet_en.pdf)

## Software Development

* [T3-S3-MVSRBoard GitHub Repository](https://github.com/Xinyuan-LilyGO/T3-S3-MVSRBoard)

### Dependent Libraries

* [Arduino_DriveBus](https://github.com/Llgok/Arduino_DriveBus)
* [RadioLib](https://github.com/jgromes/RadioLib)
* [ESP8266Audio](https://github.com/earlephilhower/ESP8266Audio)

## FAQ

* **Q. How to adjust the external antenna resistor?**
  A. Refer to the image below for resistor direction adjustment:
  <img src="/products/t3-series/t3-s3-mvsr/index/image/t3-s3_mvsrboard04.jpg" alt="Antenna resistor adjustment" width=100%>

* **Q. What's the difference between SX1262 and SX1280 versions?**
  A. SX1262 supports 868/915 MHz using FSK modulation; SX1280 supports 2.4 GHz using LoRa modulation.

* **Q. Which audio formats are supported?**
  A. Supports WAV, MP3, and other common audio formats (with software decoding libraries).

* **Q. What is the LoRa voice communication range?**
  A. Under ideal conditions, voice communication range can reach several kilometers, depending on environment and antenna.

* **Q. Does it support real-time voice transmission?**
  A. Yes — supports real-time voice acquisition, compression, and LoRa transmission for walkie-talkie functionality.

## Changelog

| Version | Release Date | Update Description |
| :-----: | :----------: | :----------------: |
| T3-S3-MVSRBoard_V1.0 | 2024-11-06 | Initial version |
| T3-S3-MVSRBoard_V1.1 | 2025-03-18 | Changed microphone to MP34DT05-A (PDM) |

---




## Related Tests

### Power Consumption

| Mode | Minimum Current |
| :--: | :-------------: |
| Deep Sleep | 2.77 µA |

### Audio Performance

| Parameter | Specification |
| :-------: | :-----------: |
| Sample Rate | 8–48 kHz |
| Bit Depth | 16-bit |
| Signal-to-Noise Ratio | >90 dB |
