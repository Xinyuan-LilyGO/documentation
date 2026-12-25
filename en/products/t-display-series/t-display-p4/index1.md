---
title: T-Display P4
show_source: false
tags: ESP32-P4, MIPI, AMOLED, LoRa, GPS, ESP32-C6
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t-display-p4" />
<SkuBadge sku="H753" />
<ImageGallery :columns="3" :images="[
  { src: '/products/t-display-series/t-display-p4/index/image/t-display-p4-1.jpg', alt: 'T-Display P4 front view' },
  { src: '/products/t-display-series/t-display-p4/index/image/t-display-p4-2.jpg', alt: 'T-Display P4 physical image' },
  { src: '/products/t-display-series/t-display-p4/index/image/t-display-p4-amoled.jpg', alt: 'T-Display P4 AMOLED pin diagram' }
]" />

## Overview

T-Display P4 is a multi-functional development board based on **ESP32-P4** (16 MB Flash) for complex graphics, multimedia, and IoT applications. Features a **4.05-inch MIPI TFT** (540 × 1168) or **4.1-inch AMOLED** (568 × 1232) with capacitive touch, **ESP32-C6** auxiliary processor (Wi-Fi 6 + Bluetooth 5.3, SDIO), an optional **SX1262 or LR2021 LoRa module**, **L76K GPS**, **ES8311 + NS4150B** audio, **AW86224** linear vibration motor, **ICM20948** IMU, **BQ27220** battery monitor, **OV2710** MIPI camera. Supports keyboard expansion board (T-Display-P4-Keyboard) with CC1101, NRF24L01, and NFC (ST25R3916).

## Hardware Notes

The **RST** button on T-Display P4 resets the ESP32-P4 main controller only. It is not a full board power reset. Some onboard peripheral power rails are controlled through I/O expanders such as XL9535, so resetting only the ESP32-P4 may not force every peripheral through a complete power-off and power-on cycle.

If the device enters download mode after power-on, does not boot normally, or cannot recover after pressing **RST**, turn the power switch off first, wait for the board capacitors to discharge, and then turn the device on again. Do not hold **BOOT** during power-on; **BOOT** may put the ESP32-P4 into download mode, making the device appear unable to start normally.

### USB-C Port Usage

T-Display P4 has two USB-C ports, but they are not interchangeable:

| Port | Purpose | Notes |
| :--: | :-- | :-- |
| Right-side `P4.U` | ESP32-P4 data transfer, firmware flashing, serial terminal | Disable RTS / hardware flow control when using a serial terminal. The RTS line can reset the P4 and may cause the device to hang after reset. |
| Left-side USB-C | Charging / power input | Not intended for data transfer or firmware flashing. |

### LoRa External Antenna Warning

Before switching LoRa from the internal antenna to an external antenna in software, connect an antenna suitable for the selected band. Use **MMCX 1** for 400–520 MHz or 830–945 MHz; the LR2021 version additionally uses **MMCX 2** for 2.4 GHz LoRa. Do not transmit without the appropriate antenna connected, otherwise the LoRa radio may be damaged.

The antenna connectors are located beside the LoRa RF module, near the `RF Switch` area along the top edge of the main board. Use the image below to identify the connectors; do not mistake the camera or any other small connector for an antenna connector.

<img src="/products/t-display-series/t-display-p4/index/image/t-display-p4-antenna-ports.png" alt="T-Display P4 antenna connectors" width=70%>

<img src="/products/t-display-series/t-display-p4/index/image/t-display-p4-antenna-settings.png" alt="T-Display P4 antenna setting" width=70%>

### Keyboard Expansion Installation

T-Display-P4-Keyboard uses a small daughterboard and Pogo Pins to connect to the P4 host. Power the device off before installation, and use tweezers or a magnifier if needed. During installation, check that the daughterboard pins are vertical, not bent, and actually enter the connector holes instead of sliding along the outside of the connector.

If the screen shows `xl9555 init fail` or many `init fail` messages, first check whether the keyboard daughterboard and side QWIIC / expansion connector are aligned and making full contact, then power-cycle the device.

