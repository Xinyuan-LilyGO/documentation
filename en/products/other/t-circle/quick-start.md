---
title: Quick Start
show_source: false
---

# T-Circle Quick Start

> T-Circle T-Circle is a display driver board without a host controller. It cannot be flashed or run by itself. Connect it to an external ESP32 or another MCU.

## Hardware Wiring

Use an external host with 3.3 V logic levels and wire the 12-pin connector as follows:

| T-Circle pin | Signal | External host function |
| :--: | :--: | :-- |
| 1 | 3V3 | 3.3 V supply |
| 2 / 8 | GND | Ground |
| 3 | RS | LCD data/command select (DC) |
| 4 | MOSI | SPI MOSI |
| 5 | SCK | SPI SCK |
| 6 | CS | SPI CS |
| 7 | BL_EN | Backlight enable |
| 9 | INT | CST816D touch interrupt |
| 10 | SDA | CST816D I2C SDA |
| 11 | SCL | CST816D I2C SCL |
| 12 | RST | Reset |

1. Disconnect all power before mating the cable or connector.
2. Connect T-Circle `3V3` and `GND` to the external host's 3.3 V supply and ground.
3. Connect the LCD signals to one SPI bus and the touch signals to one I2C bus on the host.
4. Verify that every host signal is 3.3 V before applying power.

## Software

T-Circle has no Arduino IDE board profile and no onboard USB upload interface. Configure the external host project with:

- A 4-wire SPI GC9D01N display driver.
- An I2C CST816D touch driver.
- GPIO assignments for SPI, I2C, `BL_EN`, and `RST` that match the external host wiring.
- The test project in the [T-Circle GitHub repository](https://github.com/Xinyuan-LilyGO/T-Circle) as a reference.

When using an ESP32, select the actual connected ESP32 board in Arduino or PlatformIO. T-Circle is only the display and touch board.

## FAQ

**Q: Why can I not upload firmware over USB?**
A: T-Circle has no USB interface or MCU. Connect USB to the external ESP32 or other host and upload from that host.

**Q: Can I use the T-Circle S3 examples directly?**
A: No. T-Circle S3 examples target the ESP32-S3 integrated on T-Circle S3. T-Circle requires the display and touch pins to be configured in the external host project.
