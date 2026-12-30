---
title: T-Lora Pager
show_source: false
tags: LoRa, GPS, AI Sensor, Keyboard, ESP32-S3
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t-lora-pager" />
<SkuBadge sku="K257-01-A" />
<ImageGallery :columns="3" :images="[
  { src: '/products/t-lora-series/t-lora-pager/index/image/t-lorapager-1.jpg', alt: 'T-LoraPager front view' },
  { src: '/products/t-lora-series/t-lora-pager/index/image/t-lorapager-2.jpg', alt: 'T-LoraPager physical image' },
  { src: '/products/t-lora-series/t-lora-pager/index/image/t-lorapager-info-en.jpg', alt: 'T-LoraPager component overview' },
  { src: '/products/t-lora-series/t-lora-pager/index/image/t-lorapager-three-views-en.jpg', alt: 'T-LoraPager dimension diagram' }
]" />

## Overview

T-LoraPager is a handheld AIOT programmable development device launched by LILYGO, integrating ESP32-S3 high-performance Wi-Fi/Bluetooth dual-mode chip with multiple wireless communication modules. The device features a compact appearance and foldable external antenna design, ensuring wireless performance while maintaining aesthetics. Multiple version options are provided, mainly differing in LoRa modules (LR1121, SX1262 or CC1101), allowing users to choose according to application requirements.

The development board is feature-rich, integrating QWERT keyboard, AI-enabled IMU (BHI260AP), 2.33-inch strip screen (480×222 resolution), U-blox GPS module (MIA-M10Q), RFID/NFC, RTC circuit, TI power management chip, ES8311 audio codec (supporting microphone, speaker, headphone), rotary encoder, GPIO expansion interface, etc. The back design includes 1/4 fixed screw interface and M2 screw pillars, with a lanyard included for easy carrying and fixing. The factory firmware includes UI Demo designed by LILYGO, enabling smooth interaction through the encoder, suitable for smart wearables, IoT positioning, data collection and other scenario development.

## Quick Start

> See the same-directory [Quick Start Guide](quick-start.md) for detailed steps.

<ProductFirmwareFlasher product-id="t-lora-pager" />

### Example Applications