## Quick Start

### Example Applications

| Example | ESP-IDF | Description |
| :-----: | :-----: | :---------: |
| [lvgl_9_ui](https://github.com/Xinyuan-LilyGO/T-Display-P4/tree/main/firmware/deprecated/%5BT-Display-P4%5D%5Blvgl_9_ui%5D) | ✓ | Factory firmware (current repository marks this path deprecated) |
| Former `screen_camera` reference | — | [Current firmware directory](https://github.com/Xinyuan-LilyGO/T-Display-P4/tree/main/firmware); the former `main/examples/screen_camera` path is absent from the current repository |
| [sx1262_lora_send_receive](https://github.com/Xinyuan-LilyGO/T-Display-P4/tree/main/main/examples/sx1262_lora_send_receive) | ✓ | SX1262 LoRa send/receive |
| [L76K datasheet](https://github.com/Xinyuan-LilyGO/T-Display-P4/blob/main/docs/L76KB-A58.pdf) | — | The former `main/examples/l76k` path is absent from the current repository |
| [es8311_sd_wav](https://github.com/Xinyuan-LilyGO/T-Display-P4/tree/main/main/examples/es8311_sd_wav) | ✓ | Audio codec and SD WAV playback |
| [Deep-sleep firmware](https://github.com/Xinyuan-LilyGO/T-Display-P4/tree/main/firmware/sleep) | ✓ | Deep sleep firmware; the former `main/examples/deep_sleep` path is absent |
| [ICM20948 datasheet](https://github.com/Xinyuan-LilyGO/T-Display-P4/blob/main/docs/ICM20948.pdf) | — | The former `main/examples/icm20948` path is absent from the current repository |
| [AW86224 datasheet](https://github.com/Xinyuan-LilyGO/T-Display-P4/blob/main/docs/AW86224AFCR.pdf) | — | The former `main/examples/aw86224` path is absent from the current repository |
| [xiaozhi](https://github.com/78/xiaozhi-esp32) | ✓ | XiaoZhi AI chatbot |

> The current GitHub tree does not contain several example paths listed by older product materials. The replacements above preserve the original references as a documented path conflict and point to the closest current official resource. Verify whether dedicated source examples have moved to another branch or repository.

### ESP-IDF (Primary)

1. Install [Visual Studio Code](https://code.visualstudio.com/) and the **ESP-IDF** extension
2. Clone the repository:
   ```shell
   git clone --recursive https://github.com/Xinyuan-LilyGO/T-Display-P4.git
   git submodule update --init --recursive
   ```
3. Install [ESP-IDF v5.4.1](https://dl.espressif.cn/dl/esp-idf/?idf=4.4) and configure the extension
4. Open "SDK Configuration Editor", select the example to build and the screen type, click Save
5. Set target to **ESP32P4**, click "Build Project", then "Flash Project"

### PlatformIO

1. Install [Visual Studio Code](https://code.visualstudio.com/) and the **PlatformIO IDE** extension
2. Open the `T-Display-P4` project folder
3. Open `platformio.ini` and select your example
4. Click **✓** to compile, click **→** to upload

### Arduino

Configure board as **ESP32P4 Dev Module** with appropriate settings when Arduino ESP32 adds ESP32-P4 support.

### Development Platforms

1. [ESP-IDF](https://www.espressif.com/en/products/sdks/esp-idf) — Primary platform
2. [Arduino IDE](https://www.arduino.cc/en/software)
3. [PlatformIO](https://platformio.org/)
4. [MicroPython](https://micropython.org/)

## Related Videos

- [T-Display P4 firmware flashing and keyboard guide](https://www.youtube.com/watch?v=QB8p1ywy5ks)
- [How to assemble and set up the T-Display P4 keyboard expansion board](https://www.youtube.com/watch?v=bvEHRLypjYw)
- [T-Display P4 demo with AI voice, camera, LoRa Mesh and QWERTY keyboard](https://www.youtube.com/watch?v=TFWhoT9B1XU)
- [MeshOS demo on T-Display P4](https://www.youtube.com/watch?v=Whhc6ferQ7o)

## Key Features

- ESP32-P4 (16 MB Flash), ESP32-C6 co-processor (Wi-Fi 6 + BT 5.3, SDIO)
- 4.05" MIPI TFT (540 × 1168) or 4.1" AMOLED (568 × 1232), 10-point capacitive touch
- Optional SX1262 (HPD16A) or LR2021 LoRa module, L76K GPS, PCF8563 RTC
- ES8311 + NS4150B audio, AW86224 linear vibration motor
- ICM20948 9-axis IMU, BQ27220 battery monitor, LGS4056H charger
- OV2710 MIPI camera, XL9535 I/O expander
- Keyboard expansion: CC1101, NRF24L01, NFC (ST25R3916), TCA8418 keyboard driver

## Specifications

| Feature | Specification |
| :------------------------------: | :------------------------------: |
| MCU | ESP32-P4 |
| Flash | 16 MB |
| Co-processor | ESP32-C6-FH4, 4 MB PSRAM, SDIO |
| Wi-Fi | Wi-Fi 6 (ESP32-C6) |
| Bluetooth | Bluetooth 5.3 LE (ESP32-C6) |
| Display | 4.05" MIPI TFT (540×1168) / 4.1" AMOLED (568×1232) |
| Touch | 10-point capacitive |
| LoRa | SX1262 (HPD16A) or LR2021 optional module |
| GPS | L76K |
| RTC | PCF8563 |
| Audio | ES8311 codec + NS4150B amplifier |
| Vibration | AW86224 linear motor |
| IMU | ICM20948 nine-axis |
| Battery Monitor | BQ27220 |
| Camera | OV2710 (MIPI) |
| I/O Expander | XL9535 |
| USB | 2 × USB-C (right-side `P4.U` for data / flashing, left-side USB-C for charging / power) |

## Pinout

**AMOLED Version**

<img src="/products/t-display-series/t-display-p4/index/image/t-display-p4-amoled.jpg" alt="T-Display P4 AMOLED pin diagram" width=100%>

**TFT Version**

<img src="/products/t-display-series/t-display-p4/index/image/t-display-p4-tft.jpg" alt="T-Display P4 TFT pin diagram" width=100%>

### Pin Mapping

These mappings apply to the V1 board with an ESP32-C6. V2 uses an ESP32-C5 and different I2C and XL9535 assignments. An empty cell means the other device handles that signal.

#### I/O Expander

| XL9535   | SDA   | SCL   | INT   |
| :------: | :---: | :---: | :---: |
| ESP32-P4 | GPIO7 | GPIO8 | GPIO5 |

#### ESP32-C6 Coprocessor (SDIO)

| ESP32-C6 | D0     | D1     | D2     | D3     | CLK    | CMD    | WAKE        | EN          |
| :------: | :----: | :----: | :----: | :----: | :----: | :----: | :---------: | :---------: |
| ESP32-P4 | GPIO14 | GPIO15 | GPIO16 | GPIO17 | GPIO18 | GPIO19 |             |             |
| XL9535   |        |        |        |        |        |        | XL9535-IO13 | XL9535-IO14 |

#### Display

| Display  | BL     | RST         |
| :------: | :----: | :---------: |
| ESP32-P4 | GPIO51 |             |
| XL9535   |        | XL9535-IO02 |

Only the TFT version uses GPIO51 for backlight control.

#### Touch

| Touch    | SDA   | SCL   | RST         | INT         |
| :------: | :---: | :---: | :---------: | :---------: |
| ESP32-P4 | GPIO7 | GPIO8 |             |             |
| XL9535   |       |       | XL9535-IO03 | XL9535-IO04 |

#### Camera

| OV2710   | SDA    | SCL    |
| :------: | :----: | :----: |
| ESP32-P4 | GPIO20 | GPIO21 |

#### LoRa

| SX1262 / LR2021 | CS     | BUSY  | SCLK  | MOSI  | MISO  | RST         | DIO1        |
| :-------------: | :----: | :---: | :---: | :---: | :---: | :---------: | :---------: |
| ESP32-P4        | GPIO24 | GPIO6 | GPIO2 | GPIO3 | GPIO4 |             |             |
| XL9535          |        |       |       |       |       | XL9535-IO16 | XL9535-IO17 |

#### GNSS

| L76K     | TX     | RX     | WAKE        |
| :------: | :----: | :----: | :---------: |
| ESP32-P4 | GPIO22 | GPIO23 |             |
| XL9535   |        |        | XL9535-IO11 |

#### Audio

| ES8311   | SDA    | SCL    | ADC    | DAC    | BCLK   | MCLK   | LRCK  | Power EN    |
| :------: | :----: | :----: | :----: | :----: | :----: | :----: | :---: | :---------: |
| ESP32-P4 | GPIO20 | GPIO21 | GPIO11 | GPIO10 | GPIO12 | GPIO13 | GPIO9 |             |
| XL9535   |        |        |        |        |        |        |       | XL9535-IO06 |

#### IMU

| ICM20948 | SDA    | SCL    | INT         |
| :------: | :----: | :----: | :---------: |
| ESP32-P4 | GPIO20 | GPIO21 |             |
| XL9535   |        |        | XL9535-IO07 |

#### Haptic Driver

| AW86224  | SDA    | SCL    |
| :------: | :----: | :----: |
| ESP32-P4 | GPIO20 | GPIO21 |

#### RTC

| PCF8563  | SDA   | SCL   | INT         |
| :------: | :---: | :---: | :---------: |
| ESP32-P4 | GPIO7 | GPIO8 |             |
| XL9535   |       |       | XL9535-IO12 |

#### Battery Gauge

| BQ27220  | SDA   | SCL   |
| :------: | :---: | :---: |
| ESP32-P4 | GPIO7 | GPIO8 |

The XL9535, touch controller, RTC, and battery gauge share GPIO7 (SDA) and GPIO8 (SCL). The camera, ES8311, ICM20948, and AW86224 share GPIO20 (SDA) and GPIO21 (SCL).

#### TF Card (SDIO)

| TF       | D0     | D1     | D2     | D3     | CLK    | CMD    | Power EN    |
| :------: | :----: | :----: | :----: | :----: | :----: | :----: | :---------: |
| ESP32-P4 | GPIO39 | GPIO40 | GPIO41 | GPIO42 | GPIO43 | GPIO44 |             |
| XL9535   |        |        |        |        |        |        | XL9535-IO15 |

The TF card power enable is **active low**.

#### Ethernet (RMII)

| IP101    | REF_CLK | MDC    | MDIO   | TX_EN  | TXD0   | TXD1   | CRS_DV | RXD0   | RXD1   | ETH_RST     |
| :------: | :-----: | :----: | :----: | :----: | :----: | :----: | :----: | :----: | :----: | :---------: |
| ESP32-P4 | GPIO50  | GPIO31 | GPIO52 | GPIO49 | GPIO34 | GPIO35 | GPIO28 | GPIO29 | GPIO30 |             |
| XL9535   |         |        |        |        |        |        |        |        |        | XL9535-IO05 |

T-Display P4 is available in AMOLED and TFT versions. The LR2021 version adds `MMCX 2` for 2.4 GHz LoRa, while `MMCX 1` is used for 400–520 MHz and 830–945 MHz. See [t_display_p4_config.h](https://github.com/Xinyuan-LilyGO/lilygo_device_driver/blob/main/src/device/t_display_p4/config.h) and [t_display_p4_keyboard_config.h](https://github.com/Xinyuan-LilyGO/lilygo_device_driver/blob/main/src/device/t_display_p4/keyboard_expansion_config.h) for the complete definitions.

## Dimensions

## Package Contents

> **Pending verification:** No package list is recorded in this repository snapshot.

## Schematic

* [T-Display P4 V1.0 schematic (4.05-inch TFT)](/products/t-display-series/t-display-p4/index/hardware/T-Display-P4_V1.0-H0405S002T002-V0_202601061148.pdf)
* [T-Display P4 V1.0 schematic (4.1-inch AMOLED)](/products/t-display-series/t-display-p4/index/hardware/T-Display-P4_V1.0-H0410S001AMT001-V0_202601061148.pdf)

## Datasheets

* [ESP32-P4 Datasheet](/datasheet/esp32-p4_datasheet_en.pdf)
* [ESP32-C6-MINI-1U Datasheet](/datasheet/esp32-c6-mini-1_mini-1u_datasheet_en.pdf)
* [SX1261/SX1262 Datasheet](/datasheet/DS_SX1261-2_V2_1.pdf)
* [ES8311 Datasheet](/datasheet/ES8311.pdf)
* [ICM20948 Datasheet](/datasheet/ICM20948.pdf)
* [BQ27220 Datasheet](/datasheet/bq27220_en.pdf)
* [L76K Datasheet](/datasheet/L76KB-A58.pdf)
* [PCF8563 Datasheet](/datasheet/PCF8563.pdf)

## Software Development

* [T-Display-P4 GitHub Repository](https://github.com/Xinyuan-LilyGO/T-Display-P4)

### Dependent Libraries

* (ESP-IDF based — all dependencies managed via IDF component manager)

## FAQ

* **Q. Why does my board keep failing to upload programs?**
  A. Hold down the **BOOT** button and try uploading again.

* **Q. Why does the screen show many `init fail` initialization errors?**
  A. This is usually caused by the side QWIIC / expansion connector or keyboard daughterboard not being fully seated. Power off the board first, then check whether the connector is fully inserted, tilted, whether the Pogo Pins are aligned with the connector holes, and whether any pins are bent or loose. Power the board on again after reconnecting it.

  <img src="/products/t-display-series/t-display-p4/index/image/t-display-p4-qwiic-connector.png" alt="T-Display P4 QWIIC connector check position" width=100%>

* **Q. What should I watch out for when using the external LoRa antenna?**
  A. Connect an antenna suitable for the selected band before enabling external antenna mode. Use **MMCX 1** for 400–520 MHz or 830–945 MHz; the LR2021 version uses **MMCX 2** for 2.4 GHz LoRa. Do not transmit without an antenna connected, otherwise the LoRa radio may be damaged.

* **Q. Can both USB-C ports flash firmware?**
  A. No. The right-side `P4.U` port is for data transfer and firmware flashing. The left-side USB-C port is for charging / power only. Disable RTS / hardware flow control when using a serial terminal on `P4.U`.

* **Q. Keyboard test output is incorrect?**
  A. Known feedback: `Shift + h` should output comma `,`, but some keyboard test application versions output apostrophe `'`, and the `'` key position is incorrect. Update to a later fixed keyboard test firmware or application.

* **Q. ESP32-C6 cannot connect to Wi-Fi?**
  A. First update the ESP32-C6 coprocessor firmware using the C6 flashing flow in Quick Start, then flash the ESP32-P4 main processor back to factory firmware or a normal application firmware. If the latest firmware still cannot connect to Wi-Fi, record the C6 firmware version, P4 firmware version, and connection log for feedback.

* **Q. Why can't I get a GPS fix in the factory firmware?**
  A. Test outdoors or in an area with good GPS signal. Check the [latest factory firmware](https://github.com/Xinyuan-LilyGO/T-Display-P4/tree/main/firmware).

* **Q. Battery not charging when powered off or battery life very short?**
  A. T-Display-P4 supports charging when off. Factory firmware runs ~3–5 hours (no sleep). For sleep, use the `deep_sleep` example.

* **Q. ESP-IDF menuconfig reports `asyncio.exceptions.LimitOverrunError`?**
  A. This is a bug in esp-idf v5.4–v5.5. In `esp-idf-v5.x/tools/idf_py_actions/tools.py` line 351, change `limit=1024 * 256` to `limit=1024 * 512`.

## Changelog

| Version | Release Date | Update Description |
| :-----: | :----------: | :----------------: |
| T-Display-P4 V1.0 | 2025-06-13 | Initial version |
| T-Display-P4-Keyboard V1.0 | 2025-09-12 | Keyboard expansion board initial version |
