---
title: T-Bao
show_source: false
tags: K210, ESP32, AI, Camera, Touch Screen, IoT
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t-bao" />
<SkuBadge sku="H430-01" />

<ImageGallery :columns="3" :images="[
  { src: '/products/other/t-bao/index/image/t-bao-1.jpg', alt: 'T-Bao front view' },
  { src: '/products/other/t-bao/index/image/t-bao-2.jpg', alt: 'T-Bao physical image' },
  { src: '/products/other/t-bao/index/image/t-bao.jpg', alt: 'T-Bao pin diagram' }
]" />

## Overview

T-Bao is an open-source AIoT terminal based on the ESP32-D0WDQ6-V3 and K210 RISC-V AI chip. It deeply integrates the K210 RISC-V AI chip with its KPU neural network processor and the ESP32 dual-core Wi-Fi/BLE communication module. The device includes an OV2640 2-megapixel camera with 180° rotation adjustment and an ST7789V 1.54-inch IPS touch screen with a 240 × 240 resolution. The display is driven by the K210 side, while the ESP32 communicates with the K210 over UART and does not connect to the display directly. It also includes a MAX98357A I2S digital power amplifier, an MSM261S microphone array, AXP202 intelligent power management, an MPU6050 six-axis sensor, TF card storage, and magnetic expansion interfaces. T-Bao is suitable for industrial vision detection, smart security, AIoT terminals, and educational robots.

## Quick Start

> See the same-directory [Quick Start Guide](quick-start.md) for detailed steps.

<ProductFirmwareFlasher product-id="t-bao" />

### Example Applications

| Application | K210 Firmware | ESP32 Firmware | Model File |
| :------ | :------: | :-------: | :------- |
| Direction Recognition | maixpy_twatch_v0.6.2-75_dirty.bin | ESP32_AT_Firmware_UART1_SGPIO.bin | Identify_Direction_model.kmodel |
| Face Recognition | maixpy_twatch_v0.6.2-75_dirty.bin | ESP32_AT_Firmware_UART1_SGPIO.bin | face_model_at_0x300000.kfpkg |
| Speech Recognition | maixpy_v0.6.2_minimum_speech.bin | ESP32_AT_Firmware_UART1_SGPIO.bin | maix_asr_2900k_0x500000.kmodel |

### K210 Firmware Flashing

