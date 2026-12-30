---
title: T-Display-CM0
show_source: false
tags: CM0, Cortex-A53, Linux, Raspberry Pi OS, AMOLED, Touch, Camera, LoRa
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t-display-cm0?variant=53783789830325" />
<SkuBadge sku="K280" />


<ImageGallery :columns="3" :images="[
  { src: '/products/t-display-series/t-display-cm0/index/image/t-display-cm0-1.jpg', alt: 'T-Display-CM0 front' },
  { src: '/products/t-display-series/t-display-cm0/index/image/t-display-cm0-2.jpg', alt: 'T-Display-CM0 back' },
  { src: '/products/t-display-series/t-display-cm0/index/image/t-display-cm0-3.jpg', alt: 'T-Display-CM0 keyboard expansion contacts and TF card slot' },
  { src: '/products/t-display-series/t-display-cm0/index/image/t-display-cm0-4.jpg', alt: 'T-Display-CM0 Ethernet, HDMI, and control buttons' },
  { src: '/products/t-display-series/t-display-cm0/index/image/t-display-cm0-5.jpg', alt: 'T-Display-CM0 front with camera rotated upward' },
  { src: '/products/t-display-series/t-display-cm0/index/image/t-display-cm0-6.jpg', alt: 'T-Display-CM0 back with camera rotated upward' },
  { src: '/products/t-display-series/t-display-cm0/index/image/t-display-cm0-7.jpg', alt: 'T-Display-CM0 angled front and back views' },
  { src: '/products/t-display-series/t-display-cm0/index/image/t-display-cm0-8.jpg', alt: 'T-Display-CM0 front with external antenna' },
  { src: '/products/t-display-series/t-display-cm0/index/image/t-display-cm0-9.jpg', alt: 'T-Display-CM0 back with external antenna' },
]" />

## Overview

T-Display-CM0 is a handheld Linux development terminal built around a **Raspberry Pi Compute Module 0 (CM0)** with a **1 GHz quad-core 64-bit Arm Cortex-A53 processor** and **512 MB LPDDR2 memory**. It combines a **4.1-inch AMOLED touchscreen** (568 × 1232, RM69A10 MIPI DSI) with a **GT9895 capacitive touch controller**, and supports an **IMX219-AF camera with 180° rotation** and audio. **LR2021 LoRa is standard on every unit**. Ethernet, HDMI, USB, and expansion connectors support desktop use, camera applications, and connected hardware projects.

