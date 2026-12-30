---
title: T-Display Keyboard Expansion
show_source: false
tags: Keyboard, TCA8418, BQ25896, BQ27220, DRV2605, XL9535, nRF9151, LTE-M, GNSS, T-Display-CM0, T-Display-K230
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t-display-cm0?variant=53786417987765" />
<SkuBadge sku="K256-04" />

<ImageGallery :columns="3" :images="[
  { src: '/products/t-display-series/t-display-keyboard-expansion/index/image/t-display-keyboard-expansion-1.jpg', alt: 'T-Display keyboard expansion board front and back' },
  { src: '/products/t-display-series/t-display-keyboard-expansion/index/image/t-display-keyboard-expansion-2.jpg', alt: 'T-Display keyboard expansion contacts and host connector diagram' },
 ]" />

## Overview

T-Display Keyboard Expansion is a detachable physical keyboard and power expansion module for **T-Display-CM0** and **T-Display-K230**. It connects to the host through the 3 × 8 docking contacts and adds a 7 × 10 keyboard matrix, keyboard backlight control, battery charging, and battery fuel-gauge functions.

The module is not a standalone computer. The host board supplies the processor, display, software environment, and board-specific GPIO routing. The optional **nRF9151** style adds LTE-M / NB-IoT / NTN / DECT NR+ modem capability and GNSS (the firmware repository currently targets K230 host integration).

The LILYGO shop page exposes the module as the **Keyboard Only** version of T-Display CM0, with **With nRF9151** and **Without nRF9151** style options. Confirm the selected host, modem option, and included accessories before ordering.


## Quick Start

<ProductFirmwareFlasher />

### Install the Expansion Module

1. Power off the host board and disconnect USB power.
2. Confirm that the host and expansion module use the matching 3 × 8 contact orientation.
3. Mate the docking contacts evenly, then secure the mechanical latches or screws.
4. If the K230 battery positions are used, install two compatible 21700 cells with the correct polarity and turn on the battery switch.
5. Reconnect power and start the host board.

Do not hot-plug the docking contacts. Do not connect an external 3.3 V supply to the expansion module while a battery or USB power source is attached.

### T-Display-CM0

