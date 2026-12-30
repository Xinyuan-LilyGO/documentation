---
title: T-LoRa Dual
show_source: false
tags: ESP32, LR1121, ExpressLRS, LoRa
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t-lora-dual" />
<SkuBadge sku="H757-03" />
<ImageGallery :columns="3" :images="[
  { src: '/products/t-lora-series/t-lora-dual/index/image/t-lora-dual-1.jpg', alt: 'T-LoRa Dual front view' },
  { src: '/products/t-lora-series/t-lora-dual/index/image/t-lora-dual-2.jpg', alt: 'T-LoRa Dual physical image' }
]" />

## Overview

T-LoRa-Dual (T-ELRS) is a dual-band wireless communication module based on the **ESP32-PICO-D4** microcontroller, integrating **two LR1121** multi-band wireless chips. Specifically designed for the **ExpressLRS** flight control protocol, it supports Sub-GHz / 1.9 GHz / 2.4 GHz multi-band concurrent communication. Suitable for remote control transmitter modules, drone data links, and IoT long-distance communication scenarios.

The two LR1121 modules share the SPI bus (SCK/MOSI/MISO) with independent CS signals, and the AT2401 RF switch controls antenna switching for dual-channel TX/RX.

## Quick Start

> See the same-directory [Quick Start Guide](quick-start.md) for detailed steps.

<ProductFirmwareFlasher product-id="t-lora-dual" />

### Example Applications