The operating system is based on **Raspberry Pi OS** and includes a **custom desktop environment**. The factory firmware software is maintained in the [LILYGO-UI organization](https://github.com/LILYGO-UI). Detailed usage and development documentation will be published and updated on the [LILYGO UI documentation site](https://lilygo-ui.github.io/zh/) (Chinese). Kernel drivers and Device Tree Overlays are maintained in [lilygo-linux-dtoverlays — T-DisplayCM0](https://github.com/Xinyuan-LilyGO/lilygo-linux-dtoverlays/tree/master/boards/T-DisplayCM0). Keyboard, battery, GNSS, and LTE-M functions depend on the installed expansion modules.

The detachable keyboard module is documented separately in [T-Display Keyboard Expansion](../t-display-keyboard-expansion/), including its CM0 connector mapping, keyboard controller, battery-management devices, and host-specific notes.

## Quick Start

<ProductFirmwareFlasher />

### Antenna Installation

Hold the device with the screen facing you, as shown below.

- Wi-Fi and Bluetooth use a factory-installed FPC antenna inside the case. No setup is required.
- Connect the LoRa antenna to the **MMCX port on the left**.
- The **MMCX port on top** is reserved. Leave it unconnected.

<img src="/products/t-display-series/t-display-cm0/index/image/t-display-cm0-antenna-assembly.png" alt="T-Display-CM0 antenna placement showing the LoRa port on the left and the reserved port on top" width=100%>

### Power On

1. Connect a 5 V power supply to either USB-C port.
2. Press and hold the **POWER** button for about **1 second** to turn on the device.

### Power Indicator

The red power LED should light up when you press the **POWER** button and turn off when the device shuts down. If the screen stays blank, first check whether the red LED is on and make sure the USB-C power cable is securely connected.

<img src="/products/t-display-series/t-display-cm0/index/image/t-display-cm0-power-indicator.png" alt="T-Display-CM0 USB-C power inputs (1 and 2) and internal red power LED (3)" width=100%>

For firmware flashing, application usage, and development instructions, see the [LILYGO UI documentation site](https://lilygo-ui.github.io/zh/) (Chinese).
### Example Applications

<!-- Pending verification: add authoritative examples or mark this platform not applicable. -->

### PlatformIO

<!-- Pending verification: add the PlatformIO configuration or mark this platform not applicable. -->

### Arduino

<!-- Pending verification: add the Arduino configuration or mark this platform not applicable. -->

### Development Platforms

<!-- Pending verification: list supported development platforms or mark them not applicable. -->


## Related Videos

<!-- Add official product and tutorial videos when available. -->

## Key Features

- Raspberry Pi Compute Module 0 (CM0): 1 GHz quad-core 64-bit Arm Cortex-A53 and 512 MB LPDDR2
- Operating system based on Raspberry Pi OS with a custom desktop environment
- LILYGO-UI factory firmware software, with Linux kernel driver and Device Tree Overlay sources
- 2.4 GHz 802.11 b/g/n Wireless LAN
- Bluetooth 4.2 standard with Bluetooth Low Energy (BLE) support
- 4.1-inch AMOLED display, 568 × 1232 resolution, RM69A10 MIPI DSI interface
- GT9895 capacitive multi-touch input
- IMX219-AF camera module with 180° rotation and MIPI CSI-2 interface
- ES8390 I2S audio codec
- LR2021 LoRa radio over SPI, standard on every unit
- QMI8658B IMU and RTC interfaces, plus charging and battery interfaces through the keyboard expansion module
- Ethernet, HDMI output up to 1080p at 30 FPS, USB Type-A, Type-C, and TF card slot
- 3 × 8 keyboard expansion contacts, QWIIC 4-pin, Grove 4-pin, and two I2C buses
- Expansion support for keyboard, batteries, GNSS, and LTE-M

## Specifications

| Parameter | Value |
| :------: | :------: |
| Platform | Raspberry Pi Compute Module 0 (CM0) |
| Processor | 1 GHz quad-core 64-bit Arm Cortex-A53 |
| Memory | 512 MB LPDDR2 |
| Storage | A 16 GB TF (microSD) card comes preinstalled as standard. CM0 Lite has no onboard eMMC. |
| Operating system | Based on Raspberry Pi OS with a custom desktop environment; factory firmware software maintained by LILYGO-UI |
| Display | 4.1-inch AMOLED, 568 × 1232, RM69A10, MIPI DSI |
| Touch | Goodix GT9895, I2C, address `0x5D` |
| Camera | IMX219-AF, MIPI CSI-2, 180° rotation |
| Audio | ES8390, I2S; I2C control address `0x11` |
| LoRa | LR2021, SPI; standard on every unit |
| IMU | QMI8658B, I2C address `0x6A` |
| RTC | RX8130CE, I2C address `0x32` |
| Charging management | BQ25896 on the keyboard expansion module, I2C address `0x6B` |
| Battery gauge | BQ27220 on the keyboard expansion module, I2C address `0x55` |
| I/O expander | XL9555, I2C address `0x26` |
| Keyboard expansion | TCA8418 controller on the keyboard expansion module, 7 × 10 matrix, I2C address `0x34` |
| Video output | HDMI, 1080p at 30 FPS |
| Wired network | Ethernet |
| Wireless | 2.4 GHz band, 802.11 b/g/n Wireless LAN |
| Bluetooth | Bluetooth 4.2 standard with Bluetooth Low Energy (BLE) support |
| USB | Type-A; two Type-C ports support 5 V input |
| Expansion connectors | 3 × 8 keyboard contacts, QWIIC 4-pin, Grove 4-pin, rear header |
| Enclosure dimensions | 110 × 58 × 30 mm (L × W × H), as shown in the supplied dimension drawing |

<!-- Add confirmed product weight and package dimensions. -->

The BQ25896 charger, BQ27220 battery gauge, and TCA8418 keyboard controller are provided through the keyboard expansion module; they are not populated on the CM0 carrier board.

## Pinout

<img src="/products/t-display-series/t-display-cm0/index/image/t-display-cm0-pin.jpg" alt="T-Display-CM0 peripheral pin diagram" width=100%>

<img src="/products/t-display-series/t-display-cm0/index/image/t-display-cm0-expansion.jpg" alt="T-Display-CM0 rear ports, keyboard contacts, and expansion signals" width=100%>

### Pin Mapping

CM0 pins use GPIO numbers or CM0 signal names. XL9535 ports use Pxx notation, where P11 means port 1, bit 1. An empty cell means the other device handles that signal.

#### Display

| RM69A10 | DSI Data 0         | DSI Data 1         | DSI Clock        | RESET | Power EN |
| :-----: | :----------------: | :----------------: | :--------------: | :---: | :------: |
| CM0     | CM0_MIPI DSI DATA0 | CM0_MIPI DSI DATA1 | CM0_MIPI DSI CLK |       |          |
| XL9535  |                    |                    |                  | P11   | P07      |

#### Touch

| GT9895 | SDA      | SCL      | INT    | RESET |
| :----: | :------: | :------: | :----: | :---: |
| CM0    | CM0_SDA0 | CM0_SCL0 | GPIO13 |       |
| XL9535 |          |          |        | P10   |

#### Audio

| ES8390 | PCM_CLK | PCM_FS | PCM_DIN | PCM_DOUT | AUDIO_MCLK | Power EN |
| :----: | :-----: | :----: | :-----: | :------: | :--------: | :------: |
| CM0    | GPIO18  | GPIO19 | GPIO20  | GPIO21   | GPIO6      |          |
| XL9535 |         |        |         |          |            | P12      |

#### LoRa

| LR2021 | SCK    | MOSI   | MISO  | CS    | RESET | INT    | BUSY   | Power EN |
| :----: | :----: | :----: | :---: | :---: | :---: | :----: | :----: | :------: |
| CM0    | GPIO11 | GPIO10 | GPIO9 | GPIO8 | GPIO7 | GPIO25 | GPIO24 |          |
| XL9535 |        |        |       |       |       |        |        | P15      |

#### Camera

| IMX219-AF | CSI Lane 0          | CSI Lane 1          | CSI Clock          | SDA     | SCL     | RESET | Power EN |
| :-------: | :-----------------: | :-----------------: | :----------------: | :-----: | :-----: | :---: | :------: |
| CM0       | CM0_MIPI CSI Lane 0 | CM0_MIPI CSI Lane 1 | CM0_MIPI CSI Clock | CM0_SDA | CM0_SCL |       |          |
| XL9535    |                     |                     |                    |         |         | P13   | P14      |

#### I2C1 Devices

The BQ25896, BQ27220, and TCA8418 are on the keyboard expansion module and are available only when it is connected.

| Device                      | I2C Address |
| :-------------------------: | :---------: |
| BQ25896 charger             | 0x6B        |
| BQ27220 battery gauge       | 0x55        |
| TCA8418 keyboard controller | 0x34        |
| IMU                         | 0x68        |
| RX8130CE RTC                | 0x32        |
| XL9535 I/O expander         | 0x27        |
| ES8390 audio codec          | 0x11        |

The V0.3 mainboard schematic and pin diagram show an XL9535 (0x27) and an IMU (0x68). The specifications list an XL9555 (0x26) and a QMI8658B (0x6A). Check the chips fitted to your board before selecting addresses.

#### USB Selection

| USB    | USB_SEL |
| :----: | :-----: |
| XL9535 | P06     |

#### Wireless Control

| Wireless | WIFI_ON | BT_ON |
| :------: | :-----: | :---: |
| XL9535   | P16     | P17   |

#### Expansion Connectors

QWIIC and Grove share SDA1 and SCL1 but supply different voltages. Read the signals from left to right in the rear view above. Align the 3 × 8 keyboard contacts as shown in the diagram.

| Connector              | 1     | 2        | 3     | 4      | 5     |
| :--------------------: | :---: | :------: | :---: | :----: | :---: |
| QWIIC                  | GND   | 3V3      | SDA1  | SCL1   |       |
| Grove                  | GND   | 5V       | SDA1  | SCL1   |       |
| Rear header, upper row | TX    | CM0_SDA1 | SCL0  | GPIO27 | GND   |
| Rear header, lower row | RX    | CM0_SCL1 | SDA0  | GPIO4  | 3V3   |

## Dimensions

<img src="/products/t-display-series/t-display-cm0/index/image/t-display-cm0-dimensions.jpg" alt="T-Display-CM0 enclosure dimensions: length 110 mm, width 58 mm, height 30 mm" width=100%>

## Package Contents

The supplied packing illustration shows **1 × T-Display-CM0** and **1 × antenna**. Check the selected product option for the included modules and accessories.

<img src="/products/t-display-series/t-display-cm0/index/image/t-display-cm0-packing-en.jpg" alt="T-Display-CM0 packing illustration: one device and one antenna" width=100%>

## Schematic

The complete schematic set consists of the following three PDFs:

- [T-DIsplay-CM0-V0.3-20260818.pdf (main board)](/products/t-display-series/t-display-cm0/index/hardware/T-DIsplay-CM0-V0.3-20260818.pdf)
- [T-DIsplay-CM0_SUB-V0.3-20260818.pdf (SUB board)](/products/t-display-series/t-display-cm0/index/hardware/T-DIsplay-CM0_SUB-V0.3-20260818.pdf)
- [T-DIsplay-CM0_FPC-V0.3-20260818.pdf (FPC)](/products/t-display-series/t-display-cm0/index/hardware/T-DIsplay-CM0_FPC-V0.3-20260818.pdf)

## Datasheets

- [CM0 + CM0-KIT Chinese specifications](/datasheet/cm0-cm0-kit-specifications-zh.pdf)
- [LR20xx datasheet (V2.2)](/datasheet/63293790.LR20xxDatasheet_V2_2.pdf)
- [H0410S001AMT001 4.1-inch AMOLED specifications (568 × 1232, MIPI)](</datasheet/H0410S001AMT001 V0规格书4.1寸 568X1232 MIPI AMOLED.pdf>)
- [GT9895 touch controller (V1.1)](/datasheet/GT9895_Datasheet_V1.1.pdf)
- [IMX219PQH5 image sensor](/datasheet/%5BTRULY%5DIMX219PQH5_4.0.0_DataSheet.pdf)
- [ES8390 audio codec](/datasheet/ES8390.pdf)
- [QMI8658B IMU](/datasheet/QMI8658B.pdf)
- [RX8130CE RTC](/datasheet/RX8130CE_en.pdf)
- [XL9555 I/O expander](/datasheet/xl9555.pdf)
- [GEK100 power on/off controller](/datasheet/GEK100.pdf)
- [BQ25896 charging management (keyboard expansion module)](/datasheet/bq25896.pdf)
- [BQ27220 battery gauge (keyboard expansion module)](/datasheet/bq27220_en.pdf)
- [TCA8418 keyboard controller (keyboard expansion module)](/datasheet/tca8418.pdf)

## Software Development

### Factory Firmware Software

The software associated with the factory firmware is maintained under [LILYGO-UI](https://github.com/LILYGO-UI). Visit the organization for the custom desktop environment, applications, shared libraries, and build tools; follow each repository's README for its build requirements.

### Usage and Development Documentation

Detailed user guides and development documentation will be published and updated on the [LILYGO UI documentation site](https://lilygo-ui.github.io/zh/) (Chinese).

### Kernel Drivers and Device Tree Overlays

Use [lilygo-linux-dtoverlays — boards/T-DisplayCM0](https://github.com/Xinyuan-LilyGO/lilygo-linux-dtoverlays/tree/master/boards/T-DisplayCM0) for board support, Device Tree Overlays, and build and installation instructions. The board directory provides the build entry point; reusable external kernel driver sources are in the repository's `modules/` directory.

Build kernel modules against the source or headers and configuration of the kernel running on the target device. Use the board README for the matching build parameters and boot configuration.

## FAQ

* **Q. Where can I find the factory firmware software and documentation?**<br>
  A. The software is maintained by [LILYGO-UI](https://github.com/LILYGO-UI). Detailed usage and development guides will be published and updated on the [LILYGO UI documentation site](https://lilygo-ui.github.io/zh/) (Chinese).

* **Q. Why does a driver report `Invalid module format`?**<br>
  A. The kernel module does not match the running kernel. Rebuild it against the target kernel version and configuration, following the [T-DisplayCM0 kernel driver instructions](https://github.com/Xinyuan-LILYGO/lilygo-linux-dtoverlays/tree/master/boards/T-DisplayCM0).

* **Q. Does every device include LoRa, GNSS, and LTE-M?**<br>
  A. Every T-Display-CM0 includes LR2021 LoRa as standard. GNSS, LTE-M, keyboard, and battery functionality depends on the fitted expansion modules. Check your selected hardware configuration before using the corresponding applications.

## Changelog

| Version | Date | Notes |
| :------: | :------: | :------: |
| V0.3 hardware version | 2026-11-03 | Initial commercial release |