The CM0 factory software provides a **Keyboard** application supporting shifted characters, Caps Lock, and `Fn + F4` / `Fn + F5` keyboard-backlight controls. For the CM0 factory image, see the [LILYGO-UI/pi-gen GitHub repository](https://github.com/LILYGO-UI/pi-gen). For kernel support and Device Tree Overlays, see:

- [T-Display-CM0 GitHub repository](https://github.com/Xinyuan-LilyGO/T-Display-CM0)
- [LILYGO UI organization](https://github.com/LILYGO-UI)
- [T-DisplayCM0 Linux board support](https://github.com/Xinyuan-LilyGO/lilygo-linux-dtoverlays/tree/master/boards/T-DisplayCM0)

### T-Display-K230

Use the board image and BSP from the [T-Display-K230 GitHub repository](https://github.com/Xinyuan-LilyGO/T-Display-K230). The keyboard driver and application support must match the K230 image and hardware revision in use; a standalone K230 keyboard application guide is not yet available.

### nRF9151 Firmware on K230

The nRF9151 firmware repository provides two profiles:

- `serial_modem_k230/` for the K230 Cellular application, LTE, SIM, GNSS, NMEA, and LED behavior
- `at_client_k230/` for low-level AT passthrough and hardware bring-up

The firmware is based on NCS v3.4.0, provides the `build_serial_modem.sh` and `build_at_client.sh` build scripts, supports SWD flashing, and communicates over `/dev/ttyS3` on K230. Follow the repository instructions for the exact firmware revision and flashing precautions.
### Example Applications

<!-- Pending verification: add authoritative examples or mark this platform not applicable. -->

### PlatformIO

<!-- Pending verification: add the PlatformIO configuration or mark this platform not applicable. -->

### Arduino

<!-- Pending verification: add the Arduino configuration or mark this platform not applicable. -->

### Development Platforms

<!-- Pending verification: list supported development platforms or mark them not applicable. -->


## Related Videos

<!-- Pending verification. Add authoritative product information here. -->

## Key Features

- Physical keyboard with a 7 × 10 matrix and TCA8418 keyboard controller
- Keyboard backlight control
- XL9535 I/O expander, used solely to control the 3 user-defined LEDs on the keyboard
- BQ25896 battery charging management and BQ27220 battery fuel gauge
- Support for two standard 21700 battery holders
- 3 × 8 docking interface for T-Display-CM0 and T-Display-K230
- Optional nRF9151 for LTE-M, NB-IoT, NTN, DECT NR+, and GNSS
- USB-C power input with PD 9 V / 12 V charging support
- 180° mechanical rotation

## Specifications

| Parameter | Value |
| :------: | :---- |
| Keyboard controller | TCA8418, 7 × 10 matrix, I2C address `0x34` |
| Charging management | BQ25896, I2C address `0x6B` |
| Battery fuel gauge | BQ27220, I2C address `0x55` |
| Haptic motor | DRV2605L (I2C address `0x5A`) haptic motor driver and vibration motor on V1.1 |
| I/O expander | XL9535 (I2C address `0x20`), used solely to control the 3 user-defined green LEDs on the keyboard (`LED36`–`LED38`: `P03` / `P04` / `P05`, active low) |
| Battery | Two standard 21700 battery positions (one on V1.0 `K256-04-B`) |
| Host interface | 3 × 8 docking contacts; signal assignment depends on the host board |
| Optional modem | Nordic nRF9151; LTE-M / NB-IoT / NTN / DECT NR+ and GNSS support depends on the installed style and firmware |
| Keyboard backlight | Host-controlled |
| Power input | USB-C 5 V, supports PD 9 V / 12 V charging |
| Module dimensions | Not yet publicly available |


## Pinout

<img src="/products/t-display-series/t-display-keyboard-expansion/index/image/t-display-keyboard-expansion-2.jpg" alt="T-Display Keyboard Expansion connector pin diagram" width=100%>



### Pin Mapping



#### Keyboard and indicators

The keyboard expansion module shares one I2C bus for its peripherals.

| T-Display-CM0 | SDA | SCL | KEY_INT | KEY_RST | LED_PWM (backlight) |
| :------: | :----: | :----: | :----: | :----: | :----: |
| T-Display-CM0 | CM0_SDA1 | CM0_SCL1 | GPIO23 | GPIO5 | GPIO12 |

| T-Display-K230 | SDA | SCL | KEY_INT | KEY_RST | LED_PWM (backlight) |
| :------: | :----: | :----: | :----: | :----: | :----: |
| T-Display-K230 | GPIO47 | GPIO46 | GPIO42 | GPIO43 | GPIO52 / PWM4 |

> On the V1.1 baseboard, `KEY_RST` is reassigned as the DRV2605L enable signal `MOT-EN`. The TCA8418 reset pin is no longer connected and this signal must remain high.

#### nRF9151 host mapping

| T-Display-CM0 | Enable | Host TX → nRF9151 RX1 (P0.26) | Host RX ← nRF9151 TX1 (P0.27) |
| :------: | :----: | :----: | :----: |
| T-Display-CM0 | GPIO22 | GPIO0 | GPIO8 |

| T-Display-K230 | Enable | Host TX → nRF9151 RX1 (P0.26) | Host RX ← nRF9151 TX1 (P0.27) |
| :------: | :----: | :----: | :----: |
| T-Display-K230 | GPIO2 | GPIO28 (UART3 TX, /dev/ttyS3) | GPIO29 (UART3 RX) |

#### T-Display-CM0

The CM0 keyboard expansion interface uses 3 × 8 contacts with the signal order below. Keep the physical orientation shown in the [CM0 expansion diagram](/products/t-display-series/t-display-cm0/index/image/t-display-cm0-expansion.jpg) when mating the boards.

| Contact row | Signal 1 | Signal 2 | Signal 3 | Signal 4 | Signal 5 | Signal 6 | Signal 7 | Signal 8 |
| :---------: | :------: | :------: | :------: | :------: | :------: | :------: | :------: | :------: |
| 1 | EXT_RXD0 | GND | 5V | 5V | 27 | SYS-VCC | CM0_SDA1 | GPIO5 |
| 2 | GPIO22 | GND | 3.3V | 5V | GND | SYS-VCC | GND | SYS-VCC |
| 3 | EXT_TXD0 | GND | 3.3V | 5V | GPIO4 | CM0_SCL1 | GPIO23 | GPIO12 |

The expansion module includes the following I2C devices:

| Device | I2C address | Location / note |
| :----: | :---------: | :-------------- |
| TCA8418 keyboard controller | 0x34 | Keyboard expansion module, 7 × 10 matrix |
| BQ25896 charging management | 0x6B | Keyboard expansion module |
| BQ27220 battery gauge | 0x55 | Keyboard expansion module |
| XL9535 I/O expander | 0x20 | Keyboard expansion module; used solely to control the 3 user-defined green LEDs (P03 / P04 / P05, active low) |
| DRV2605L haptic motor driver | 0x5A | V1.1 only |

#### T-Display-K230

The K230 3 × 8 keyboard docking contacts are assigned as follows:

| Contact row | Signal 1 | Signal 2 | Signal 3 | Signal 4 | Signal 5 | Signal 6 | Signal 7 | Signal 8 |
| :---------: | :------: | :------: | :------: | :------: | :------: | :------: | :------: | :------: |
| 1 | GPIO6 | GND | 5V | 5V | nRF-14 | VCC | GPIO33 | GPIO43 |
| 2 | GPIO2 | GND | 3.3V | 5V | GND | VCC | GND | nRF-04 |
| 3 | GPIO5 | GND | 3.3V | 5V | nRF-13 | GPIO32 | GPIO46 | GPIO47 |

The main K230-side functional signals are as follows:

| T-Display-K230 | Keyboard I2C SDA | Keyboard I2C SCL | Keyboard interrupt | Keyboard reset | Keyboard backlight | nRF9151 enable | nRF9151 UART TX / RX (interface label) |
| :------: | :----: | :----: | :----: | :----: | :----: | :----: | :----: |
| K230 | GPIO33 | GPIO32 | GPIO46 | GPIO43 | GPIO47 | GPIO2 | GPIO6 / GPIO5 |

#### nRF9151 Host Mapping Caution

For T-Display-CM0, the nRF9151 enable signal is `GPIO22`, and the host UART signals are `GPIO0` (TX) and `GPIO8` (RX).

The K230 runtime connection to the nRF9151 is as follows (see [T-Display-K230-nRF9151](https://github.com/Xinyuan-LilyGO/T-Display-K230-nRF9151)):

| nRF9151 host mapping | Enable / power control | K230 TX → nRF9151 RX | K230 RX ← nRF9151 TX |
| :------------------: | :-------------------: | :------------------: | :------------------: |
| K230 / nRF9151 | GPIO2 (high enables modem) | GPIO28 → P0.26 / UART1 RX | GPIO29 ← P0.27 / UART1 TX |

nRF9151 UART2 (`P0.28` / `P0.29`) is reserved for debug logging at `115200 8N1` with no RTS/CTS hardware flow control. Note that the docking-contact table labels the UART pins as `GPIO5` / `GPIO6`, whereas the runtime firmware uses `GPIO28` / `GPIO29` (`/dev/ttyS3`). Verify the schematic, BSP, and device-tree mapping for your exact hardware revision before wiring or changing firmware.



## Dimensions

Not yet publicly available.

## Package Contents

<img src="/products/t-display-series/t-display-keyboard-expansion/index/image/T-Display_-K230_5.avif" alt="T-Display Keyboard Expansion package contents" width=100%>

## Schematic

- [T-Display Keyboard Expansion V1.1 base board schematic (dual battery / nRF9151)](/products/t-display-series/t-display-keyboard-expansion/index/hardware/T-Display-Keyboard-Expansion_V1.1_Schematic.pdf)
- [T-Display Keyboard Expansion V1.1 base board schematic (single battery / expansion header, without nRF9151)](/products/t-display-series/t-display-keyboard-expansion/index/hardware/T-Display-Keyboard-Expansion_V1.1_Ext_Schematic.pdf)
- [T-Display Keyboard Expansion V1.0 base board schematic (power / battery / nRF9151)](/products/t-display-series/t-display-keyboard-expansion/index/hardware/T-Display-Keyboard-Expansion_V1.0_Schematic.pdf)
- [T-Display Keyboard Expansion keyboard sub-board schematic (shared by V1.0 / V1.1: TCA8418 / XL9535 / backlight)](/products/t-display-series/t-display-keyboard-expansion/index/hardware/T-Display-Keyboard-Expansion_Keyboard_Schematic.pdf)

## Datasheets

- [TCA8418 keyboard controller datasheet](/datasheet/tca8418.pdf)
- [BQ25896 charging management datasheet](/datasheet/bq25896.pdf)
- [BQ27220 battery fuel gauge datasheet](/datasheet/bq27220_en.pdf)
- [XL9535 I/O expander datasheet](/datasheet/XL9535.pdf)
- [DRV2605L haptic motor driver datasheet](/datasheet/drv2605l.pdf)
- [nRF9151 product specification (V1.1)](/datasheet/nRF9151_PS_v1.1.pdf)

## Software Development

- [T-Display-CM0 Linux Device Tree Overlays and drivers](https://github.com/Xinyuan-LilyGO/lilygo-linux-dtoverlays/tree/master/boards/T-DisplayCM0)
- [T-Display-K230 Linux Device Tree Overlays and drivers](https://github.com/Xinyuan-LilyGO/lilygo-linux-dtoverlays/tree/master/boards/T-Display-K230)
- [T-Display-K230-nRF9151 firmware source repository](https://github.com/Xinyuan-LilyGO/T-Display-K230-nRF9151)

### nRF9151 Firmware Source and Downloads

The nRF9151 firmware source code is maintained in [T-Display-K230-nRF9151](https://github.com/Xinyuan-LilyGO/T-Display-K230-nRF9151) (based on NCS v3.4.0) and provides two application firmware profiles:

| Firmware profile | Purpose | Source path | Firmware download / build |
| :--------------: | :------ | :---------- | :------------------------ |
| `serial_modem_k230` (recommended) | Based on Nordic Serial LTE Modem; intended for the K230 Cellular application (LTE, SIM, GNSS, NMEA, nRF Cloud / A-GNSS, and LED control) | [serial_modem_k230/](https://github.com/Xinyuan-LilyGO/T-Display-K230-nRF9151/tree/main/serial_modem_k230) (upstream submodule [ncs-serial-modem](https://github.com/nrfconnect/ncs-serial-modem)) | Download the [v1.99.3 firmware archive (ZIP)](https://github.com/Xinyuan-LilyGO/T-Display-K230-nRF9151/releases/download/v1.99.3/t-display-nrf9151-v1.99.3.zip) from [GitHub Releases](https://github.com/Xinyuan-LilyGO/T-Display-K230-nRF9151/releases) and extract `v1.99.3/tfm_merged_v1.99.3.hex`. To build from source, clone the repository and run `./build_serial_modem.sh`. |
| `at_client_k230` | Based on Nordic `at_client`; intended for low-level UART connectivity and hardware bring-up | [at_client_k230/](https://github.com/Xinyuan-LilyGO/T-Display-K230-nRF9151/tree/main/at_client_k230) | No standalone prebuilt release asset is currently published on GitHub Releases; clone the repository and run `./build_at_client.sh` to build `tfm_merged.hex` |

> **Note:** `tfm_merged.hex` contains only TF-M and the nRF9151 application-core firmware; it does not include the cellular modem firmware package (`mfw_nrf91x1_*.zip`). Factory units are pre-flashed with the LTE modem firmware [mfw_nrf91x1_2.0.4.zip](https://nsscprodmedia.blob.core.windows.net/prod/software-and-other-downloads/sip/nrf91x1-sip/nrf91x1-lte-modem-firmware/mfw_nrf91x1_2.0.4.zip). To switch to other modem packages such as NTN satellite firmware, download them from the [Nordic nRF9151 download page](https://www.nordicsemi.com/Products/nRF9151/Download).

### nRF9151 Communication Protocols

Both firmware profiles share the same UART physical link and serial parameters:

- **Serial link:** nRF9151 `UART1` (`TX1 = P0.27`, `RX1 = P0.26`) connects to K230 `/dev/ttyS3` (`GPIO29` / `GPIO28`); `UART2` (`P0.29` / `P0.28`) is reserved for debug log output.
- **Serial settings:** `115200 bps`, `8N1`, **hardware flow control disabled (no RTS/CTS)**; line endings accept `CR`, `LF`, or `CRLF`.
- **Enable control:** K230 `GPIO2` high enables the nRF9151; low disables it.

The communication protocols supported by the two firmware profiles are as follows:

| Firmware profile | Communication protocol | Supported scope and key commands | Protocol reference |
| :--------------: | :--------------------- | :------------------------------- | :----------------- |
| `serial_modem_k230` | Standard nRF91 Modem AT commands + Nordic Serial LTE Modem (SLM) extended AT commands + K230 custom AT commands | Supports standard `AT+` / `AT%` commands (cellular registration, SIM, system mode, etc.), SLM `AT#` command groups (SMS, MQTT, HTTP, CoAP, GNSS, nRF Cloud / A-GNSS, `AT#XNRFPROV` device provisioning, and `AT#XSMVER` version query; UART DFU `AT#XDFU*` is disabled in the current build), and K230 custom commands: `AT#XNMEA=0` / `1` (toggle `#XGNSSNMEA` NMEA URC output) and `AT#XK230LED=0` / `1` / `2` (control the `P0.23` LED: off / on / auto) | [K230 nRF9151 AT Command Guide](https://github.com/Xinyuan-LilyGO/T-Display-K230-nRF9151/blob/main/docs/AT_COMMANDS.MD), [Nordic nRF91 AT Commands Reference Guide v0.7.1](https://docs.nordicsemi.com/r/bundle/ref_at_commands_nrf91x1/page/ref/at_commands/intro_nrf91x1.html), [ncs-serial-modem upstream docs](https://github.com/nrfconnect/ncs-serial-modem/tree/main/doc/app) |
| `at_client_k230` | Standard nRF91 Modem AT command passthrough (`CONFIG_AT_HOST_LIBRARY`) | Passes standard `AT` / `AT+` / `AT%` commands and responses directly between UART1 and the nRF9151 modem core (such as `AT+CFUN`, `AT+CPIN?`, `AT+CEREG?`, `AT%XSIM?`, and `AT+CGMR`); does not include SLM `AT#` application extensions or K230 custom commands | [Nordic nRF91 AT Commands Reference Guide v0.7.1](https://docs.nordicsemi.com/r/bundle/ref_at_commands_nrf91x1/page/ref/at_commands/intro_nrf91x1.html) |

## FAQ

* **Q. Is this the same product as the older T-Display-Keyboard?**<br>
  A. No. This page documents the detachable expansion module for T-Display-CM0 and T-Display-K230. The existing [T-Display-Keyboard documentation](../t-display-keyboard/) describes a separate ESP32 T-Display product with an integrated keyboard shell.

* **Q. Does installing the keyboard automatically provide LTE or GNSS?**<br>
  A. No. LTE and GNSS require the optional nRF9151 version and corresponding host-side firmware. The nRF9151 firmware repository currently covers K230 integration only and does not include a CM0 firmware guide.

* **Q. What should I check if the keyboard is not detected?**<br>
  A. Power off and reseat the 3 × 8 docking contacts, confirm the host-specific orientation, then scan the host I2C bus. The keyboard-controller I2C address is `0x34`. On K230, the keyboard I2C bus uses `GPIO33` (SDA) / `GPIO32` (SCL), with interrupt `GPIO46` and reset `GPIO43`.

* **Q. What should I check if the nRF9151 does not respond on K230?**<br>
  A. Confirm that the modem-enable signal is high, that the K230 image exposes `/dev/ttyS3`, and that hardware flow control is disabled. Then verify the interface-labeled `GPIO5` / `GPIO6` versus the runtime `GPIO28` / `GPIO29` mapping against your exact hardware revision.

## Changelog

The keyboard expansion PCB has two hardware revisions, V1.0 and V1.1 (the keyboard sub-board is unchanged; V1.1 updates the base board only). Their PCB configurations are separate from the shop's **Keyboard Only**, **With nRF9151**, and **Without nRF9151** listing styles. The V1.0 PCB includes nRF9151, BQ25896, PD fast charging, the TCA8418 keyboard controller, and two battery positions; the V1.1 base board adds the DRV2605L haptic motor driver and vibration motor, along with a 5 V boost input isolation switch and a dedicated LDO for the GNSS antenna.

| Product revision | SKU | Configuration |
| :--------------: | :--: | :------------ |
| V1.0 | `K256-04` | Full-featured configuration |
| V1.0 | `K256-04-A` | Without nRF9151 |
| V1.0 | `K256-04-B` | Without nRF9151; one battery position removed and the space changed to an expansion connector |
| V1.1 | `K256-04` | Full-featured configuration; adds the DRV2605L haptic motor driver and vibration motor |
| V1.1 | `K256-04-A` | Without nRF9151; adds the DRV2605L haptic motor driver and vibration motor |


## Compatible Host Boards

| Host board | Docking interface | Keyboard and power functions | nRF9151 documentation |
| :--------: | :---------------: | :---------------------------: | :--------------------: |
| T-Display-CM0 | 3 × 8 keyboard expansion contacts | TCA8418, XL9535 (controls 3 user-defined LEDs), BQ25896, and BQ27220 | CM0 host-side runtime integration is not yet documented |
| T-Display-K230 | 3 × 8 keyboard docking contacts | TCA8418, XL9535 (controls 3 user-defined LEDs), BQ25896, and BQ27220 | K230-side UART, enable GPIO, build, flash, and test instructions are available |

For the host-board pin orientation, use the corresponding diagram in the [T-Display-CM0 documentation](../t-display-cm0/) or [T-Display-K230 documentation](../t-display-k230/). The contact positions are host-specific even though the mechanical expansion is shared.


## Product Comparison

| Revision | SKU | TCA8418 Keyboard | PD Fast Charging | BQ25896 Charging Management | Battery Count | nRF9151 GPS & NB-IoT | DRV2605 & Vibration Motor |
| :------: | :-: | :--------------: | :--------------: | :-------------------------: | :-----------: | :------------------: | :-----------------------: |
| V1.0 | K256-04 | ✅ | ✅ | ✅ | 2 | ✅ | ❌ |
| V1.0 | K256-04-A | ✅ | ✅ | ✅ | 2 | ❌ | ❌ |
| V1.0 | K256-04-B | ✅ | ✅ | ✅ | 1 | ❌ | ❌ |
| V1.1 | K256-04 | ✅ | ✅ | ✅ | 2 | ✅ | ✅ |
| V1.1 | K256-04-A | ✅ | ✅ | ✅ | 2 | ❌ | ✅ |

> **Note:** On V1.0 `K256-04-B`, one battery position is removed and replaced with an expansion connector.
