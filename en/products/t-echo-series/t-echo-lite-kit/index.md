---
title: T-Echo Lite Kit
show_source: false
tags: LoRa, nRF52840, E-Paper, Keyboard, Audio, GPS, IMU, Low Power, Meshtastic
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t-echo-lite-kit" />
<SkuBadge sku="K279" />

<ImageGallery :columns="3" :images="[
  { src: '/products/t-echo-series/t-echo-lite-kit/index/image/t-echo-lite-kit-1.jpg', alt: 'T-Echo Lite Kit front view' },
  { src: '/products/t-echo-series/t-echo-lite-kit/index/image/t-echo-lite-kit-2.jpg', alt: 'T-Echo Lite Kit back view' },
]" />

## Overview

T-Echo Lite Kit is the T-Echo Lite mainboard combined with the **KeyShield** accessory baseboard. The KeyShield adds a 5×4 physical keyboard (TCA8418), ES8311 audio codec with speaker and earphone jack, AW21009QNR keyboard backlight, and a vibration motor — plus optional GPS (L76K) and IMU (ICM20948) sockets. The combination provides a complete portable communication terminal built on the **nRF52840** with LoRa SX1262, 1.22-inch e-paper display, and ultra-low deep-sleep power consumption.

## Quick Start

> See the same-directory [Quick Start Guide](quick-start.md) for detailed steps.

<ProductFirmwareFlasher />

### Firmware Flash

#### Using LILYGO Spark (Recommended)

