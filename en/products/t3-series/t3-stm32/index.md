---
title: T3-STM32
show_source: false
tags: STM32WL55, LoRa, OLED, Low Power, IoT
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t3-stm32" />
<SkuBadge sku="Q443" />
<ImageGallery :columns="3" :images="[
  { src: '/products/t3-series/t3-stm32/index/image/t3-stm32-1.jpg', alt: 'T3-STM32 front view' },
  { src: '/products/t3-series/t3-stm32/index/image/t3-stm32-2.jpg', alt: 'T3-STM32 physical image' },
  { src: '/products/t3-series/t3-stm32/index/image/t3-stm32-3.jpg', alt: 'T3-STM32 pin diagram' }
]" />

## Overview

LILYGO T3-STM32 is a versatile IoT development board based on the **STM32WL55CCU6** dual-core (Cortex-M4 + Cortex-M0+) low-power microcontroller with a **built-in Sub-GHz radio** (LoRa, FSK, BPSK). Supports 433/868/915 MHz multi-band LoRa for global deployment. Hardware includes 256 KB Flash, 64 KB SRAM, a **0.96-inch SSD1315 OLED** (I2C), TF card slot (SPI), solar input (4.4–6 V), SWD debug interface, and QWIIC connectors. Suitable for remote monitoring, environmental sensing, LoRa gateways, and solar-powered IoT terminals.

## Quick Start

> See the same-directory [Quick Start Guide](quick-start.md) for detailed steps.

<ProductFirmwareFlasher product-id="t3-stm32" />

### Example Applications

