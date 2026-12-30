---
title: T-Glass
show_source: false
tags: ESP32-S3, AMOLED, Wearable, BHI260AP, Smart Glasses
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t-glass" />
<SkuBadge sku="H715" />
<ImageGallery :columns="3" :images="[
  { src: '/products/other/t-glass/index/image/t-glass-1.jpg', alt: 'T-Glass front view' },
  { src: '/products/other/t-glass/index/image/t-glass-2.jpg', alt: 'T-Glass physical image' },
  { src: '/products/other/t-glass/index/image/t-glass-pin-en.jpg', alt: 'T-Glass pin diagram' }
]" />

## Overview

T-Glass is a smart wearable development board based on **ESP32-S3 FN4R2** (4 MB Flash, 2 MB QSPI PSRAM). Features a **1.1-inch JD9613 LTPS AMOLED** (294 × 126, visible 126 × 126), **BHI260AP** AI motion sensor, **PCF85063A** RTC, microphone, vibration motor, side touch button, side power switch, and 2 × QWIIC interfaces. Sleep current ~300 µA, touch button wakeup. 3.7 V lithium polymer battery. Suitable for smart glasses, motion tracking, and wearable notification devices. The same code repository also covers T-Wristband.

## Quick Start

> See the same-directory [Quick Start Guide](quick-start.md) for detailed steps.

<ProductFirmwareFlasher product-id="t-glass" />

### Example Applications

