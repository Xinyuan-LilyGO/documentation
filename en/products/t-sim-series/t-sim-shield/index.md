---
title: T-Sim Shield
show_source: false
tags: Sim Series, Expansion Board, LoRa, Current Sensing, RS485, INA3221
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t-sim-shield" />
<SkuBadge sku="H783-01" />
<SkuBadge sku="H783" />
<SkuBadge sku="H783-04" />
<SkuBadge sku="H783-02" />
<SkuBadge sku="H783-03" />
<ImageGallery :columns="3" :images="[
  { src: '/products/t-sim-series/t-sim-shield/index/image/t-sim-shield-1.jpg', alt: 'T-Sim Shield front view' }
]" />

## Overview

T-Sim Shield is a multifunction expansion board designed for the **LilyGo T-Sim Series**. Integrates **INA3221** triple-channel current sensing, **SX1262 LoRa** long-range transceiver, **RS485** (hardware auto direction control), **7–36 V DC** wide-voltage input (with 5 V/2 A regulated output), I2C/SPI expansion interfaces, and SD card slot (remapped SPI). Compatible with all LilyGo T-Sim series mainboards via a stackable connector.

This expansion board is not a standalone host board and must be stacked with a compatible T-Sim mainboard. GPIO and jumper settings depend on the connected mainboard model.

> **Important:** Always verify jumper cap and DIP switch settings before powering on. Incorrect configuration may cause hardware damage.

## Quick Start

> See the same-directory [Quick Start Guide](quick-start.md) for detailed steps.

<ProductFirmwareFlasher />

### Example Applications

