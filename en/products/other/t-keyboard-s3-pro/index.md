---
title: T-Keyboard S3 Pro
show_source: false
tags: ESP32-S3, Keyboard, Mechanical, RGB, Multi-screen
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t-keyboard-s3-pro" />
<SkuBadge sku="H734" />
<SkuBadge sku="H734-01" />

<ImageGallery :columns="3" :images="[
  { src: '/products/other/t-keyboard-s3-pro/index/image/t-keyboard-s3-pro-1.jpg', alt: 'Front and back of the T-Keyboard S3 Pro' },
  { src: '/products/other/t-keyboard-s3-pro/index/image/t-keyboard-s3-pro-2.jpg', alt: 'T-Keyboard S3 Pro with four display keys and a rotary encoder' },
  { src: '/products/other/t-keyboard-s3-pro/index/image/t-keyboard-s3-pro-en.jpg', alt: 'T-Keyboard S3 Pro pin diagram' }
]" />

> **Important** — A host keyboard is required. Slave keyboards connect to the host through the magnetic connectors.

## Overview

The T-Keyboard S3 Pro is a **dual-MCU** programmable keyboard for custom shortcuts and media controls. The host draws power over USB Type-C and features **four 0.85-inch GC9107 TFT LCDs** (128 × 128), four hot-swappable mechanical keys, **WS2812C RGB** lighting, a rotary encoder, two QWIIC ports, and four magnetic connectors. You can connect up to six keyboards in total, including the host. The ESP32-S3-WROOM-1 handles graphics and Wi-Fi, while the STM32G030F6P6 processes key presses with low latency. **The host measures 164 × 46 × 42 mm.**

## Quick Start

> See the [Quick Start Guide](quick-start.md) for step-by-step instructions.

> **Recommended:** Use the [T-Keyboard-S3-Pro-Library](library) for a unified driver covering displays, keys, RGB LEDs, and encoder — no manual pin configuration required. See the [Library Guide](library) for installation, quick start, and full API reference.

<ProductFirmwareFlasher product-id="t-keyboard-s3-pro" />

### Example Applications

