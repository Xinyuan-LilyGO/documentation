---
title: T-PCIE SIM7600E
show_source: false
tags: SIM7600E, LTE, 4G, mini PCIe, GNSS
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/a-t-pcie?variant=51578309574837" />
<SkuBadge sku="H529" />

<ImageGallery :columns="3" :images="[
  { src: '/products/t-sim-series/sim7600e/index/image/sim7600e.jpg', alt: 'T-PCIE SIM7600E front view' },
  { src: '/products/t-sim-series/sim7600e/index/image/sim7600e-r.jpg', alt: 'T-PCIE SIM7600E rear view' }
]" />

## Overview

T-PCIE SIM7600E is a **mini PCIe form-factor LTE modem module** based on the **SIM7600E** chip, designed to be inserted into the [T-PCIE mainboard](../index.md) mPCIe slot. Supports LTE-FDD/LTE-TDD, HSPA+, GSM/GPRS/EDGE multi-mode wireless communication with maximum downlink 10 Mbps / uplink 5 Mbps. Integrates multi-constellation GNSS and built-in TCP/IP/HTTP/HTTPS/FTP protocol stack. AT commands are compatible with the SIM7600 series.

> For mainboard hardware details (DIP switch, pin map, electrical parameters, buttons, LED, antenna), see the [T-PCIE mainboard page](../index.md).

## Quick Start

> See the same-directory [Quick Start Guide](quick-start.md) for detailed steps.

<ProductFirmwareFlasher />

### Example Applications

| Example | PlatformIO/Arduino | ESP-IDF | Description |
| :-----: | :----------------: | :-----: | :---------: |
| [LilyGo-Modem-Series](https://github.com/Xinyuan-LilyGO/LilyGo-Modem-Series) | ✓ | | AT commands, MQTT, HTTP examples |

### PlatformIO

<!-- Pending verification: add the PlatformIO configuration or mark this platform not applicable. -->

### Arduino

<!-- Pending verification: add the Arduino configuration or mark this platform not applicable. -->

### Development Platforms

1. [PlatformIO](https://platformio.org/)
2. [Arduino IDE](https://www.arduino.cc/en/software)
3. [ESP-IDF](https://www.espressif.com/en/products/sdks/esp-idf)


## Related Videos

<!-- Pending verification. Add authoritative product information here. -->

## Key Features

- SIM7600E LTE Cat-4, mini PCIe form factor
- LTE-FDD B1/B3/B5/B8/B20, GSM 900/1800 MHz
- Max 10 Mbps downlink / 5 Mbps uplink
- Integrated multi-constellation GNSS
- Built-in TCP/IP, HTTP/HTTPS, FTP/FTPS protocol stack
- USB 2.0 interface, Windows/Linux/Android drivers
- AT commands compatible with SIM7600 series


## Specifications

<!-- Pending verification. Add authoritative product information here. -->

## Pinout
<img src="/products/t-sim-series/sim7600e/index/image/sim7600e-1.jpg" alt="SIM7600E pin definition" width=100%>




### Interface Description

| Pin | Signal | Notes |
| :--: | :--: | :-- |
| 1 | MICP | Microphone positive input |
| 3 | MICN | Microphone negative input |
| 5 | SPK_P | Speaker positive output |
| 7 | SPK_N | Speaker negative output |
| 9 | GND | Ground |
| 11 | CTS_3.3V | UART clear to send (3.3 V) |
| 13 | RTS_3.3V | UART request to send (3.3 V) |
| 15 | GND | Ground |

> The table above lists the mini PCIe connector pins shown in the image. Full connections and host GPIO assignments depend on the carrier board; see the [T-PCIE mainboard documentation](../t-pcie/).

## Dimensions

<!-- Pending verification. Add authoritative product information here. -->

## Package Contents


> **Pending verification:** No package list is recorded in this repository snapshot.

## Schematic

* [T-PCIE V1.2 Schematic](/products/t-sim-series/t-pcie/index/hardware/T-PCIE-V1.2.pdf)
* [SIM7600X mini PCIe Schematic](/products/t-sim-series/sim7600e/index/hardware/T-SIM7600X-PCIE.pdf)

## Datasheets

* [SIM7600X Mini PCIe specifications (including SIM7600E-PCIE)](/datasheet/SIM7600X_Mini_PCIE_SPEC_201801.pdf)

## Software Development

* [LilyGo-Modem-Series GitHub Repository](https://github.com/Xinyuan-LilyGO/LilyGo-Modem-Series)

### Dependent Libraries

* [TinyGSM](https://github.com/vshymanskyy/TinyGSM)
* [XPowersLib](https://github.com/lewisxhe/XPowersLib)

## FAQ

* **Q. Which regions does SIM7600E cover?**
  A. Europe, Middle East, Africa, South Korea, and Thailand (LTE-FDD B1/B3/B5/B8/B20, GSM 900/1800 MHz).

* **Q. Does SIM7600E support voice calls?**
  A. Only if the board has an onboard audio decoder chip. Send `AT+SIMCOMATI` to check. If the audio area is empty, voice calls are not possible.

* **Q. Which GPS antenna is compatible?**
  A. Use an active GPS antenna with 3.3 V supply (IPEX Gen-1 connector). Most active GPS antennas supporting 2.5–5.5 V are compatible.

* **Q. For mainboard-related issues (upload failure, SIM not detected, power switching).**
  A. See the [T-PCIE mainboard FAQ](../index.md#faq).

## Changelog

| Version | Date | Notes |
| :-----: | :--: | :---- |
| T-PCIE V1.2 | — | Current version |


## Modem Specifications

| Feature | Specification |
| :-----: | :-----------: |
| Module | SIM7600E |
| Form Factor | mini PCIe |
| Standard | LTE Cat-4 |
| LTE-FDD | B1/B3/B5/B8/B20 |
| GSM | 900 / 1800 MHz |
| Max Downlink | 10 Mbps |
| Max Uplink | 5 Mbps |
| GNSS | Multi-constellation |
| Interface | UART, USB 2.0, GPIO |
| AT Commands | Compatible with SIM7600 series |
| SIM Card | Nano SIM (via mainboard slot) |

> **Regional coverage:** SIM7600E covers Europe, Middle East, Africa, South Korea, and Thailand. For other regions, see the modem differences table below.



## Modem Differences

| Model | GPS | Phone Call | SMS | Frequency Band |
| :---: | :-: | :--------: | :-: | :------------- |
| SIM7600E | ✅ | ✅ | ✅ | LTE-FDD: B1/B3/B5/B8/B20; GSM: 900/1800 MHz |

> Voice call requires an onboard audio decoder chip. Send `AT+SIMCOMATI` to check your module's hardware version. The SIM7600 series only has voice call functionality if a chip is present in the audio decoder area (red-marked zone on the PCB). If that area is empty, voice calls are not supported.