Download [LILYGO Spark](https://lilygo.cc/en-us/pages/lilygo-spark), search for `T-Echo Lite Kit`, and flash the firmware directly.

#### PlatformIO

1. Install [Visual Studio Code](https://code.visualstudio.com/) and [Python](https://www.python.org/)
2. Search for and install the **PlatformIO IDE** extension in VS Code
3. Open the T-Echo-Lite project folder
4. Open `platformio.ini`, uncomment the example you want under `[platformio]` → `default_envs`
5. If first time: run `python t-echo-lite_v1.0.0_setup.py` from the `tool/win10 vscode platformio start` folder to install the board
6. Click **✓** to compile, connect the board, click **→** to upload

#### Arduino

1. Install [Arduino IDE](https://www.arduino.cc/en/software)
2. In Preferences, add `https://www.adafruit.com/package_adafruit_index.json` to **Additional Board Manager URLs**
3. In Board Manager, install **Adafruit nRF52**
4. Copy library folders from the project `libraries` directory to your Arduino Sketchbook libraries folder
5. In **Tools** → **Board**, select **Nordic nRF52840 DK**
6. Enter DFU boot mode: press and release RST, wait for LED1 to light, then press and release RST again. LED1 will dim then brighten — DFU mode is active.
7. Click **✓** to compile, then **→** to upload

### Example Applications

#### T-Echo-Lite Examples

| Example | Support | Description |
| :-----: | :-----: | :---------: |
| [Battery_Measurement](https://github.com/Xinyuan-LilyGO/T-Echo-Lite/tree/main/examples/T-Echo-Lite/Battery_Measurement) | ✓ | Battery voltage reading |
| [BLE_Uart](https://github.com/Xinyuan-LilyGO/T-Echo-Lite/tree/main/examples/T-Echo-Lite/BLE_Uart) | ✓ | BLE UART communication |
| [Display](https://github.com/Xinyuan-LilyGO/T-Echo-Lite/tree/main/examples/T-Echo-Lite/Display) | ✓ | E-Paper display |
| [GPS](https://github.com/Xinyuan-LilyGO/T-Echo-Lite/tree/main/examples/T-Echo-Lite/GPS) | ✓ | GPS positioning |
| [ICM20948](https://github.com/Xinyuan-LilyGO/T-Echo-Lite/tree/main/examples/T-Echo-Lite/ICM20948) | ✓ | IMU sensor |
| [SX126x_PingPong](https://github.com/Xinyuan-LilyGO/T-Echo-Lite/tree/main/examples/T-Echo-Lite/SX126x_PingPong) | ✓ | LoRa ping-pong |
| [Sleep_Wake_Up](https://github.com/Xinyuan-LilyGO/T-Echo-Lite/tree/main/examples/T-Echo-Lite/Sleep_Wake_Up) | ✓ | Deep sleep & wake |
| [Original_Test](https://github.com/Xinyuan-LilyGO/T-Echo-Lite/tree/main/examples/T-Echo-Lite/Original_Test) | ✓ | Factory test |

#### T-Echo-Lite-KeyShield Examples

| Example | Support | Description |
| :-----: | :-----: | :---------: |
| [aw21009qnr](https://github.com/Xinyuan-LilyGO/T-Echo-Lite/tree/main/examples/T-Echo-Lite-KeyShield/aw21009) | ✓ | Keyboard backlight |
| [aw86224](https://github.com/Xinyuan-LilyGO/T-Echo-Lite/tree/main/examples/T-Echo-Lite-KeyShield/aw86224) | ✓ | Vibration motor |
| [es8311](https://github.com/Xinyuan-LilyGO/T-Echo-Lite/tree/main/examples/T-Echo-Lite-KeyShield/es8311) | ✓ | Speaker / microphone |
| [tca8418](https://github.com/Xinyuan-LilyGO/T-Echo-Lite/tree/main/examples/T-Echo-Lite-KeyShield/tca8418) | ✓ | Keyboard |
| [original_test](https://github.com/Xinyuan-LilyGO/T-Echo-Lite/tree/main/examples/T-Echo-Lite-KeyShield/general_test) | ✓ | Factory test |

### PlatformIO

<!-- Pending verification: add the PlatformIO configuration or mark this platform not applicable. -->

### Arduino

<!-- Pending verification: add the Arduino configuration or mark this platform not applicable. -->

### Development Platforms

<!-- Pending verification: list supported development platforms or mark them not applicable. -->


## Related Videos

- [From T-Echo Lite Core to T-Echo Lite Keyboard](https://www.youtube.com/watch?v=7Lnb_8jzAKY)

## Key Features

- nRF52840 ARM Cortex-M4 @ 64 MHz, Bluetooth 5.0, 256 kB RAM, 1 MB Flash
- SX1262 LoRa (400–520 MHz / 830–945 MHz), SPI
- 1.22-inch GDEM0122T61 E-Paper display (176 × 192), driver SSD1681
- 5×4 physical keyboard via TCA8418 keyboard controller (I2C)
- AW21009QNR keyboard backlight (I2C)
- ES8311 audio codec — speaker + earphone jack (I2C + I2S)
- Vibration motor (I2C)
- Optional ICM20948 9-axis IMU (I2C)
- Optional L76K GNSS module (UART)
- Key button (GPIO0.24)
- Deep sleep power consumption: 2–10 µA minimum

## Specifications

| Parameter | Value |
| :-------: | :---: |
| MCU | nRF52840, ARM Cortex-M4 @ 64 MHz |
| RAM | 256 kB |
| Flash (MCU) | 1 MB |
| Bluetooth | Bluetooth 5.0 |
| LoRa | SX1262, 400–520 MHz / 830–945 MHz |
| Display | 1.22-inch GDEM0122T61 E-Paper, 176 × 192 |
| Keyboard | TCA8418 (5×4), I2C 0x34 |
| Keyboard Backlight | AW21009QNR, I2C |
| Audio | ES8311, I2C 0x34 |
| IMU (optional) | ICM20948, I2C |
| GNSS (optional) | L76K, UART |
| Deep Sleep | 2–10 µA |

<img src="/products/t-echo-series/t-echo-lite-kit/index/image/t-echo-lite-kit-info.jpg" alt="T-Echo Lite Kit info" width=100%>

## Pinout

<img src="/products/t-echo-series/t-echo-lite-kit/index/image/t-echo-lite-kit-pinmap.jpg" alt="T-Echo Lite Kit pin diagram" width=100%>

### Pin Mapping

#### 1.22-inch E-Paper Display

| GDEM0122T61 | BS1   | BUSY  | RST   | DC    | CS    | SCLK  | MOSI  |
| :---------: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| nRF52840    | P1.12 | P0.03 | P0.28 | P0.21 | P0.22 | P0.19 | P0.20 |

#### LoRa

| SX1262   | CS    | RST   | SCLK  | MOSI  | MISO  | BUSY  | DIO1 / INT | DIO2  | RF_VC1 | RF_VC2 |
| :------: | :---: | :---: | :---: | :---: | :---: | :---: | :--------: | :---: | :----: | :----: |
| nRF52840 | P0.11 | P0.07 | P0.13 | P0.15 | P0.17 | P0.14 | P1.08      | P0.05 | P0.27  | P1.01  |

#### Button

| Button   | BOOT  |
| :------: | :---: |
| nRF52840 | P0.24 |

#### Audio

| ES8311   | SDA   | SCL   | ADC_DATA | DAC_DATA | BCLK  | MCLK  | WS / LRCK |
| :------: | :---: | :---: | :------: | :------: | :---: | :---: | :-------: |
| nRF52840 | P1.04 | P1.02 | P0.23    | P1.06    | P0.10 | P0.09 | P0.25     |

#### Vibration Motor

| AW86224  | SDA   | SCL   |
| :------: | :---: | :---: |
| nRF52840 | P1.04 | P1.02 |

#### Keyboard

| TCA8418  | SDA   | SCL   | INT   |
| :------: | :---: | :---: | :---: |
| nRF52840 | P1.04 | P1.02 | P1.03 |

#### Keyboard Backlight

| AW21009QNR | SDA   | SCL   |
| :--------: | :---: | :---: |
| nRF52840   | P1.04 | P1.02 |

The four devices in the [KeyShield configuration](https://github.com/Xinyuan-LilyGO/T-Echo-Lite/blob/main/libraries/private_library/t_echo_lite_keyshield_config.h) share I2C. The addresses are `0x18` for ES8311, `0x58` for AW86224, `0x34` for TCA8418 and `0x20` for AW21009QNR. The `0x34` shown for audio in the specifications is the keyboard controller address. Use **`0x18`** for the ES8311.

#### IMU (Optional)

| ICM20948 | SDA   | SCL   | INT   |
| :------: | :---: | :---: | :---: |
| nRF52840 | P1.04 | P1.02 | P0.16 |

#### GNSS (Optional)

| L76K     | RX    | TX    | 1PPS  | WAKE  |
| :------: | :---: | :---: | :---: | :---: |
| nRF52840 | P1.13 | P1.15 | P0.29 | P1.10 |

The table follows the diagram. The [board configuration](https://github.com/Xinyuan-LilyGO/T-Echo-Lite/blob/main/libraries/private_library/t_echo_lite_config.h) assigns RX, TX, 1PPS and WAKE to P1.10, P0.29, P1.15 and P1.13 respectively. Check the L76K expansion board revision and wiring before connecting it.

## Dimensions

<img src="/products/t-echo-series/t-echo-lite-kit/index/image/t-echo-lite-kit-3.jpg" alt="T-Echo Lite Kit dimensions" width=100%>

## Package Contents


> **Pending verification:** No package list is recorded in this repository snapshot.

## Schematic

* [T-Echo-Lite V1.0 Schematic](/products/t-echo-series/t-echo-lite/index/hardware/T-Echo-Lite_V1.0.pdf)
* [T-Echo-Lite-Eapper V1.0 Schematic](/products/t-echo-series/t-echo-lite/index/hardware/T-Echo-Lite-Epaper_V1.0.pdf)

## Datasheets

* [nRF52840 Datasheet](/datasheet/nRF52840_PS_v1.11.pdf)
* [GDEM0122T61 (E-Paper)](/datasheet/GDEM0122T61.pdf)
* [SSD1681 (E-Paper Driver)](/datasheet/SSD1681.pdf)
* [S62F (SX1262 Module)](/datasheet/S62F.pdf)
* [L76KB-A58 (GNSS)](/datasheet/L76KB-A58.pdf)
* [ICM20948](/datasheet/ICM20948.pdf)

## Software Development

* [T-Echo-Lite GitHub Repository](https://github.com/Xinyuan-LilyGO/T-Echo-Lite)

### Dependent Libraries

* [Adafruit_EPD](https://github.com/adafruit/Adafruit_EPD)
* [Adafruit_BusIO](https://github.com/adafruit/Adafruit_BusIO)
* [Adafruit_SPIFlash](https://github.com/adafruit/Adafruit_SPIFlash)
* [Adafruit-GFX-Library](https://github.com/adafruit/Adafruit-GFX-Library)
* [RadioLib](https://github.com/jgromes/RadioLib)
* [TinyGPSPlus](https://github.com/mikalhart/TinyGPSPlus)
* [ICM20948_WE](https://github.com/wollewald/ICM20948_WE)
* [cpp_bus_driver](https://github.com/Llgok/cpp_bus_driver)

## FAQ

* **Q. No debug output from USB?**
  A. Enable the **DTR** option in your serial assistant software.

* **Q. USB upload fails?**
  A. Enter DFU boot mode: press and release RST, wait for LED1 to light, press and release RST again. LED1 will dim then brighten — DFU mode is active.

* **Q. Arduino IDE prompts to upgrade libraries?**
  A. Do not upgrade — stay with the library versions included in the project.

* **Q. E-paper display shows ghosting?**
  A. GDEM0122T61 does not support fast refresh. Use full refresh only.

## Changelog

| Version | Date | Notes |
| :-----: | :--: | :---- |
| V1.0 | — | Initial release |