| Example | PlatformIO/Arduino | ESP-IDF | Description |
| :-----: | :----------------: | :-----: | :---------: |
| [T-ELRS Examples](https://github.com/Xinyuan-LilyGO/T-Lora-Dual) | ✓ | | T-ELRS and ExpressLRS examples |
| [ExpressLRS](https://www.expresslrs.org/quick-start/getting-started/) | ✓ | | ExpressLRS protocol firmware |

### PlatformIO

<!-- Pending verification: add the PlatformIO configuration or mark this platform not applicable. -->

### Arduino

<!-- Pending verification: add the Arduino configuration or mark this platform not applicable. -->

### Development Platforms

<!-- Pending verification: list supported development platforms or mark them not applicable. -->

### PlatformIO (ExpressLRS)

1. Open the `ExpressLRS/src` subdirectory with VS Code
2. Select your device model from the target list
3. Click **✓** to compile and **→** to upload (first compile downloads dependencies — may be slow)

### PlatformIO (T-ELRS)

1. Open the `T-ELRS` directory with VS Code
2. Open `platformio.ini`, uncomment the example to compile
3. Click **✓** to compile and **→** to upload

### Arduino (T-ELRS)

1. Copy the `lib` directory from `T-ELRS` to your Arduino libraries folder
2. Open the example from the `examples` directory
3. Select board and default configuration:

| Arduino IDE Setting | Value |
| :-----------------: | :---: |
| Board | **ESP32 Pico Kit** (or compatible) |

4. Click **Upload**

### Flashing Firmware

1. Hold the **BOOT** button, then press and release **RESET** to enter download mode
2. Use ESP Flash Download Tool (Windows) to flash firmware
3. If flashing fails, try a lower baud rate or a different USB cable
4. Press **RESET** to restart after flashing

## Related Videos

<!-- Pending verification. Add authoritative product information here. -->

## Key Features

- ESP32-PICO-D4 dual-core @ 240 MHz, Wi-Fi + Bluetooth
- Two independent LR1121 modules: Sub-GHz (410–960 MHz) + 1.9 GHz / 2.4 GHz
- AT2401 RF switch for dual-channel TX/RX antenna control
- ExpressLRS protocol support (True Diversity)
- Shared SPI bus with independent CS, RST, BUSY, DIO9 per module
- Status LED (GPIO5)

## Specifications

| Feature | Specification |
| :------------------------------: | :------------------------------: |
| MCU | ESP32-PICO-D4 @ Dual-core, 240 MHz |
| Wi-Fi | 2.4 GHz |
| Bluetooth | Bluetooth 4.2 |
| LoRa Module | LR1121 × 2 |
| Frequency Bands | Sub-GHz + 1.9 GHz + 2.4 GHz |
| RF Switch | AT2401 |
| Protocol Support | LoRa, FSK, ExpressLRS |

## Pinout

<img src="/products/t-lora-series/t-lora-dual/index/image/t-lora-dual-pin.jpg" alt="T-LoRa Dual pin diagram" width=100%>

### Pin Mapping

The two LR1121 radios share MISO, MOSI and SCK. Each has its own CS, DIO9, RST and BUSY pins.

#### LoRa 1

| LR1121-1      | MISO   | MOSI   | SCK    | CS     | DIO9   | RST    | BUSY   |
| :-----------: | :----: | :----: | :----: | :----: | :----: | :----: | :----: |
| ESP32-PICO-D4 | GPIO33 | GPIO32 | GPIO25 | GPIO27 | GPIO37 | GPIO26 | GPIO36 |

#### LoRa 2

| LR1121-2      | MISO   | MOSI   | SCK    | CS     | DIO9   | RST    | BUSY   |
| :-----------: | :----: | :----: | :----: | :----: | :----: | :----: | :----: |
| ESP32-PICO-D4 | GPIO33 | GPIO32 | GPIO25 | GPIO13 | GPIO34 | GPIO21 | GPIO39 |

#### RF Switches (V1.4)

| AT2401C  | TXEN-1 | RXEN-1 | TXEN-2 | RXEN-2 |
| :------: | :----: | :----: | :----: | :----: |
| LR1121-1 | DIO8   | DIO7   |        |        |
| LR1121-2 |        |        | DIO8   | DIO7   |

On V1.4, each LR1121 drives the transmit and receive enables for its own RF switch.

#### Onboard LED

| LED           | DATA  |
| :-----------: | :---: |
| ESP32-PICO-D4 | GPIO5 |

## Dimensions

<!-- Pending verification. Add authoritative product information here. -->

## Package Contents

- 1 × T-LoraDual-LR
- 1 × pin
- 2 × antennas


![Packaging contents image 1](/products/t-lora-series/t-lora-dual/index/image/package-contents-1.jpg)

## Schematic

* [T-LoRa Dual V1.4 Schematic](/products/t-lora-series/t-lora-dual/index/hardware/T-LoRa-Dual_V1.4.pdf)

## Datasheets

* [LR1121 Datasheet](/datasheet/LR1121_V2_1_data_sheet.pdf)
* [ESP32-PICO-D4 Datasheet](/datasheet/esp32-pico-d4_datasheet_en.pdf)

## Software Development

* [T-LoRa-Dual / T-ELRS GitHub Repository](https://github.com/Xinyuan-LilyGO/T-Lora-Dual)
* [ExpressLRS Documentation](https://www.expresslrs.org/quick-start/getting-started/)

### File Directory

```
├── ExpressLRS/            # ExpressLRS firmware
│   └── src/
│       ├── user_defines   # ExpressLRS configuration
│       ├── hardware/
│       │   ├── RX/        # Receiver hardware IO (T-ELRS LR1121 True Diversity.json)
│       │   ├── TX/        # Transmitter hardware IO
│       │   └── targets.json
│       └── lib/
├── T-ELRS/                # T-ELRS code
│   ├── src/
│   ├── examples/
│   ├── firmware/
│   └── hardware/
└── README.md
```

## FAQ

* **Q. How to enter download mode?**
  A. Hold the **BOOT** button, then press and release **RESET**. The device will enter download mode.

* **Q. ExpressLRS compilation is slow on first run?**
  A. The first build downloads dependencies — this is normal. Subsequent builds are faster.

* **Q. Which ExpressLRS target to select?**
  A. For True Diversity RX: `BAYCKRC 900/2400 Dual Band Gemini RX` in `targets.json`.

## Changelog

| Version | Release Date | Update Description |
| :-----: | :----------: | :----------------: |
| T-ELRS V1.0 | 2025-03-15 | Initial version, ExpressLRS protocol support |
| T-ELRS V1.1 | 2025-06-20 | Optimized SPI timing, improved stability |

---




## Related Tests

### Hardware Overview

<img src="/products/t-lora-series/t-lora-dual/index/image/t-lora-dual-info.jpg" alt="T-LoRa Dual hardware overview" width=100%>