| Example | PlatformIO/Arduino | ESP-IDF | Description |
| :-----: | :----------------: | :-----: | :---------: |
| [T3-STM32](https://github.com/Xinyuan-LilyGO/T3-STM32) | ✓ | | LED, OLED, SD card, SubGHz LoRa, deep sleep examples |

<details>
<summary>Available examples</summary>

```
├── 1_led                  # Basic LED blink
├── 2_jlink_rtt_print      # J-Link RTT debug output
├── 3_sdcard               # TF card test
├── 4_oled                 # OLED display
├── 5_RF_test              # AT Slave for RF testing
├── 6_SubGHz_TXRX          # LoRa TX/RX test
├── DeepSleep              # Deep sleep power test
└── PingPong               # SubGHz Phy PingPong
```

</details>

### PlatformIO

1. Install [Visual Studio Code](https://code.visualstudio.com/) and [Python](https://www.python.org/)
2. Search for and install the **PlatformIO IDE** extension in VS Code
3. Open the `T3-STM32` project folder
4. Open `platformio.ini`, uncomment the example under `[platformio]`
5. Connect the debugger, click **✓** to compile, click **→** to upload

### Arduino

<!-- Pending verification: add the Arduino configuration or mark this platform not applicable. -->

### Development Platforms

1. [STM32CubeIDE](https://www.st.com/en/development-tools/stm32cubeide.html#get-software)
2. [Visual Studio Code](https://code.visualstudio.com/)
3. [PlatformIO](https://platformio.org/)

### STM32CubeIDE

1. Install [STM32CubeIDE](https://www.st.com/en/development-tools/stm32cubeide.html#get-software)
2. Install [STM32CubeProgrammer](https://www.st.com/en/development-tools/stm32cubeprog.html)
3. Install debugger driver: [ST-Link](https://www.st.com/en/development-tools/stsw-link009.html) or [J-Link](https://www.segger.com/downloads/jlink/#J-LinkSoftwareAndDocumentationPack)
4. Connect the debugger to the board's 4-pin SWD interface
5. Open the project in STM32CubeIDE, compile and flash


## Related Videos

<!-- Pending verification. Add authoritative product information here. -->

## Key Features

- STM32WL55CCU6 dual-core Cortex-M4 + Cortex-M0+, built-in Sub-GHz radio
- LoRa (433/868/915 MHz) + FSK, GFSK, BPSK modulation
- 256 KB Flash + 64 KB SRAM
- 0.96-inch SSD1315 OLED (128 × 64), I2C
- TF card slot (SPI), solar input (4.4–6 V)
- 4-pin SWD debug interface
- 2 × QWIIC, 2.54mm 2×13 GPIO expansion

## Specifications

| Feature | Specification |
| :------------------------------: | :------------------------------: |
| MCU | STM32WL55CCU6 @ Dual-core Cortex-M4 + M0+ |
| Flash | 256 KB |
| SRAM | 64 KB |
| Built-in Radio | LoRa, (G)FSK, (G)MSK, BPSK |
| LoRa Frequency | 433 / 868 / 915 MHz |
| Display | 0.96-inch SSD1315 OLED, 128 × 64, I2C |
| Storage | TF card slot (SPI) |
| USB | 1 × Type-C |
| Solar Input | 4.4–6 V |
| Debug | 4-pin SWD interface |
| Expansion | 2 × QWIIC, 2.54mm 2×13 GPIO |
| Antenna | LoRa antenna interface + 5-pin antenna socket |
| Buttons | RESET + BOOT |
| Mounting Holes | 2 × M2 |
| Dimensions | 66 × 27 × 13 mm |

## Pinout

<img src="/products/t3-series/t3-stm32/index/image/t3-stm32-3.jpg" alt="T3-STM32 pin diagram" width=100%>

### Pin Mapping

#### OLED Display

| SSD1315   | CS    | SDA   | SCL   | DC    |
| :-------: | :---: | :---: | :---: | :---: |
| STM32WL55 | PB12  | PA7   | PA5   | PA8   |

B12, A7, A5 and A8 in the diagram correspond to PB12, PA7, PA5 and PA8 on the schematic. The OLED and TF card share PA7 and PA5 and have separate CS pins.

#### TF Card

| TF        | CS    | MOSI  | SCK   | MISO  |
| :-------: | :---: | :---: | :---: | :---: |
| STM32WL55 | PA4   | PA7   | PA5   | PA6   |

#### Onboard LEDs

| LED       | LED1  | LED2  |
| :-------: | :---: | :---: |
| STM32WL55 | PA0   | PA1   |

The following tables show alternate header functions. Where a signal has multiple pin options, select the one that matches the wiring.

#### SPI1

| SPI1      | SCK       | MISO       | MOSI             | NSS   |
| :-------: | :-------: | :--------: | :--------------: | :---: |
| STM32WL55 | PB3 / PA1 | PB4 / PA11 | PB5 / PA7 / PA12 | PA15  |

#### SPI2

| SPI2      | SCK   |
| :-------: | :---: |
| STM32WL55 | PA8   |

#### I2C1

| I2C1      | SCL       | SMBA      |
| :-------: | :-------: | :-------: |
| STM32WL55 | PB6 / PB8 | PB5 / PA1 |

#### I2C2

| I2C2      | SCL   | SDA         |
| :-------: | :---: | :---------: |
| STM32WL55 | PA12  | PA15 / PA11 |

#### I2C3

| I2C3      | SDA   | SMBA  |
| :-------: | :---: | :---: |
| STM32WL55 | PB4   | PA0   |

#### I2S

| I2S       | I2S_CKIN | I2S2_MCK | I2S2_CK |
| :-------: | :------: | :------: | :-----: |
| STM32WL55 | PA0      | PA3      | PA8     |

#### Timer 1

| TIM1      | CH1N  | CH2N  | CH1   | ETR   | CH4   |
| :-------: | :---: | :---: | :---: | :---: | :---: |
| STM32WL55 | PA7   | PB8   | PA8   | PA12  | PA11  |

#### Timer 2

| TIM2      | CH1        | CH2       | CH3   | CH4   |
| :-------: | :--------: | :-------: | :---: | :---: |
| STM32WL55 | PA0 / PA15 | PB3 / PA1 | PA2   | PA3   |

#### Low-Power Timer

| LPTIM1    | IN1   | ETR   |
| :-------: | :---: | :---: |
| STM32WL55 | PB5   | PB6   |

#### UART

| UART      | TXD   | RXD   |
| :-------: | :---: | :---: |
| STM32WL55 | PA9   | PA10  |

#### UART2

| UART2     | TXD   | RXD   |
| :-------: | :---: | :---: |
| STM32WL55 | PA2   | PA3   |

On the V1.0 schematic, the TXD and RXD header pins connect to UART_TX and UART_RX. UART2 shares PA2 and PA3 with TIM2 channels CH3 and CH4.

## Dimensions

<!-- Pending verification. Add authoritative product information here. -->

## Package Contents

- 1 × T3 STM32
- 1 × cable
- 2 × pins
- 1 × antenna


![Packaging contents image 1](/products/t3-series/t3-stm32/index/image/package-contents-1.jpg)

## Schematic

* [T3-STM32 V1.0 Schematic](/products/t3-series/t3-stm32/index/hardware/T3_STM32-V1.0-24-07-30.pdf)

## Datasheets

* [STM32WL55 Datasheet](/datasheet/stm32wl55cc.pdf)
* [SSD1315 Datasheet](/datasheet/SSD1315-15ec98b4.pdf)
* [SX1262 Datasheet](/datasheet/DS_SX1261_SX1262.pdf)

## Software Development

* [T3-STM32 GitHub Repository](https://github.com/Xinyuan-LilyGO/T3-STM32)

### Dependent Libraries

* [STM32CubeWL HAL Library](https://www.st.com/en/embedded-software/stm32cubewl.html)
* [STM32CubeMX](https://www.st.com/en/development-tools/stm32cubemx.html)
* [STM32WL LoRa Radio Driver](https://github.com/STMicroelectronics/STM32CubeWL)

## FAQ

* **Q. Which debuggers are supported?**
  A. Supports ST-Link and J-Link, connected via the 4-pin SWD interface.

* **Q. What are the solar input requirements?**
  A. Supports 4.4–6 V solar input, suitable for outdoor energy harvesting applications.

* **Q. How to select LoRa frequency band?**
  A. Three frequency versions are available: 433 MHz, 868 MHz, 915 MHz. Select per regional regulations.

## Changelog

| Version | Release Date | Update Description |
| :-----: | :----------: | :----------------: |
| T3-STM32_V1.0 | 2024-07-30 | Initial hardware version |
