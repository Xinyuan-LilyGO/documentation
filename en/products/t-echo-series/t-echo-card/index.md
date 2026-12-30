---
title: T-Echo Card
show_source: false
tags: nRF52840, LoRa, GNSS, BLE, Bluetooth Mesh, Zigbee, OLED, IMU, Audio
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t-echo-card" />
<SkuBadge sku="H791-01" />
<SkuBadge sku="H791" />
<SkuBadge sku="H791-02" />
<SkuBadge sku="H791-03" />
<SkuBadge sku="H791-01-A" />
<SkuBadge sku="H791-A" />
<SkuBadge sku="H791-02-A" />
<SkuBadge sku="H791-03-A" />

<ImageGallery :columns="3" :images="[
  { src: '/products/t-echo-series/t-echo-card/index/image/t-echo-card-1.jpg', alt: 'T-Echo Card front' },
  { src: '/products/t-echo-series/t-echo-card/index/image/t-echo-card-2.jpg', alt: 'T-Echo Card back' },
  { src: '/products/t-echo-series/t-echo-card/index/image/t-echo-card-3.jpg', alt: 'T-Echo Card' },
  { src: '/products/t-echo-series/t-echo-card/index/image/t-echo-card-info-1.jpg', alt: 'T-Echo Card info' },
  { src: '/products/t-echo-series/t-echo-card/index/image/t-echo-card-info-2.jpg', alt: 'T-Echo Card info' },
]" />

## Overview

T-Echo Card is a compact, low-power IoT development board built around the **nRF52840** microcontroller. It combines long-range LoRa communication (SX1262), multi-constellation GNSS (L76K), 9-axis IMU (ICM20948), a 0.42" OLED display, audio recording/playback (MP34DT05 + MAX98357), and solar charging in a credit-card-sized form factor (90 × 60 × 9.5 mm). Supports BLE 5, Thread, Zigbee, ANT, NFC, and 802.15.4 out of the box.

## Quick Start

> See the same-directory [Quick Start Guide](quick-start.md) for detailed steps.

<ProductFirmwareFlasher />

### Hardware Assembly

<!-- Connecting solar panel, antennas (LoRa + GNSS), speaker, and battery. -->

### Arduino (via Adafruit nRF52 BSP)