| Example | PlatformIO/Arduino | ESP-IDF | Description |
| :-----: | :----------------: | :-----: | :---------: |
| [GlassFactory](https://github.com/Xinyuan-LilyGO/LilyGO-T-Wristband-and-T-Glass) | ✓ | | Factory test |
| [Glass6DoF](https://github.com/Xinyuan-LilyGO/LilyGO-T-Wristband-and-T-Glass) | ✓ | | 6-DoF motion sensing |
| [GlassDeepSleep](https://github.com/Xinyuan-LilyGO/LilyGO-T-Wristband-and-T-Glass) | ✓ | | Deep sleep with wakeup |
| [GlassHelloWorld](https://github.com/Xinyuan-LilyGO/LilyGO-T-Wristband-and-T-Glass) | ✓ | | Hello World display |
| [GlassRtcAlarm](https://github.com/Xinyuan-LilyGO/LilyGO-T-Wristband-and-T-Glass) | ✓ | | RTC alarm example |
| [GlassVoiceActivityDetection](https://github.com/Xinyuan-LilyGO/LilyGO-T-Wristband-and-T-Glass) | ✓ | | Voice activity detection |

### PlatformIO

1. Install [Visual Studio Code](https://code.visualstudio.com/) and [Python](https://www.python.org/)
2. Search for and install the **PlatformIO IDE** extension in VS Code
3. Clone the [LilyGO-T-Wristband-and-T-Glass](https://github.com/Xinyuan-LilyGO/LilyGO-T-Wristband-and-T-Glass) repository
4. Open `platformio.ini`, remove the `;` from the desired `src_dir = examples/Glass` or `examples/GlassV2` line (keep only one active)
5. Click **✓** to compile, click **→** to upload

### Arduino

1. Install [Arduino IDE](https://www.arduino.cc/en/software)
2. Add ESP32 boards URL: `https://espressif.github.io/arduino-esp32/package_esp32_index.json`
3. In **Library Manager**: install `LilyGO T-Wristband and T-Glass`, `lvgl v8.4.0`, `SensorLib v0.1.8`
4. In **Tools** → **Board**, configure:

| Arduino IDE Setting | Value |
| :-----------------: | :---: |
| Board | **ESP32S3 Dev Module** |
| Upload Speed | 921600 |
| USB Mode | **Hardware CDC and JTAG** |
| USB CDC On Boot | Enabled |
| USB Firmware MSC On Boot | Disabled |
| USB DFU On Boot | Disabled |
| CPU Frequency | 240 MHz (WiFi) |
| Flash Mode | **QIO 80 MHz** |
| Flash Size | **4MB (32Mb)** |
| Core Debug Level | None |
| Partition Scheme | **Default 4MB with spiffs (1.2MB APP/1.5MB SPIFFS)** |
| PSRAM | **QSPI PSRAM** |
| Arduino Runs On | Core 1 |
| Events Run On | Core 1 |

5. Click **Upload**

### Development Platforms

1. [PlatformIO](https://platformio.org/)
2. [Arduino IDE](https://www.arduino.cc/en/software)
3. [MicroPython](https://micropython.org/)


## Related Videos

- [Getting started with T-Glass](https://www.youtube.com/watch?v=rgEPRtPb2PQ)
- [T-Glass exploration edition and its prism display](https://www.youtube.com/watch?v=7bza881G9mA)

## Key Features

- ESP32-S3 FN4R2 @ 240 MHz, 4 MB Flash, 2 MB QSPI PSRAM, Wi-Fi + BT 5.0
- 1.1-inch JD9613 LTPS AMOLED, 294 × 126 px (visible 126 × 126)
- BHI260AP AI motion sensor, PCF85063A RTC
- Microphone, vibration motor, side touch button, side power switch
- Sleep current ~300 µA (touch button wakeup), 2 × QWIIC

## Specifications

| Feature | Specification |
| :------------------------------: | :------------------------------: |
| MCU | ESP32-S3 FN4R2 @ 240 MHz |
| Flash | 4 MB |
| PSRAM | 2 MB (QSPI) |
| Wi-Fi | 2.4 GHz 802.11 b/g/n |
| Bluetooth | Bluetooth 5.0 LE |
| Display | 1.1-inch JD9613 LTPS AMOLED, 294 × 126 (visible 126 × 126) |
| Motion Sensor | BHI260AP (AI smart 6-DoF) |
| Touch | Side touch button |
| RTC | PCF85063A |
| Audio | Microphone (MIC_CLOCK/MIC_DATA) |
| Vibration | Vibration motor |
| Battery | 3.7 V lithium polymer |
| Sleep Current | ~300 µA |
| USB | 1 × Type-C |
| Expansion | 2 × QWIIC (4-pin) |
| Buttons | RESET + BOOT + side power switch |
| Dimensions | 140 × 67 × 111 mm |

## Pinout

<img src="/products/other/t-glass/index/image/t-glass-pin-en.jpg" alt="T-Glass pin diagram" width=100%>

### Pin Mapping

#### IMU

| BHI260AP | IRQ    | CS     | SCK    | MISO   | MOSI   | RST    | EN     |
| :------: | :----: | :----: | :----: | :----: | :----: | :----: | :----: |
| ESP32-S3 | GPIO37 | GPIO36 | GPIO35 | GPIO34 | GPIO33 | GPIO47 | GPIO48 |

The diagram labels two pins BHI_MOSI. The driver header `LilyGo_Wristband.h` assigns MOSI to GPIO33 and **BHI_EN** to GPIO48.

#### RTC

| PCF85063A | SDA   | SCL   | IRQ   |
| :-------: | :---: | :---: | :---: |
| ESP32-S3  | GPIO9 | GPIO8 | GPIO7 |

#### Buttons

| Button   | Touch  | BOOT  |
| :------: | :----: | :---: |
| ESP32-S3 | GPIO14 | GPIO0 |

#### Vibration Motor

| Motor    | EN     |
| :------: | :----: |
| ESP32-S3 | GPIO38 |

#### Battery Measurement

| Battery  | ADC    |
| :------: | :----: |
| ESP32-S3 | GPIO13 |

#### Display

| AMOLED   | DC     | CS     | SCK    | RST    | MOSI   |
| :------: | :----: | :----: | :----: | :----: | :----: |
| ESP32-S3 | GPIO21 | GPIO17 | GPIO15 | GPIO18 | GPIO16 |

#### Microphone

| Microphone | CLOCK | DATA  |
| :--------: | :---: | :---: |
| ESP32-S3   | GPIO6 | GPIO5 |

## Dimensions

<img src="/products/other/t-glass/index/image/t-glass-dimensions.jpg" alt="T-Glass dimensions" width=100%>

## Package Contents

- 1 × prism


![Packaging contents image 1](/products/other/t-glass/index/image/package-contents-1.jpg)

![Packaging contents image 2](/products/other/t-glass/index/image/package-contents-2.jpg)

## Schematic

* [T-Glass / T-Wristband Schematic](/products/other/t-glass/index/hardware/LilyGO-T-Wristband-and-T-Glass.pdf)

## Datasheets

* [ESP32-S3 Datasheet](/datasheet/esp32-s3_datasheet_en.pdf)

## Software Development

* [LilyGO-T-Wristband-and-T-Glass GitHub Repository](https://github.com/Xinyuan-LilyGO/LilyGO-T-Wristband-and-T-Glass)

### Dependent Libraries

* [SensorLib v0.1.8](https://github.com/lewisxhe/SensorsLib)
* [lvgl v8.4.0](https://github.com/lvgl/lvgl/tree/release/v8.4)
* [MadgwickAHRS](https://github.com/arduino-libraries/MadgwickAHRS)

## FAQ

* **Q. Why does my board keep failing to upload programs?**
  A. Hold **BOOT** and press **RST** once, release RST while still holding BOOT, then start the upload.

* **Q. Screen display does not support rotation?**
  A. The JD9613 display RAM is only half the screen size and does not support rotation. Use `amoled.setRotation(0)` or `amoled.setRotation(2)` for vertical orientation.

* **Q. No serial output when powered by battery?**
  A. Disable `USB_CDC_ON_BOOT` when using battery power: in Arduino Tools set **USB CDC On Boot → Disabled**, or add `-UARDUINO_USB_CDC_ON_BOOT` in PlatformIO `build_flags`.

## Changelog

| Version | Release Date | Update Description |
| :-----: | :----------: | :----------------: |
| T-Glass V1 | — | Initial version |
| T-Glass V2 | — | Modified reflective prism version |
