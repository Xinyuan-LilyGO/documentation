---
title: T-Camera-S3
show_source: false
tags: ESP32-S3, Camera, OV2640, OLED, PIR, IoT
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t-camera-s3" />
<SkuBadge sku="H591" />
<SkuBadge sku="H644" />
<SkuBadge sku="H626" />

<ImageGallery :columns="3" :images="[
  { src: '/products/t-camera-series/t-camera-s3/index/image/t-camera-s3-1.jpg', alt: 'T-Camera-S3 dimensions' },
  { src: '/products/t-camera-series/t-camera-s3/index/image/t-camera-s3-2.jpg', alt: 'T-Camera-S3 angled front and back views' },
  { src: '/products/t-camera-series/t-camera-s3/index/image/t-camera-s3-3.jpg', alt: 'T-Camera-S3 front and back views' },
  { src: '/products/t-camera-series/t-camera-s3/index/image/t-camera-s3-info.jpg', alt: 'T-Camera-S3 specifications' },
]" />

## Overview

LILYGO T-Camera-S3 is a compact camera development board based on the **ESP32-S3FN16R8** (dual-core LX7 @ 240 MHz). It is available with an **OV2640 (2MP)**, **fisheye OV2640 (2MP)**, or **OV5640 (5MP)** camera. The board integrates a **0.96-inch SSD1306 OLED** display (128 × 64), an **AS312 PIR** motion sensor, a microphone, and a battery management circuit. With built-in Wi-Fi 802.11 b/g/n and Bluetooth 5.0, the board is well-suited for TinyML computer vision, smart doorbell, motion detection, and edge AI prototyping applications.

## Quick Start

> See the same-directory [Quick Start Guide](quick-start.md) for detailed steps.

<ProductFirmwareFlasher product-id="t-camera-s3" />

### Example Applications