1. Install [Arduino IDE](https://www.arduino.cc/en/software)
2. Add the Adafruit nRF52 board URL:
   `https://adafruit.github.io/arduino-board-index/package_adafruit_index.json`
3. Install **Adafruit nRF52** board package
4. Select **Adafruit Feather nRF52840 Express** (or closest nRF52840 variant)
5. Install the required libraries listed in [Software Development](#software-development)
6. Clone [T-Echo-Card](https://github.com/Xinyuan-LilyGO/T-Echo-Card) and open an example sketch
7. Click **Upload**
### Example Applications

<!-- Pending verification: add authoritative examples or mark this platform not applicable. -->

### PlatformIO

<!-- Pending verification: add the PlatformIO configuration or mark this platform not applicable. -->

### Arduino

<!-- Pending verification: add the Arduino configuration or mark this platform not applicable. -->

### Development Platforms

<!-- Pending verification: list supported development platforms or mark them not applicable. -->


## Related Videos

- [LoRa, GPS and voice features on T-Echo Card](https://www.youtube.com/watch?v=ttLyKe1P4TI)
- [T-Echo Card water resistance and solar power](https://www.youtube.com/watch?v=sCA_10HZkzE)

## Key Features

- nRF52840 @ 64 MHz, 256 kB RAM, 1 MB internal Flash + 32 Mbit external SPI Flash
- SX1262 LoRa transceiver, 400–945 MHz (variants: 433 / 868 / 915 / 920 MHz)
- L76K multi-constellation GNSS (GPS, GLONASS, BeiDou, QZSS)
- ICM20948 9-axis IMU (accelerometer + gyroscope + magnetometer)
- 0.42" OLED display (SSD1306/SSD1315, 72 × 40 px, I2C)
- MP34DT05 PDM digital MEMS microphone + MAX98357 I2S mono amplifier
- WS2812C-2020 RGB LED (256 brightness levels)
- Solar charging: 0.25 W, 5 V
- Wireless: BLE 5, Thread, Zigbee, ANT, NFC, 802.15.4, Bluetooth Mesh
- Compact: 90 × 60 × 9.5 mm

## Specifications

| Parameter | Value |
| :-------: | :---: |
| SOC | nRF52840 |
| CPU | ARM Cortex-M4F @ 64 MHz |
| RAM | 256 kB |
| Flash (internal) | 1 MB |
| Flash (external) | 32 Mbit SPI (ZD25WQ32CEIGR) |
| LoRa | SX1262, 400–945 MHz |
| GNSS | L76K (GPS / GLONASS / BeiDou / QZSS) |
| Display | 0.42" OLED, SSD1306/SSD1315, 72 × 40 px, I2C |
| IMU | ICM20948, 9-axis, I2C |
| Microphone | MP34DT05 MEMS, PDM |
| Speaker | MAX98357 I2S, 8 Ω 1 W |
| RGB LED | WS2812C-2020 |
| Solar | 0.25 W, 5 V |
| Wireless | BLE 5, Thread, Zigbee, ANT, NFC, 802.15.4 |
| Dimensions | 90 × 60 × 9.5 mm |

## Pinout

<img src="/products/t-echo-series/t-echo-card/index/image/t-echo-card-pinout.jpg" alt="T-Echo Card pin diagram" width=100%>

### Pin Mapping

The tables use the GPIO numbering in the [board configuration](https://github.com/Xinyuan-LilyGO/T-Echo-Card/blob/main/libraries/private_library/t_echo_card_config.h). Each (port, pin) pair in the diagram maps to port × 32 + pin. For example, (1, 8) is GPIO40.

#### LoRa

| SX1262   | SCK    | MOSI   | MISO   | CS     | RST   | BUSY   | INT / DIO1 | DIO2  | RF_VC1 | RF_VC2 |
| :------: | :----: | :----: | :----: | :----: | :---: | :----: | :--------: | :---: | :----: | :----: |
| nRF52840 | GPIO13 | GPIO15 | GPIO17 | GPIO11 | GPIO7 | GPIO14 | GPIO40     | GPIO5 | GPIO27 | GPIO33 |

#### GNSS

| L76K     | TX     | RX     | 1PPS   | WAKE   | EN     | RF EN  |
| :------: | :----: | :----: | :----: | :----: | :----: | :----: |
| nRF52840 | GPIO19 | GPIO21 | GPIO23 | GPIO25 | GPIO47 | GPIO29 |

#### OLED Display

| SSD1315  | SDA    | SCL    |
| :------: | :----: | :----: |
| nRF52840 | GPIO36 | GPIO34 |

#### IMU

| ICM20948 | SDA    | SCL    |
| :------: | :----: | :----: |
| nRF52840 | GPIO36 | GPIO34 |

The OLED and IMU share the I2C bus at addresses `0x3C` and `0x68` respectively.

#### Flash

| ZD25WQ32C | CS     | SCLK  | MOSI  | MISO  |
| :-------: | :----: | :---: | :---: | :---: |
| nRF52840  | GPIO12 | GPIO4 | GPIO6 | GPIO8 |

#### Microphone

| MP34DT05 | CLK    | DATA   |
| :------: | :----: | :----: |
| nRF52840 | GPIO35 | GPIO37 |

#### Speaker

| Speaker  | EN     | EN_2  | BCLK   | DATA   | WS / LRCK |
| :------: | :----: | :---: | :----: | :----: | :-------: |
| nRF52840 | GPIO43 | GPIO3 | GPIO16 | GPIO20 | GPIO22    |

#### Buzzer

| Buzzer   | DATA   |
| :------: | :----: |
| nRF52840 | GPIO38 |

#### RGB LED

| WS2812   | DATA_1 | DATA_2 | DATA_3 |
| :------: | :----: | :----: | :----: |
| nRF52840 | GPIO39 | GPIO44 | GPIO28 |

#### Buttons

| Button   | A / KEY_1 | B / RESET | C / BOOT |
| :------: | :-------: | :-------: | :------: |
| nRF52840 | GPIO42    |           | GPIO24   |

Button B is labeled RESET without a GPIO number.

#### Battery Measurement

| Battery  | ADC   | Measurement Control |
| :------: | :---: | :-----------------: |
| nRF52840 | GPIO2 | GPIO31              |

#### LDO

| RT9080   | EN     |
| :------: | :----: |
| nRF52840 | GPIO30 |

## Dimensions

<!-- PCB and enclosure dimension diagrams. -->

## Package Contents


> **Pending verification:** No package list is recorded in this repository snapshot.

## Schematic

* [T-Echo Card Schematic](/products/t-echo-series/t-echo-card/index/hardware/T-Echo-Lite-Card_V1.0.pdf)

## Datasheets

* [nRF52840 Datasheet](/datasheet/nRF52840_PS_v1.11.pdf)
* [SX1262 Datasheet](/datasheet/DS_SX1261_SX1262.pdf)
* [ICM-20948 Datasheet](/datasheet/ds-000189-icm-20948-datasheet.pdf)
* [L76K Datasheet](/datasheet/L76KB-A58.pdf)
* [MAX98357 Datasheet](/datasheet/max98357a-max98357b.pdf)
* [MP34DT05 Datasheet](/datasheet/mp34dt05-a.pdf)

## Software Development

* [T-Echo-Card GitHub Repository](https://github.com/Xinyuan-LilyGO/T-Echo-Card)

### Required Libraries

* [Adafruit_BusIO](https://github.com/adafruit/Adafruit_BusIO)
* [Adafruit-GFX-Library](https://github.com/adafruit/Adafruit-GFX-Library)
* [Adafruit_SPIFlash](https://github.com/adafruit/Adafruit_SPIFlash)
* [Adafruit_NeoPixel](https://github.com/adafruit/Adafruit_NeoPixel)
* [ICM20948_WE](https://github.com/wollewald/ICM20948_WE)
* [cpp_bus_driver](https://github.com/Llgok/cpp_bus_driver)

## FAQ

* **Q. Does T-Echo Card support NFC?**
  A. The hardware supports NFC, but the default firmware does not currently enable it.

* **Q. Which LoRa frequency variant should I choose?**
  A. Choose based on your region: 915 MHz (North America), 868 MHz (Europe), 920 MHz (Japan/Korea), 433 MHz (Asia/other).

## Changelog

| Version | Date | Notes |
| :-----: | :--: | :---- |
| V1.0 | — | Initial release |