| Example | PlatformIO/Arduino | ESP-IDF | Description |
| :-----: | :----------------: | :-----: | :---------: |
| [Basic/Displays](https://github.com/Xinyuan-LilyGO/T-Keyboard-S3-Pro-Library/tree/master/examples/Basic/Displays) | ✓ | | Draw on the host's four panels |
| [Basic/Keyboard](https://github.com/Xinyuan-LilyGO/T-Keyboard-S3-Pro-Library/tree/master/examples/Basic/Keyboard) | ✓ | | Read 5 keys with debouncing, mirror on panels |
| [Basic/Encoder](https://github.com/Xinyuan-LilyGO/T-Keyboard-S3-Pro-Library/tree/master/examples/Basic/Encoder) | ✓ | | Rotary encoder position tracking |
| [Basic/RGB](https://github.com/Xinyuan-LilyGO/T-Keyboard-S3-Pro-Library/tree/master/examples/Basic/RGB) | ✓ | | WS2812C LED HSV color sweep |
| [Advanced/MultiBoard](https://github.com/Xinyuan-LilyGO/T-Keyboard-S3-Pro-Library/tree/master/examples/Advanced/MultiBoard) | ✓ | | Multi-board chaining, hot-plug detection |
| [Advanced/BleKeyboard](https://github.com/Xinyuan-LilyGO/T-Keyboard-S3-Pro-Library/tree/master/examples/Advanced/BLEKeyboard) | ✓ | | BLE HID keyboard with media keys |
| [Advanced/Buddy](https://github.com/Xinyuan-LilyGO/T-Keyboard-S3-Pro-Library/tree/master/examples/Advanced/Claude-Desktop-Buddy) | ✓ | | Claude desktop companion with 4-panel UI |

### PlatformIO

1. Install [Visual Studio Code](https://code.visualstudio.com/) and [Python](https://www.python.org/)
2. Search for and install the **PlatformIO IDE** extension in VS Code
3. Clone the [T-Keyboard-S3-Pro](https://github.com/Xinyuan-LilyGO/T-Keyboard-S3-Pro) repository
4. Open `platformio.ini` and under `[platformio]` uncomment the desired environment
5. Click **✓** to compile, click **→** to upload

### Arduino

1. Install [Arduino IDE](https://www.arduino.cc/en/software)
2. Add ESP32 boards URL: `https://espressif.github.io/arduino-esp32/package_esp32_index.json`
3. Install the **T-Keyboard-S3-Pro** library and its dependencies (see [Dependent Libraries](#dependent-libraries) below)
4. In **Tools** → **Board**, configure (for ESP32-S3 host device):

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
| Flash Size | **16MB (128Mb)** |
| Core Debug Level | None |
| Partition Scheme | **Default (6.25MB APP/3.43MB SPIFFS)** |
| PSRAM | **OPI PSRAM** |
| Arduino Runs On | Core 1 |
| Events Run On | Core 1 |

5. Click **Upload**

> For STM32G030 slave device firmware, use **STM32CubeMX** + **ARM Keil μVision5** or **STM32CubeProgrammer**. See the [repository](https://github.com/Xinyuan-LilyGO/T-Keyboard-S3-Pro/tree/stm32cubeg0-firmware-package_V1.6.2) for details.

### Development Platforms

1. [PlatformIO](https://platformio.org/)
2. [Arduino IDE](https://www.arduino.cc/en/software)
3. STM32CubeMX + ARM Keil μVision5 (for STM32 co-processor)


## Related Videos

- [Introducing the T-Keyboard S3 Pro programmable keyboard](https://www.youtube.com/watch?v=SFlroZCgJVw)
- [How to customize the keys on T-Keyboard S3 Pro](https://www.youtube.com/watch?v=jZla6naLzik)

## Key Features

- ESP32-S3-WROOM-1 (R8) @ 240 MHz, 16 MB Flash, 8 MB OPI PSRAM, Wi-Fi + BT 5.0
- 4 × 0.85-inch GC9107 TFT (128 × 128), 4 × hot-swappable mechanical keys, WS2812C RGB
- STM32G030F6P6 co-processor, rotary encoder, 2 × QWIIC, magnetic expansion (up to 6 devices)

## Specifications

| Feature | Specification |
| :------------------------------: | :------------------------------: |
| Main MCU | ESP32-S3-WROOM-1 (R8) @ Dual-core LX7 |
| Main Flash | 16 MB |
| Main PSRAM | 8 MB (OPI) |
| Co-processor | STM32G030F6P6 |
| Co-processor Flash | 64 KB |
| Co-processor SRAM | 8 KB |
| Wi-Fi | 2.4 GHz 802.11 b/g/n |
| Bluetooth | Bluetooth 5.0 LE |
| Display | 4 × 0.85-inch GC9107 TFT, 128 × 128 (SPI) |
| Keys | 4 × hot-swappable mechanical keys + rotary encoder |
| RGB | WS2812C |
| Storage | TF card |
| USB | 1 × Type-C |
| Expansion | 2 × QWIIC + 4 × magnetic interface |
| Buttons | RESET + BOOT |
| Dimensions | 164 × 46 × 42 mm |

## Pinout

<img src="/products/other/t-keyboard-s3-pro/index/image/t-keyboard-s3-pro-en.jpg" alt="T-Keyboard S3 Pro pin diagram" width=100%>

### Pin Mapping

#### STM32 Coprocessor

| STM32 Slave | I2C SDA | I2C SCL |
| :------: | :----: | :----: |
| ESP32-S3 | GPIO42 | GPIO2 |

#### Displays

| GC9107 | LCD MOSI | LCD SCLK | LCD DC | LCD RST | LCD BL | LCD CS1 | LCD CS2 | LCD CS3 | LCD CS4 | LCD CS5 |
| :------: | :----: | :----: | :----: | :----: | :----: | :----: | :----: | :----: | :----: | :----: |
| ESP32-S3 | GPIO40 | GPIO41 | GPIO39 | GPIO38 | GPIO1 |     |     |     |     |     |
| STM32    |       |       |       |       |       | PA4    | PA11    | PB0    | PA6    | PA5    |

All displays share MOSI, SCLK, DC, RST, and BL, so a reset affects every display at once. The STM32 uses a separate CS line to select each display for updates. On the host keyboard, a rotary encoder occupies the fifth display position.

#### Keys

| KEY      | KEY1   | KEY2   | KEY3   | KEY4   | KEY5   |
| :------: | :----: | :----: | :----: | :----: | :----: |
| ESP32-S3 |        |        |        |        | GPIO0  |
| STM32    | PA1    | PA0    | PC15   | PB4    | PA12   |

On the host keyboard, the encoder push button (KEY5) doubles as the ESP32-S3 BOOT button. **Enable the internal pull-up** when reading the button.

#### Rotary Encoder

| Encoder | A | B |
| :------: | :----: | :----: |
| ESP32-S3 | GPIO4 | GPIO5 |

#### RGB LED

| WS2812 | DATA |
| :------: | :----: |
| STM32 | PA7 |

#### QWIIC (UART)

| QWIIC | TX | RX |
| :------: | :----: | :----: |
| ESP32-S3 | GPIO43 | GPIO44 |

#### QWIIC (I2C)

| QWIIC | SDA | SCL |
| :------: | :----: | :----: |
| ESP32-S3 | GPIO6 | GPIO7 |

## Dimensions

<img src="/products/other/t-keyboard-s3-pro/index/image/t-keyboard-s3-pro-dimensions.jpg" alt="T-Keyboard S3 Pro dimensions" width=100%>

## Package Contents

- T-Keyboard S3 Pro
  - 1 × T-Keyboard S3 Pro
  - 1 × USB Type-C data cable (1 m, 180° swivel connector)

  ![T-Keyboard S3 Pro host keyboard and USB Type-C cable](/products/other/t-keyboard-s3-pro/index/image/package-contents-1.jpg)

- Slave Keyboard

  ![Slave Keyboard with five display keys](/products/other/t-keyboard-s3-pro/index/image/package-contents-2.jpg)

## Schematic

* [T-Keyboard-S3-Pro MCU V1.1](/products/other/t-keyboard-s3-pro/index/hardware/SCH_T-Keyboard-S3-Pro_MCU_V1.1.pdf)
* [T-Keyboard-S3-Pro Keyboard V1.1](/products/other/t-keyboard-s3-pro/index/hardware/SCH_T-Keyboard-S3-Pro_Keyboard_V1.1.pdf)
* [T-Keyboard-S3-Pro Magnet Female V1.0](/products/other/t-keyboard-s3-pro/index/hardware/SCH_T-Keyboard-S3-Pro_Magnet_Female_V1.0.pdf)
* [T-Keyboard-S3-Pro Magnet Male V1.0](/products/other/t-keyboard-s3-pro/index/hardware/SCH_T-Keyboard-S3-Pro_Magnet_Male_V1.0.pdf)

## Datasheets

* [ESP32-S3-WROOM-1 Datasheet](/datasheet/esp32-s3-wroom-1_wroom-1u_datasheet_en.pdf)
* [STM32G030F6P6 Datasheet](/datasheet/stm32g030f6.pdf)
* [GC9107 Datasheet](/datasheet/GC9107_DataSheet_V1.2.pdf)

## Software Development

* [T-Keyboard-S3-Pro GitHub Repository](https://github.com/Xinyuan-LilyGO/T-Keyboard-S3-Pro)
* [T-Keyboard-S3-Pro-Library GitHub Repository](https://github.com/Xinyuan-LilyGO/T-Keyboard-S3-Pro-Library)
* [Claude Desktop Buddy with T-Keyboard S3 Pro](claude-desktop-buddy.md)

### Dependent Libraries

* [T-Keyboard-S3-Pro-Library](https://github.com/Xinyuan-LilyGO/T-Keyboard-S3-Pro-Library)
* [ButtonSense](https://github.com/lbuque/ButtonSense)

## FAQ

* **Q. Why does my board keep failing to upload programs?**
  A. Hold **BOOT** and press **RST** once, release RST while still holding BOOT, then start the upload.

* **Q. How to expand slave devices?**
  A. Connect via magnetic interfaces. Maximum 6 devices in a 2×3 grid (1 on each side, max 2 downward). Reduce LED brightness to 10 when using multiple devices.

* **Q. Which switch types are supported?**
  A. Hot-swappable mechanical switches using Kailh connectors with 6.35 mm pin spacing. Choose switches with center openings (spacing > 7 mm) to accommodate the ribbon cable.

* **Q. What are the advantages of the dual-MCU architecture?**
  A. ESP32-S3 handles complex graphics and wireless, while STM32 ensures low-latency real-time key input.

## Changelog

| Version | Release Date | Update Description |
| :-----: | :----------: | :----------------: |
| T-Keyboard-S3-Pro MCU V1.1 | 2024-09-05 | Initial version |
| T-Keyboard-S3-Pro Keyboard V1.1 | 2024-09-05 | Initial version |