| Example | PlatformIO/Arduino | ESP-IDF | Description |
| :-----: | :----------------: | :-----: | :---------: |
| [SimShield_LoRaWAN](https://github.com/Xinyuan-LilyGO/LilyGo-Modem-Series/tree/main/examples/SimShield_LoRaWAN/) | ✓ | | LoRaWAN communication |
| [SimShield_LoRaReceive](https://github.com/Xinyuan-LilyGO/LilyGo-Modem-Series/tree/main/examples/SimShield_LoRaReceive/) | ✓ | | LoRa receive |
| [SimShield_LoRaTransmit](https://github.com/Xinyuan-LilyGO/LilyGo-Modem-Series/tree/main/examples/SimShield_LoRaTransmit/) | ✓ | | LoRa transmit |
| [SimShieldCurrentSensor](https://github.com/Xinyuan-LilyGO/LilyGo-Modem-Series/tree/main/examples/SimShieldCurrentSensor/) | ✓ | | INA3221 current sensing |
| [SimShieldFactory](https://github.com/Xinyuan-LilyGO/LilyGo-Modem-Series/tree/main/examples/SimShieldFactory/) | ✓ | | Factory test |
| [SerialRS485](https://github.com/Xinyuan-LilyGO/LilyGo-Modem-Series/tree/main/examples/SerialRS485/) | ✓ | | RS485 communication |

### PlatformIO

1. Install [Visual Studio Code](https://code.visualstudio.com/) and [Python](https://www.python.org/)
2. Search for and install the **PlatformIO IDE** extension in VS Code
3. Clone the [LilyGo-Modem-Series](https://github.com/Xinyuan-LilyGO/LilyGo-Modem-Series) repository
4. Open `platformio.ini` and uncomment the desired example
5. Click **✓** to compile, click **→** to upload

### Arduino

Refer to the mainboard-specific Quick Start guide. Use the same libraries and Arduino settings as the matched T-Sim mainboard.

### Development Platforms

1. [PlatformIO](https://platformio.org/)
2. [Arduino IDE](https://www.arduino.cc/en/software)


## Related Videos

<!-- Pending verification. Add authoritative product information here. -->

## Key Features

- INA3221 triple-channel current sensing (battery charge/discharge monitoring)
- SX1262 LoRa transceiver (long-range wireless)
- 7–36 V DC wide-voltage input, 5 V/2 A output
- RS485 (hardware auto direction control, ≤115200 baud)
- SD card slot (SPI remapped from mainboard), I2C/SPI expansion

## Specifications

| Feature | Specification |
| :------------------------------: | :------------------------------: |
| Current Sensing | INA3221, 3 channels |
| LoRa | SX1262 (SPI) |
| RS485 | Hardware auto direction (ADCDC) |
| DC Input | 7–36 V |
| Battery Input | 4.2 V max |
| 5 V Output | Max 2 A |
| Compatibility | All LilyGo T-Sim series mainboards |

## Pinout

<img src="/products/t-sim-series/t-sim-shield/index/image/t-sim-shield-pin.jpg" alt="T-Sim Shield pinout diagram" width=100%>

### Pin Mapping


#### SIM7000G / A7670X / A7608X (ESP32)

![SIM7000G, A7608X, and A7670X ESP32 configuration](/products/t-sim-series/t-sim-shield/index/image/sim7000_a7608_a7670_esp32.png)

| Jumper or switch | Setting | Description |
| :--- | :---: | :--- |
| J25 | IO → LP2 | Select logic level |
| J21 | RP1 → 5V | Select 5 V power |
| SW3 | ON | Enable this configuration |
| SW1/SW2/SW4 | OFF | Must be off |

Applicable models [SIM7000G-ESP32](https://lilygo.cc/products/t-sim7000g), [A7608X-ESP32](https://lilygo.cc/products/t-a7608e-h), and [A7670X-ESP32](https://lilygo.cc/products/t-sim-a7670e).

> **Note:** A7670X/A7608X requires resistor removal before using the T-Sim Shield. See [this issue](https://github.com/Xinyuan-LilyGO/LilyGo-Modem-Series/issues/160#issuecomment-2409860411).

| SIM7000G / A7670X / A7608X (ESP32) | SIMSHIELD_MOSI | SIMSHIELD_MISO | SIMSHIELD_SCK | SIMSHIELD_SD_CS | SIMSHIELD_RADIO_BUSY | SIMSHIELD_RADIO_CS | SIMSHIELD_RADIO_IRQ | SIMSHIELD_RADIO_RST | SIMSHIELD_RS_RX | SIMSHIELD_RS_TX | SIMSHIELD_SDA | SIMSHIELD_SCL |
| :------: | :------: | :------: | :------: | :------: | :------: | :------: | :------: | :------: | :------: | :------: | :------: | :------: |
| ESP32 | 23 | 19 | 18 | 32 | 39 | 5 | 34 | 15 | 13 | 14 | 21 | 22 |

#### SIM7600X (ESP32)

![SIM7600X ESP32 configuration](/products/t-sim-series/t-sim-shield/index/image/sim7600_esp32.png)

| Jumper or switch | Setting | Description |
| :--- | :---: | :--- |
| J25 | IO → BAT | Select battery power |
| J21 | RP2 → 5V | Select 5 V power |
| SW3 | ON | Enable this configuration |
| SW1/SW2/SW4 | OFF | Must be off |

Applicable model [SIM7600X-ESP32](https://lilygo.cc/products/t-sim7600).

> **Note:** GPIO32 (SD CS), GPIO34 (RADIO IRQ), and GPIO12 (RS RX) are occupied by the T-Sim Shield and are reused as SIM7600 DTR, STATUS, and LED signals. Do not use them for another purpose.

#### SIM7670G (ESP32-S3)

![SIM7670G ESP32-S3 configuration](/products/t-sim-series/t-sim-shield/index/image/sim7670g_esp32s3.png)

| Jumper or switch | Setting | Description |
| :--- | :---: | :--- |
| J25 | IO → LP2 | Select logic level |
| J21 | RP1 → 5V | Select 5 V power |
| SW2 | ON | Enable this configuration |
| SW1/SW3/SW4 | OFF | Must be off |

Applicable model [SIM7670G-ESP32S3](https://lilygo.cc/products/t-sim-7670g-s3).

| SIM7670G (ESP32-S3) | SIMSHIELD_MOSI | SIMSHIELD_MISO | SIMSHIELD_SCK | SIMSHIELD_SD_CS | SIMSHIELD_RADIO_BUSY | SIMSHIELD_RADIO_CS | SIMSHIELD_RADIO_IRQ | SIMSHIELD_RADIO_RST | SIMSHIELD_RS_RX | SIMSHIELD_RS_TX | SIMSHIELD_SDA | SIMSHIELD_SCL |
| :------: | :------: | :------: | :------: | :------: | :------: | :------: | :------: | :------: | :------: | :------: | :------: | :------: |
| ESP32-S3 | 15 | 7 | 16 | 46 | 38 | 39 | 6 | 40 | 41 | 42 | 2 | 1 |

#### A7608X (ESP32-S3)

![A7608X ESP32-S3 configuration](/products/t-sim-series/t-sim-shield/index/image/a7608_esp32s3.png)

| Jumper or switch | Setting | Description |
| :--- | :---: | :--- |
| J25 | IO → LP2 | Select logic level |
| J21 | Not connected | — |
| SW2 | ON | Enable this configuration |
| SW1/SW3/SW4 | OFF | Must be off |

Applicable model [A7608X-ESP32S3](https://lilygo.cc/products/t-a7608e-h).

| A7608X (ESP32-S3) | SIMSHIELD_MOSI | SIMSHIELD_MISO | SIMSHIELD_SCK | SIMSHIELD_SD_CS | SIMSHIELD_RADIO_BUSY | SIMSHIELD_RADIO_CS | SIMSHIELD_RADIO_IRQ | SIMSHIELD_RADIO_RST | SIMSHIELD_RS_RX | SIMSHIELD_RS_TX | SIMSHIELD_SDA | SIMSHIELD_SCL |
| :------: | :------: | :------: | :------: | :------: | :------: | :------: | :------: | :------: | :------: | :------: | :------: | :------: |
| ESP32-S3 | 11 | 10 | 12 | 45 | 38 | 39 | 9 | 40 | 41 | 42 | 2 | 1 |

#### SIM7080G (ESP32-S3 PMU)

![SIM7080G ESP32-S3 configuration](/products/t-sim-series/t-sim-shield/index/image/sim7080g_esp32s3.png)

| Jumper or switch | Setting | Description |
| :--- | :---: | :--- |
| J25 | Not connected | — |
| J21 | Not connected | — |
| SW4 | ON | Enable this configuration |
| SW1/SW2/SW3 | OFF | Must be off |

> **Important:** For SIM7080G, solder the positive terminal of the 18650 holder to the specified position and remove the mainboard 18650 battery holder. Leave the `DC5` and `VSYS` pins unconnected.

![SIM7080G soldering diagram](/products/t-sim-series/t-sim-shield/index/image/h606-sim7080.png)

Applicable model [SIM7080G-ESP32S3](https://lilygo.cc/products/t-sim7080-s3).

| SIM7080G (ESP32-S3 PMU) | SIMSHIELD_MOSI | SIMSHIELD_MISO | SIMSHIELD_SCK | SIMSHIELD_SD_CS | SIMSHIELD_RADIO_BUSY | SIMSHIELD_RADIO_CS | SIMSHIELD_RADIO_IRQ | SIMSHIELD_RADIO_RST | SIMSHIELD_RS_RX | SIMSHIELD_RS_TX | SIMSHIELD_SDA | SIMSHIELD_SCL |
| :------: | :------: | :------: | :------: | :------: | :------: | :------: | :------: | :------: | :------: | :------: | :------: | :------: |
| ESP32-S3 | 11 | 13 | 12 | 21 | 48 | 45 | 8 | 47 | 2 | 1 | 44 | 43 |

#### Standard series (SIM7000G / A7670X / SIM7670G / SIM7080G)

![Standard series configuration](/products/t-sim-series/t-sim-shield/index/image/standard%20series.png)

| Jumper or switch | Setting | Description |
| :--- | :---: | :--- |
| J25 | IO → LP2 | Select logic level |
| J21 | RP1 → 5V | Select 5 V power |
| SW1 | ON | Enable this configuration |
| SW2/SW3/SW4 | OFF | Must be off |

| Standard series (SIM7000G / A7670X / SIM7670G / SIM7080G) | SIMSHIELD_MOSI | SIMSHIELD_MISO | SIMSHIELD_SCK | SIMSHIELD_SD_CS | SIMSHIELD_RADIO_BUSY | SIMSHIELD_RADIO_CS | SIMSHIELD_RADIO_IRQ | SIMSHIELD_RADIO_RST | SIMSHIELD_RS_RX | SIMSHIELD_RS_TX | SIMSHIELD_SDA | SIMSHIELD_SCL |
| :------: | :------: | :------: | :------: | :------: | :------: | :------: | :------: | :------: | :------: | :------: | :------: | :------: |
| ESP32-S3 | 11 | 13 | 12 | 37 | 15 | 38 | 14 | 39 | 40 | 41 | 3 | 2 |

#### Interface notes

**Battery connection**

![Battery connection](/products/t-sim-series/t-sim-shield/index/image/battery_sokect.png)

Use the jumper cap to connect the external battery interface to the mainboard battery interface. When an external battery is connected, do not install a battery in the mainboard 18650 socket.

**Current monitoring setup**

![Current monitoring](/products/t-sim-series/t-sim-shield/index/image/battery_current_detection_mode.png)

- **Vertical jumper cap:** routes battery current to INA3221 channel 2 for charge and discharge monitoring.
- **No jumper cap:** monitors the terminal-block current.
- Do not connect the terminal block when battery monitoring is selected.

**Current-sense channels**

![Current-sense interface](/products/t-sim-series/t-sim-shield/index/image/intervface.png)

| Channel | Availability | Description |
| :--- | :---: | :--- |
| CH1 | Conditional | Unavailable when the battery is connected through the jumper. |
| CH2 | Conditional | The terminal block is unavailable when this channel monitors the battery. |
| CH3 | Always available | Free to use. |

Terminal definitions are **IN+** current in, **G** load ground, and **IN−** current out.

## Dimensions

<!-- Pending verification. Add authoritative product information here. -->

## Package Contents

- 1 × T-SimShield
- 4 × jumper caps
- 1 × 4G antenna
- 1 × LoRa antenna


![Packaging contents image 1](/products/t-sim-series/t-sim-shield/index/image/package-contents-1.jpg)

## Schematic

* [T-SimShield-Rev1.0 Schematic](/products/t-sim-series/t-sim-shield/index/hardware/T-SimShield-Rev1.0.pdf)

## Datasheets

* [INA3221 Datasheet](/datasheet/ina3221.pdf)

## Software Development

* [LilyGo-Modem-Series GitHub Repository](https://github.com/Xinyuan-LilyGO/LilyGo-Modem-Series)

### Dependent Libraries

* [RadioLib](https://github.com/jgromes/RadioLib)

## FAQ

* **Q. Why is there no SD card slot output after inserting the card?**
  A. After using the T-Sim Shield, insert the SD card into the **expansion board**, not the mainboard — the SPI bus is remapped.

* **Q. Can I use an external battery with the mainboard's 18650 socket?**
  A. No. When using an external battery connected to the T-Sim Shield, do **not** install a battery in the mainboard's 18650 socket.

* **Q. What RS485 baud rate is recommended?**
  A. ≤115200 baud is recommended for reliable communication.

## Changelog

| Version | Release Date | Update Description |
| :-----: | :----------: | :----------------: |
| T-SimShield Rev1.0 | 2024-08-10 | Initial release |
| T-SimShield Rev1.1 | 2024-11-05 | Optimized power circuit for stability |