| Example | PlatformIO/Arduino | ESP-IDF | Description |
| :-----: | :----------------: | :-----: | :---------: |
| [LilyGo-Camera-Series](https://github.com/Xinyuan-LilyGO/LilyGo-Camera-Series) | ✓ | | Camera, OLED, PIR, microphone examples |

### PlatformIO

1. Install [Visual Studio Code](https://code.visualstudio.com/) and [Python](https://www.python.org/)
2. Search for and install the **PlatformIO IDE** extension in VS Code
3. Open the `LilyGo-Camera-Series` project folder
4. Open `platformio.ini` and select the T-Camera-S3 environment
5. Click **✓** to compile, connect via USB-C, click **→** to upload

### Arduino

1. Install [Arduino IDE](https://www.arduino.cc/en/software)
2. Install [Arduino ESP32](https://docs.espressif.com/projects/arduino-esp32/en/latest/)
3. In **Tools** → **Board**, configure:

| Arduino IDE Setting | Value |
| :-----------------: | :---: |
| Board | **ESP32S3 Dev Module** |
| Port | Your port |
| USB CDC On Boot | Enable |
| CPU Frequency | 240 MHz (WiFi) |
| Flash Mode | **QIO 80 MHz** |
| Flash Size | **16MB (128Mb)** |
| PSRAM | **OPI PSRAM** |
| Partition Scheme | **16M Flash (3MB APP/9.9MB FATFS)** |
| Upload Mode | **UART0/Hardware CDC** |
| Upload Speed | 921600 |

4. Click **Upload**

### Development Platforms

1. [ESP-IDF](https://www.espressif.com/en/products/sdks/esp-idf)
2. [Arduino IDE](https://www.arduino.cc/en/software)


## Related Videos

<!-- Product promo videos and tutorial videos. -->

## Key Features

- ESP32-S3FN16R8 dual-core LX7 @ 240 MHz, Wi-Fi + Bluetooth 5.0
- OV2640 or fisheye OV2640 camera (2MP, up to 1600 × 1200), or OV5640 camera (5MP, up to 2592 × 1944)
- 0.96-inch SSD1306 OLED display (128 × 64, I2C)
- AS312 PIR motion sensor
- Built-in microphone
- JST battery connector with charging circuit
- Compact form factor with enclosure option
- USB Type-C for power and programming

## Specifications

| Parameter | Value |
| --- | --- |
| SOC | ESP32-S3FN16R8, dual-core LX7 @ 240 MHz |
| Flash | 16 MB |
| PSRAM | 8 MB (OPI) |
| Wireless | Wi-Fi 802.11 b/g/n, Bluetooth 5.0 LE |
| Camera | OV2640/fisheye OV2640 (2MP, up to 1600 × 1200) or OV5640 (5MP, up to 2592 × 1944) |
| Display | 0.96-inch SSD1306 OLED, 128 × 64 |
| PIR Sensor | AS312 |
| Microphone | Built-in I2S microphone |
| Power management | AXP2101 |
| Buttons | BOOT, RESET, POWER |
| USB | 1 × Type-C |
| Battery | JST connector, Li-Po supported |

![T-Camera-S3 Specifications](/products/t-camera-series/t-camera-s3/index/image/t-camera-s3-info.jpg)

## Pinout

<img src="/products/t-camera-series/t-camera-s3/index/image/t-camera-s3-pinout.jpg" alt="T-Camera-S3 Pinout" width=100%>

### Pin Mapping

#### Camera

| OV2640   | XCLK   | SIOD  | SIOC  | VSYNC | HREF   | PCLK   | RESET  | Y2     | Y3     | Y4     | Y5     | Y6     | Y7     | Y8     | Y9    |
| :------: | :----: | :---: | :---: | :---: | :----: | :----: | :----: | :----: | :----: | :----: | :----: | :----: | :----: | :----: | :---: |
| ESP32-S3 | GPIO38 | GPIO5 | GPIO4 | GPIO8 | GPIO18 | GPIO12 | GPIO39 | GPIO14 | GPIO47 | GPIO48 | GPIO21 | GPIO13 | GPIO11 | GPIO10 | GPIO9 |

Y2 through Y9 correspond to Data2 through Data9 in the diagram.

#### OLED Display

| SSD1306  | SDA   | SCL   |
| :------: | :---: | :---: |
| ESP32-S3 | GPIO7 | GPIO6 |

#### PIR Sensor

| AS312    | OUT    |
| :------: | :----: |
| ESP32-S3 | GPIO17 |

#### Microphone

| Microphone | DOUT   | SCLK   | WS     |
| :--------: | :----: | :----: | :----: |
| ESP32-S3   | GPIO41 | GPIO40 | GPIO42 |

#### Power Management

| AXP2101  | SDA   | SCL   | PMU_IRQ |
| :------: | :---: | :---: | :-----: |
| ESP32-S3 | GPIO7 | GPIO6 | GPIO2   |

The SSD1306 and AXP2101 share the I2C bus.

#### Buttons

| Button   | BOOT  |
| :------: | :---: |
| ESP32-S3 | GPIO0 |

## Dimensions

<!-- PCB and enclosure dimension diagrams. -->

## Package Contents

![T-Camera-S3 Package Contents](/products/t-camera-series/t-camera-s3/index/image/package-contents-1.jpg)

## Schematic

<!-- Link to public schematic PDF or image. -->

## Datasheets

<!-- Links to SOC and peripheral datasheets. -->

## Software Development

* [LilyGo-Camera-Series GitHub Repository](https://github.com/Xinyuan-LilyGO/LilyGo-Camera-Series)

### Dependent Libraries

* [esp32-camera](https://github.com/espressif/esp32-camera)
* [Adafruit SSD1306](https://github.com/adafruit/Adafruit_SSD1306)

## FAQ

## Changelog

| Version | Release Date | Update Description |
| :-----: | :----------: | :----------------: |
| T-Camera-S3 V1.0 | 2022-12 | Initial version |
## Product Comparison

| SKU | Camera | Pixels | Key characteristic |
| :--: | :----- | :----: | :---------------- |
| `H591` | OV2640 | 2MP, up to 1600 × 1200 | Standard lens |
| `H644` | Fisheye OV2640 | 2MP, up to 1600 × 1200 | Fisheye lens with a wider field of view and possible barrel distortion near the edges |
| `H626` | OV5640 | 5MP, up to 2592 × 1944 | Higher image resolution |