1. Download the latest firmware [MaixPy Firmware](https://cn.dl.sipeed.com/MAIX/MaixPy/release/master)
2. Download the flashing tool [kflash_gui](https://cn.dl.sipeed.com/shareURL/MAIX/tools)
3. Select the corresponding firmware and model files for flashing

> **Note** Speech recognition requires writing the model file `maix_asr_2900k_0x500000.kmodel` to address `0x500000` before flashing the firmware.

### Model Training

Use [Maixhub](https://maixhub.com/) to train your own models. Prepare a training dataset, upload it, and train the model without setting up a training environment or writing code. After training, upload `main.py` and the `.kmodel` file from the compressed package to the SD card and run it.

### PlatformIO

<!-- Pending verification. Add the PlatformIO configuration or mark it as not applicable. -->

### Arduino

<!-- Pending verification. Add the Arduino configuration or mark it as not applicable. -->

### Development Platforms

1. [Arduino IDE](https://www.arduino.cc/en/software) — ESP32 development
2. [MaixPy IDE](https://dl.sipeed.com/shareURL/MAIX/MaixPy/ide) — K210 development
3. [ESP-IDF](https://www.espressif.com/en/products/sdks/esp-idf) — ESP32 advanced development
4. [MicroPython](https://docs.micropython.org/en/latest/) — Script development

## Related Videos

- [T-Bao product video](https://www.youtube.com/watch?v=Qd6laVRK1wk)
- [How to start T-Bao with factory firmware](https://www.youtube.com/watch?v=vCzTFDb4YZ0)
- [T-Bao servo structure for desktop movement](https://www.youtube.com/watch?v=nNoduyU8oNE)

## Key Features

- K210 RISC-V dual-core 64-bit AI chip, 400 MHz, 8 MB SRAM, with a built-in KPU neural network processor
- ESP32-D0WDQ6-V3 with 16 MB Flash, 8 MB PSRAM, Wi-Fi, Bluetooth 4.2, and BLE
- 1.54-inch ST7789V IPS touch screen (240 × 240), driven by the K210 side
- OV2640 2-megapixel camera with 180° rotation adjustment
- MAX98357A I2S power amplifier and MSM261S microphone array
- AXP202 PMU, MPU6050 six-axis sensor, and DRV8833 motor driver

## Specifications

| Component | Description |
| :--: | :--: |
| AI Chip | K210 RISC-V dual-core 64-bit, 400 MHz |
| Main MCU | ESP32-D0WDQ6-V3 dual-core LX6, 240 MHz |
| Flash | 16 MB |
| PSRAM | 8 MB |
| Display | 1.54-inch ST7789V IPS touch screen (240 × 240), driven by the K210 side |
| Camera | OV2640 (2 megapixels, 180° rotation) |
| Audio | MAX98357A I2S power amplifier and MSM261S microphone array |
| Sensor | MPU6050 six-axis sensor |
| Power Management | AXP202 PMU |
| Motor Driver | DRV8833 |
| Storage | TF card |
| Wireless | Wi-Fi 802.11b/g/n, Bluetooth 4.2, and BLE |
| USB | 1 × Type-C |
| Buttons | RST, BOOT, rotary knob, and 4 screen buttons |
| Expansion Interfaces | 2 × QWIIC and 4 × magnetic interfaces |
| Dimensions | Base 53 × 64 × 35 mm, body 22 × 43 mm, camera 5.5 × 25 mm |

## Pinout

<img src="/products/other/t-bao/index/image/t-bao.jpg" alt="T-Bao pin diagram" width=100%>

### Pin Mapping

#### Interprocessor UART

| UART  | TX     | RX     |
| :---: | :----: | :----: |
| K210  | GPIO6  | GPIO7  |
| ESP32 | GPIO26 | GPIO25 |

TX and RX are labeled from the K210 side, as defined in `demo_esp32_at_uart.py`.

#### Interprocessor SPI

| SPI   | CS     | MISO   | SCLK   | MOSI   | RDY   | RST   |
| :---: | :----: | :----: | :----: | :----: | :---: | :---: |
| K210  | GPIO25 | GPIO26 | GPIO27 | GPIO28 | GPIO9 | GPIO8 |
| ESP32 | GPIO5  | GPIO23 | GPIO18 | GPIO14 | GPIO4 | EN    |

The K210 shares GPIO26, GPIO27 and GPIO28 with the TF card. GPIO8 connects to ESP32 EN to reset the ESP32.

#### Speaker

| MAX98357A | I2S_WS | I2S_DA | I2S_BCK |
| :-------: | :----: | :----: | :-----: |
| K210      | GPIO33 | GPIO34 | GPIO35  |

#### Microphone

| MSM261S | MIC_BCK | MIC_WS | MIC_DAT |
| :-----: | :-----: | :----: | :-----: |
| K210    | GPIO18  | GPIO19 | GPIO20  |

#### Display

| ST7789V | TFT_CS | TFT_DC | TFT_RST | TFT_WR | TFT_BL |
| :-----: | :----: | :----: | :-----: | :----: | :----: |
| K210    | GPIO36 | GPIO38 | GPIO37  | GPIO39 | GPIO17 |

#### Touch

| FT62XX | I2C SDA | I2C SCL |
| :----: | :-----: | :-----: |
| K210   | GPIO31  | GPIO30  |

The touch controller, AXP202, MPU6050 and PCF8563 share the I2C bus.

#### Camera

| OV2640 | DVP_RST | DVP_VSYNC | DVP_PWDN | DVP_HYNC | DVP_XCLK | DVP_PCLK | DVP_SDA | DVP_SCL |
| :----: | :-----: | :-------: | :------: | :------: | :------: | :------: | :-----: | :-----: |
| K210   | GPIO42  | GPIO43    | GPIO44   | GPIO45   | GPIO46   | GPIO47   | GPIO40  | GPIO41  |

#### TF Card

| microSD | SPI_MOSI | SPI_SCLK | SPI_MISO | TF_CS  |
| :-----: | :------: | :------: | :------: | :----: |
| K210    | GPIO28   | GPIO27   | GPIO26   | GPIO29 |

#### Power Management

| AXP202 | I2C SDA | I2C SCL | I2C IRQ |
| :----: | :-----: | :-----: | :-----: |
| K210   | GPIO31  | GPIO30  | GPIO32  |

#### IMU

| MPU6050 | I2C SDA | I2C SCL |
| :-----: | :-----: | :-----: |
| K210    | GPIO31  | GPIO30  |

#### RTC

| PCF8563 | I2C SDA | I2C SCL |
| :-----: | :-----: | :-----: |
| K210    | GPIO31  | GPIO30  |

## Dimensions

<img src="/products/other/t-bao/index/image/t-bao-dimensions.jpg" alt="T-Bao dimensions" width=100%>

## Package Contents

- 1 × T-Bao
- 1 × downloader
- 1 × Type-C cable

![Packaging contents image 1](/products/other/t-bao/index/image/package-contents-1.jpg)

## Schematic

* [T-Bao Schematic](/products/other/t-bao/index/hardware/K210_Main.pdf)

## Datasheets

* [K210 Datasheet (offline edition)](/datasheet/Kendryte_K210_Datasheet_V0.1.5_en.pdf)
* [ESP32 Datasheet](/datasheet/esp32_datasheet_en.pdf)
* [OV2640 Datasheet](/datasheet/OV2640-DATASHEET.pdf)
* [ST7789V Datasheet](/datasheet/ST7789V.pdf)

## Software Development

* [LilyGo-K210-Script GitHub Repository](https://github.com/Xinyuan-LilyGO/LilyGo-K210-Script)
* [MaixPy Documentation](https://docs.micropython.org/en/latest/)
* [MaixHub Model Training](https://maixhub.com/)

### Dependency Libraries

* [MaixPy](https://github.com/sipeed/MaixPy) — K210 development framework
* [LVGL](https://lvgl.io/) — Embedded graphics library
* [Adafruit_Sensor](https://github.com/adafruit/Adafruit_Sensor)

## FAQ

* **Q. How do K210 and ESP32 communicate?**<br>
  A. Communication is through UART serial port, with K210 as the AI processor and ESP32 as the main controller and communication module.

* **Q. The camera is not working properly?**<br>
  A. Check the camera ribbon cable connection, ensure that the camera module is inserted correctly, and check the power supply.

* **Q. Is speech recognition inaccurate?**<br>
  A. Use the device in a quiet environment, make sure the microphone is not blocked, and try training the model again.

* **Q. The SD card is not recognized?**<br>
  A. Refer to the SD card installation diagram in the Pinout section, ensure that the card is inserted correctly, and format it as FAT32.

## Changelog

| Version | Update date | Update description |
| :-----: | :---------: | :---------------- |
| T-Bao_V1.0 | — | Initial version of the K210 + ESP32 dual-core AIoT terminal |
