---
title: T-Glass V3
show_source: false
tags: ESP32-S3, Camera, LoRa, Audio, Display, Wearable, Touch
---

# {{ $frontmatter.title }} <ShopLink href="https://www.lilygo.cc/products/t-glass" />

<ImageGallery :columns="3" :images="[
  { src: '/products/other/t-glass-v3/index/image/t-glass-v3-1.jpg', alt: 'T-Glass V3 product view' },
  { src: '/products/other/t-glass-v3/index/image/t-glass-v3-2.jpg', alt: 'T-Glass V3 worn view' }
]" />

## Overview

T-Glass V3 is a wearable development board based on the ESP32-S3 FN4R2. It combines a JD9613 display, an OV2640 camera, an SX1262 LoRa radio, I2S audio input and output, a touch button, and battery-management circuitry in a glasses-oriented form factor. The official repository includes display, camera streaming, audio, LoRa, deep-sleep, battery, and factory-test examples.

## Quick Start

<ProductFirmwareFlasher product-id="T-Glass-V3" />

### PlatformIO

PlatformIO is the recommended development workflow.

1. Install [Visual Studio Code](https://code.visualstudio.com/) and [PlatformIO](https://platformio.org/).
2. Clone the [T-Glass-V3 repository](https://github.com/Xinyuan-LilyGO/T-Glass-V3) and open it in VS Code.
3. In `platformio.ini`, uncomment one `src_dir = ...` entry and keep only one example selected.
4. Build with PlatformIO, connect the board over USB-C, upload the firmware, and open the serial monitor.

### Arduino IDE

Install Arduino ESP32 version 2.0.5 or later and below 3.0.0. Add the Espressif package URL `https://espressif.github.io/arduino-esp32/package_esp32_index.json`, then copy the folders in the repository `libdeps` directory to your Arduino libraries directory.

Use these board settings:

| Arduino IDE setting | Value |
| --- | --- |
| Board | **ESP32S3 Dev Module** |
| USB CDC On Boot | Enable |
| USB DFU On Boot | Disable |
| Flash Mode | QIO 80 MHz |
| Flash Size | **4MB (32Mb)** |
| PSRAM | **QSPI PSRAM** |
| Partition Scheme | **Default 4M with spiffs (1.2M APP/1.5MB SPIFFS)** |
| Upload Mode | **UART0/Hardware CDC** |
| Upload Speed | 921600 |
| USB Mode | **CDC and JTAG** |

Open `File > Examples > T-GlassV3 > HelloWorld`, select the board port, and upload.

### Examples

The repository provides `BatteryVoltage`, `AstraPort`, `CameraWebServer`, `DeepSleep`, `Factory`, `HelloWorld`, `RecordWAV`, `RadioDemo`, `SX126x_PingPong`, `SX126x_Receive_Interrupt`, `SX126x_Transmit_Interrupt`, `SimplePlayback`, `SimplePlaybackWithTouch`, and `TouchButton` examples.

## Key Features

- ESP32-S3 FN4R2 with 4 MB Flash and 2 MB QSPI PSRAM
- JD9613 display with 294 × 126 resolution and a 126 × 126 visible area
- OV2640 camera interface
- Optional SX1262 LoRa radio sharing the SPI bus with the display
- ES8311 audio codec, ES7210 audio ADC, speaker output, and microphone input over I2S
- Touch button and BOOT button, with RESET and power controls
- PCA9570 GPIO expander for audio-amplifier and LoRa power control
- USB-C input, 3.7 V battery support, and onboard charging and battery gauging

## Specifications

| Parameter | Value |
| --- | --- |
| SoC | ESP32-S3 FN4R2 |
| Flash | 4 MB |
| PSRAM | 2 MB QSPI |
| Display | JD9613, 294 × 126 pixels, 126 × 126 visible area |
| Camera | OV2640 |
| LoRa | SX1262, optional module |
| Audio | ES8311 codec and ES7210 ADC |
| USB-C input | 4.8–5.5 V |
| Charge current | 200 mA |
| Battery | 3.7 V, 500 mAh reference capacity |
| Package dimensions | 276 × 180 × 60 mm |
| Battery connector | MX 1.2 mm |
| Charge temperature | 0–60 °C |

## Pinout

### Display

| JD9613 | MOSI | MISO | SCLK | DC | CS | RST |
| :----: | :--: | :--: | :---: | :-: | :-: | :--: |
| ESP32-S3 | GPIO35 | GPIO34 | GPIO36 | GPIO46 | GPIO37 | GPIO38 |

### LoRa

| SX1262 | CS | RST | BUSY | IRQ |
| :----: | :-: | :--: | :---: | :-: |
| ESP32-S3 | GPIO33 | GPIO47 | GPIO48 | GPIO21 |

The LoRa radio shares the SPI bus with the display.

### I2C

| I2C | SDA | SCL |
| :--: | :--: | :--: |
| ESP32-S3 | GPIO3 | GPIO2 |

### Camera

| OV2640 | PWDN | RESET | XCLK | SIOD | SIOC | VSYNC | HREF | PCLK | Y9 | Y8 | Y7 | Y6 | Y5 | Y4 | Y3 | Y2 |
| :----: | :--: | :---: | :---: | :---: | :---: | :---: | :--: | :--: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| ESP32-S3 | NC | GPIO8 | GPIO4 | GPIO10 | GPIO9 | GPIO7 | GPIO6 | GPIO17 | GPIO5 | GPIO16 | GPIO15 | GPIO18 | GPIO13 | GPIO11 | GPIO12 | GPIO14 |

### I2S Audio

| Audio | WS | SCK | MCLK | SDOUT | SDIN |
| :---: | :--: | :--: | :---: | :----: | :---: |
| ESP32-S3 | GPIO42 | GPIO40 | GPIO39 | GPIO45 | GPIO41 |

### Buttons

| Button | BOOT | Touch | RESET | PWR |
| :----: | :--: | :---: | :---: | :--: |
| ESP32-S3 | GPIO0 | GPIO1 | N.A. | N.A. |

RESET resets the device. A single press resets the board and a double press enters DFU mode. The PWR control exits shipping mode.

### GPIO Expander

| PCA9570 | P0 | P1 | P2 | P3 |
| :-----: | :--: | :--: | :--: | :--: |
| Function | Audio power amplifier | LoRa power supply | NC | NC |

P0 and P1 are enabled by driving the corresponding output HIGH.

### I2C Device Addresses

| Device | 7-bit address | Function |
| --- | :---: | --- |
| ES8311 | 0x18 | Audio codec |
| ES7210 | 0x40 | Audio ADC |
| BQ25896 | 0x6B | Battery charger |
| BQ27220 | 0x55 | Battery gauge |
| SGM38121 | 0x28 | Camera PMIC |
| PCA9570 | 0x24 | GPIO expander |

## Dimensions

<img src="/products/other/t-glass-v3/index/image/t-glass-v3-dimensions.png" alt="T-Glass V3 package dimensions" width=100%>

## Schematic

* [T-Glass V3 schematic (PDF)](/products/other/t-glass-v3/index/hardware/T-Glass-V3.pdf)
* [T-Glass V3 schematic in the GitHub repository](https://github.com/Xinyuan-LilyGO/T-Glass-V3/blob/master/schematic/T-Glass-V3.pdf)

## Datasheet

* [JD9613 display datasheet](https://github.com/Xinyuan-LilyGO/T-Track/blob/main/datasheet/JD9613_DS_Preliminary_V0.02_20210325.pdf)
* [ESP32-S3 technical documents](https://www.espressif.com.cn/en/support/documents/technical-documents)
* [BQ25896 product page](https://www.ti.com/product/BQ25896)
* [BQ27220 product page](https://www.ti.com/product/BQ27220)
* [PCA9570 product page](https://www.nxp.com/products/PCA9570)

## Software Development

* [T-Glass-V3 GitHub repository](https://github.com/Xinyuan-LilyGO/T-Glass-V3)

### Dependent Libraries

* [SensorLib 0.3.3](https://github.com/lewisxhe/SensorsLib)
* [lvgl 8.4.0](https://github.com/lvgl/lvgl/tree/release/v8.4)
* [XPowersLib 0.3.2](https://github.com/lewisxhe/XPowersLib)
* [RadioLib 7.7.1](https://github.com/jgromes/RadioLib)
* [ESP8266Audio 1.9.9](https://github.com/earlephilhower/ESP8266Audio)
* [ESP8266SAM 1.1.0](https://github.com/earlephilhower/ESP8266SAM)
* [arduino-audio-driver 0.2.0](https://github.com/pschatzmann/arduino-audio-driver)

### Factory Firmware

* [Firmware flashing instructions](https://github.com/Xinyuan-LilyGO/T-Glass-V3/blob/master/firmware/README.MD)
* [Factory firmware 0.1.0, 868 MHz](/products/other/t-glass-v3/index/firmware/t-glass-v3-factory-0.1.0-868mhz-20260808_0x0.bin)
* [Factory firmware 0.1.4](/products/other/t-glass-v3/index/firmware/t-glass-v3-factory-0.1.4-20260827_0x0.bin)
* [Factory Astra firmware V1.0](/products/other/t-glass-v3/index/firmware/T-GlassV3.factory-Astra_V1.0-20260930.bin)

## FAQ

### How do I enter download mode manually?

Connect the board over USB-C, hold **BOOT**, press **RST**, release **RST**, then release **BOOT** and upload the sketch. Press **RST** once to leave download mode.

### Why is there no serial port when uploading?

The board uses USB JTAG for uploading. Enable **USB CDC On Boot** for serial output and manual uploads. If the port still does not appear, use the manual download-mode sequence above.

### What should I do when powering from the battery or another external source?

Disable **USB CDC On Boot** so the firmware does not wait for USB access. In PlatformIO, use `-UARDUINO_USB_CDC_ON_BOOT` in `build_flags`.

### What charging-current setting should be used?

The BQ25896 defaults to 2 A. The official library changes it to 200 mA during initialization. If you initialize the charger yourself, set a safe current for the connected battery, preferably no more than half of its capacity in mA.

## Version History

| Version | Release Date | Update Description |
| :-----: | :----------: | :----------------- |
| V1.0 | 2026-09-30 | Initial T-Glass V3 documentation based on the official repository |