| Example | PlatformIO/Arduino | ESP-IDF | Description |
| :-----: | :----------------: | :-----: | :---------: |
| [UI Demo](https://github.com/Xinyuan-LilyGO/LilyGoLib) | ✓ | | Factory UI Demo Program |
| [LoRa Example](https://github.com/Xinyuan-LilyGO/LilyGoLib) | ✓ | | LoRa Communication Example |
| [GPS Example](https://github.com/Xinyuan-LilyGO/LilyGoLib) | ✓ | | GPS Positioning Example |
| [Keyboard Example](https://github.com/Xinyuan-LilyGO/LilyGoLib) | ✓ | | Keyboard Input Example |
| [Audio Example](https://github.com/Xinyuan-LilyGO/LilyGoLib) | ✓ | | Audio Playback Example |

### PlatformIO

1. Install [Visual Studio Code](https://code.visualstudio.com/Download).
2. Search for and install "PlatformIO IDE" in extensions.
3. Download [T-LoraPager project code](https://github.com/Xinyuan-LilyGO/LilyGoLib) from GitHub.
4. Open the project folder in VS Code, edit the `platformio.ini` file to select the desired environment.
5. Connect the device, compile and flash the program.

### Arduino

1. Install [Arduino IDE](https://www.arduino.cc/en/software)
2. Install [Arduino ESP32 **V3.3.0-alpha1** or higher or latest version](https://docs.espressif.com/projects/arduino-esp32/en/latest/installing.html)
   * Tip: Arduino Manager URL: https://espressif.github.io/arduino-esp32/package_esp32_dev_index.json
3. [Download LilyGoLib library](https://github.com/Xinyuan-LilyGO/LilyGoLib/archive/refs/heads/master.zip)
4. Open `Arduino IDE` -> `Sketch` -> `Include Library` -> `Add .ZIP Library` -> `Select the library zip file downloaded in step 3`
5. [Install LilyGoLib-ThirdParty](https://github.com/Xinyuan-LilyGO/LilyGoLib-ThirdParty)
   * Copy all directories from [LilyGoLib-ThirdParty](https://github.com/Xinyuan-LilyGO/LilyGoLib-ThirdParty) to the ArduinoIDE libraries directory. If there is no `libraries` directory, please create it manually.
   * Please note: do not copy the `LilyGoLib-ThirdParty` directory itself, but copy all folders under that directory to the libraries directory
   * How to find library file location on your computer, [please refer here](https://support.arduino.cc/hc/en-us/articles/4415103213714-Find-sketches-libraries-board-cores-and-other-files-on-your-computer)
     * Windows: `C:\Users\{Username}\Documents\Arduino`
     * macOS: `/Users/{Username}/Documents/Arduino`
     * Linux: `/home/{Username}/Arduino`

> Please note that the libraries in LilyGoLib-ThirdParty are not necessarily the latest versions. Before confirming the hardware is working properly, please do not upgrade the dependent library versions.
> ArduinoIDE will prompt that new library versions are available for upgrade every time it opens.
> Please confirm normal operation before attempting to update to the latest versions. If you encounter issues, please revert to the dependent library versions that worked properly.

6. `File` -> `Examples` -> `LilyGOLib` -> `helloworld`
7. `Tools` -> `Board` -> `esp32`, please select the corresponding configuration from the table below

| Arduino IDE Setting                  | Value                             |
| :-----------------------------------: | :------------------------------: |
| Board                                | **LilyGo-T-LoRa-Pager**           |
| Port                                 | Your port                         |
| USB CDC On Boot                      | Enabled                           |
| CPU Frequency                        | 240MHZ(WiFi)                      |
| Core Debug Level                     | None                              |
| USB DFU On Boot                      | Disable                           |
| Erase All Flash Before Sketch Upload | Disable                           |
| Events Run On                        | Core 1                            |
| JTAG Adapter                         | Disable                           |
| Arduino Runs On                      | Core 1                            |
| USB Firmware MSC On Boot             | Disable                           |
| Partition Scheme                     | **16M Flash(3M APP/9.9MB FATFS)** |
| Board Revision                       | **Radio-SX1262**                  |
| Upload Mode                          | **UART0/Hardware CDC**            |
| Upload Speed                         | 921600                            |
| USB Mode                             | **CDC and JTAG**                  |

8. **Board Revision Option**, please select according to the actual purchased RF type. Current options include:
   * Radio-SX1262 (Sub 1G LoRa)
   * Radio-SX1280 (2.4G LoRa)
   * Radio-CC1101 (Sub 1G (G)MSK, 2(G)FSK, 4(G)FSK, ASK, OOK)
   * Radio-LR1121 (Sub 1G + 2.4G LoRa)
   * Radio-SI4432 (Sub 1G ISM)
9. Select `Port`
10. Click `Upload`, wait for compilation and writing to complete
11. If unable to upload the program or the USB device keeps popping up on the computer, please manually put the device into download mode. How to enter download mode, please refer to [here](#t-lora-pager-enter-download-mode)

> * If there is no serial message output, please check if USB CDC ON Boot is set to Enabled.
> * The board revision varies according to the actual RF module model. The current default version is SX1262.
> * This library depends on the latest [arduino-esp32](https://github.com/espressif/arduino-esp32/releases/tag/3.3.0-alpha1) version. If it is lower than **V3.3.0-alpha1**, it will report an error.

### Development Platforms

1. [Platform IO](https://platformio.org/)
2. [Arduino IDE](https://www.arduino.cc/en/software)
3. [Micropython](https://micropython.org/)
4. [VS Code](https://code.visualstudio.com/)


## Related Videos

- [T-Lora Pager feature overview](https://www.youtube.com/watch?v=CvtOr8OsB6A)
- [LoRa communication with MicroPython on T-Lora Pager](https://www.youtube.com/watch?v=PMOP43-QOH4)
- [How to flash MeshCore firmware on T-Lora Pager](https://www.youtube.com/watch?v=WCCGwVM5Tgs)
- [MeshCore communication between T-Lora Pager and T-Deck](https://www.youtube.com/watch?v=Y05rDxq5ICs)
- [ESP Launcher demo on T-Lora Pager](https://www.youtube.com/watch?v=FFwzBDE82ts)

## Key Features

- ESP32-S3 high-performance Wi-Fi / Bluetooth 5 (LE) dual-mode chip
- Multiple LoRa module options: SX1262 (433–920 MHz), LR1121 (Sub-1G + 2.4G), CC1101 (Sub-1G), SX1280 (2.4G), SI4432
- 2.33-inch IPS LCD display (480 × 222, ST7796, SPI)
- QWERT keyboard (TCA8418) + rotary encoder input
- AI-enabled IMU: Bosch BHI260AP
- U-blox MIA-M10Q GNSS (4-constellation concurrent)
- RFID / NFC: ST25R3916 (SPI)
- ES8311 audio codec with microphone, speaker, and headphone support (24-bit, 8–96 kHz)
- 16 MB Flash + 8 MB PSRAM
- TF card slot (up to 32 GB, FAT32)
- RTC: NXP PCF85063A
- TI power management: BQ25896 charger + BQ27220 fuel gauge
- Haptic feedback: TI DRV2605
- 1/4-inch fixed screw interface + 4 × M2 mounting holes + lanyard support
- Dimensions: 106 × 89 × 23 mm

## Specifications

| Features                         | Params                           |
| :------------------------------: | :------------------------------: |
| SOC                              | ESP32-S3 @ Dual-core Xtensa LX7 processor, 240MHz main frequency          |
| Flash                            | 16MB (QSPI)                      |
| PSRAM                            | 8MB (QSPI)                       |
| Wi-Fi                            | 2.4 GHz Wi-Fi                    |
| USB                              | USB OTG, USB Serial/JTAG.        |
| Display                          | 2.33" @ 480 × 222, ST7796          |
| Display Backlight Driver         | AW9364 16-Level Led Driver |
| GNSS Module                      | UBlox MIA-M10Q                   |
| LoRa                             | 433 MHz ~ 920 MHz @ Semtech SX1262 (Optional LR1121 / CC1101) |
| NFC                              | ST ST25R3916                   |
| Smart sensor                     | Self-learning AI @ AI6-axis IMU, Bosch BHI260AP              |
| Real-Time Clock                  | NXP PCF85063A               |
| Battery Charger                  | Ti BQ25896                  |
| Battery Gauge                    | Ti BQ27220                 |
| Haptic driver                    | Ti DRV2605                 |
| Audio Codec                      | 24-bit @ 8k-96kHz, ES8311, I2S protocol        |
| Speaker                          | Nsiway NS4150B (3W Class D) |
| Microphone                       | #FIXME            |
| Keyboard                         | 34keys @ TCA8418 |
| Rotary Encoder                   | #FIXME            |
| GPIO Expand                      | XINLUDA XL9555             |
| SD Card Socket                   | Maximum 32GB (FAT32 format)    |


## Pinout

<img src="/products/t-lora-series/t-lora-pager/index/image/t-lorapager-3.jpg" alt="T-LoRaPager pin diagram" width=100%>

### Pin Mapping

The display, SD card, NFC reader and LoRa radio share SPI. XL9555 ports P00–P07 and P10–P17 correspond to driver bit indices 0–7 and 8–15. An empty cell means that device does not control the signal.

#### Display

| ST7796   | BL     | RESET | SCK    | MOSI   | MISO   | CS     | DC     |
| :------: | :----: | :---: | :----: | :----: | :----: | :----: | :----: |
| ESP32-S3 | GPIO42 | NC    | GPIO35 | GPIO34 | GPIO33 | GPIO38 | GPIO37 |

#### SD Card

| SD       | SCK    | MOSI   | MISO   | CS     | Power EN | Card Detect |
| :------: | :----: | :----: | :----: | :----: | :------: | :---------: |
| ESP32-S3 | GPIO35 | GPIO34 | GPIO33 | GPIO21 |          |             |
| XL9555   |        |        |        |        | P14      | P12         |

Drive XL9555 **P14 high** to power the SD card. A low level on P12 indicates card insertion.

#### Audio

| ES8311   | SCL   | SDA   | WS     | SCK    | MCLK   | DOUT   | DIN    | PA EN |
| :------: | :---: | :---: | :----: | :----: | :----: | :----: | :----: | :---: |
| ESP32-S3 | GPIO2 | GPIO3 | GPIO18 | GPIO11 | GPIO10 | GPIO45 | GPIO17 |       |
| XL9555   |       |       |        |        |        |        |        | P01   |

#### Keyboard

| TCA8418  | SCL   | SDA   | INT   | BL     | Power EN | RESET |
| :------: | :---: | :---: | :---: | :----: | :------: | :---: |
| ESP32-S3 | GPIO2 | GPIO3 | GPIO6 | GPIO46 |          |       |
| XL9555   |       |       |       |        | P10      | P02   |

#### Rotary Encoder

| Encoder  | A      | B      | Center |
| :------: | :----: | :----: | :----: |
| ESP32-S3 | GPIO40 | GPIO41 | GPIO7  |

#### Buttons

| Button   | BOOT  |
| :------: | :---: |
| ESP32-S3 | GPIO0 |

#### NFC

| ST25R3916 | SCK    | MOSI   | MISO   | CS     | INT   | Power EN |
| :-------: | :----: | :----: | :----: | :----: | :---: | :------: |
| ESP32-S3  | GPIO35 | GPIO34 | GPIO33 | GPIO39 | GPIO5 |          |
| XL9555    |        |        |        |        |       | P05      |

#### Inertial Sensor

| BHI260AP | SCL   | SDA   | INT   |
| :------: | :---: | :---: | :---: |
| ESP32-S3 | GPIO2 | GPIO3 | GPIO8 |

#### Real-Time Clock

| PCF85063A | SCL   | SDA   | INT   |
| :-------: | :---: | :---: | :---: |
| ESP32-S3  | GPIO2 | GPIO3 | GPIO1 |

#### Haptic Driver

| DRV2605  | SCL   | SDA   | EN    |
| :------: | :---: | :---: | :---: |
| ESP32-S3 | GPIO2 | GPIO3 |       |
| XL9555   |       |       | P00   |

#### Fuel Gauge

| BQ27220  | SCL   | SDA   |
| :------: | :---: | :---: |
| ESP32-S3 | GPIO2 | GPIO3 |

#### Battery Charger

| BQ25896  | SCL   | SDA   |
| :------: | :---: | :---: |
| ESP32-S3 | GPIO2 | GPIO3 |

#### GNSS

| MIA-M10Q | TXD    | RXD   | PPS    | Power EN | RESET |
| :------: | :----: | :---: | :----: | :------: | :---: |
| ESP32-S3 | GPIO12 | GPIO4 | GPIO13 |          |       |
| XL9555   |        |       |        | P04      | P07   |

#### LoRa

| SX1262 / SX1280 | SCK    | MOSI   | MISO   | CS     | INT    | RESET  | BUSY   | Power EN |
| :-------------: | :----: | :----: | :----: | :----: | :----: | :----: | :----: | :------: |
| ESP32-S3        | GPIO35 | GPIO34 | GPIO33 | GPIO36 | GPIO14 | GPIO47 | GPIO48 |          |
| XL9555          |        |        |        |        |        |        |        | P03      |

#### I/O Expander

| XL9555   | SCL   | SDA   |
| :------: | :---: | :---: |
| ESP32-S3 | GPIO2 | GPIO3 |

The XL9555 uses address 0x20 on the I2C bus shared with the keyboard, audio codec and sensors.

#### External Socket (nRF24L01)

| nRF24L01 | SCL   | SDA   | MISO   | SCK    | TXD    | GPIO  | MOSI   | RXD    | CE    |
| :------: | :---: | :---: | :----: | :----: | :----: | :---: | :----: | :----: | :---: |
| ESP32-S3 | GPIO2 | GPIO3 | GPIO33 | GPIO35 | GPIO43 | GPIO9 | GPIO34 | GPIO44 |       |
| XL9555   |       |       |        |        |        |       |        |        | P11   |

With the screen facing up, the top row reads SCL, SDA, MISO, SCK, TXD, GND from left to right. The bottom row reads 5V, CE, GPIO9, MOSI, RXD, 3V3. CE is XL9555 bit 9.

## Dimensions

<img src="/products/t-lora-series/t-lora-pager/index/image/t-lorapager-three-views-en.jpg" alt="T-LoRaPager pin diagram" width=100%>

## Package Contents


> **Pending verification:** No package list is recorded in this repository snapshot.

## Schematic

* [T-Lora Pager Schematic PDF](/products/t-lora-series/t-lora-pager/index/hardware/T-Lora%20Pager%20V1.0%20SCH%2025-06-13.pdf)

## Datasheets

* [ESP32-S3 Datasheet](/datasheet/esp32-s3_datasheet_en.pdf)
* [SX1262 Datasheet](/datasheet/DS_SX1261_SX1262.pdf)
* [MIA-M10Q Datasheet](/datasheet/MIA-M10Q_DataSheet_UBX-22015849.pdf)
* [BHI260AP Datasheet](/datasheet/bst-bhi260ap-ds000.pdf)

## Software Development

* [LilyGoLib](https://github.com/Xinyuan-LilyGO/LilyGoLib)
* [Quick Start Guide](quick-start.md)
* [Factory Firmware User Guide](factory.md)
* [VibeKeyboard User Guide](vibe-keyboard.md)
* [Claude Desktop Buddy with T-Lora pager](claude-desktop-buddy.md)
* [LoRa APRS tracker, map and messenger firmware](https://github.com/radiohound/lora-aprs-pager) (community project, 433 MHz SX1262 version, amateur radio licence required) - [install from your browser](https://radiohound.github.io/lora-aprs-pager/install/)

## FAQ

* **Q. How to choose between different versions of T-LoraPager?**
  A. Choose LoRa module according to application requirements: SX1262 for long-distance communication, LR1121 for multi-band support, CC1101 for low-cost Sub-1GHz applications.

* **Q. What to do if the device cannot flash the program?**
  A. Ensure USB CDC On Boot is enabled, and hold the BOOT button while clicking RESET to enter download mode.

* **Q. GPS positioning is slow or no signal?**
  A. Ensure use in outdoor open areas, and check if the antenna connection is good.

## Changelog

| Version | Release date | Update description |
| :-----: | :----------: | :----------------: |
| V1.0    | 2024-08-05   | Initial Version    |

---




## Electrical Parameters

| Feature | Details |
| :-- | :-- |
| USB-C Input Voltage | 3.9 V - 6 V |
| USB-C Output Voltage | 4.55 V - 5.55 V |
| USB-C Output Current | 0.5 A - 1 A |
| Charge Current | 0 - 3008 mA (programmable) |
| Battery Voltage | 3.7 V |
| Battery Capacity | 1500 mAh (5.55 Wh) |
| Charge Temperature Range | 0 - 60°C |

> Recommended charging current: **< 750 mA**. The charging current should not exceed half of the battery capacity.


## Related Tests

### Power Consumption Tests

| Mode       | Wake-Up Mode | Current |
| :--------: | :----------: | :-----: |
| DeepSleep  | BootButton   | 530uA   |
| DeepSleep  | Timer        | 530uA   |
| LightSleep | BootButton   | ~2.26mA |
| Power OFF  | PowerButton  | 26uA    |
