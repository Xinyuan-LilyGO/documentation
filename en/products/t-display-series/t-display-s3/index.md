---
title: T-Display-S3
show_source: false
tags: ESP32-S3R8, WIFI, BLE, LCD
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t-display-s3" />
<SkuBadge sku="H569" />

<ImageGallery :columns="3" :images="[
  { src: '/products/t-display-series/t-display-s3/index/image/t-display-s3-1.jpg', alt: 'T-Display-S3 front view' },
  { src: '/products/t-display-series/t-display-s3/index/image/t-display-s3-2.jpg', alt: 'T-Display-S3 back view' },
  { src: '/products/t-display-series/t-display-s3/index/image/t-display-s3-pin.jpg', alt: 'T-Display-S3 pin diagram' },
]" />

## Overview

T-Display-S3 is a development board whose main control chip is ESP32-S3. It is equipped with a 1.9-inch LCD color screen and two programmable buttons. Communication using the I8080 interface Retains the same layout design as T-Display. You can directly use ESP32S3 for USB communication or programming.

## Quick Start

> See the same-directory [Quick Start Guide](quick-start.md) for detailed steps.


### Example Applications

| Example | PlatformIO/Arduino | ESP-IDF | Description |
| :-----: | :----------------: | :-----: | :---------: |
| [T-Display-S3](https://github.com/Xinyuan-LilyGO/T-Display-S3) | ✓ | ✓ | BLE, WIFI, SPIFFS, FFat examples |

### PlatformIO

1. Install Visual Studio Code and Python
2. Search for the PlatformIO plugin in the VisualStudioCode extension and install it.
3. After the installation is complete, you need to restart VisualStudioCode
4. After restarting VisualStudioCode, select File in the upper left corner of VisualStudioCode -> Open Folder -> select the T-Display-S3 directory
5. Wait for the installation of third-party dependent libraries to complete
6. Click on the platformio.ini file, and in the platformio column
7. Uncomment one of the lines default_envs = xxxx to make sure only one line works
8. Click the (✔) symbol in the lower left corner to compile
9. Connect the board to the computer USB
10. Click (→) to upload firmware
11. Click (plug symbol) to monitor serial output
12. If it cannot be written, or the USB device keeps flashing, please check the FAQ below

### Arduino

Install Arduino IDE

1. In Arduino Preferences, on the Settings tab, enter the https://raw.githubusercontent.com/espressif/arduino-esp32/gh-pages/package_esp32_index.json URL in the Additional boards manager URLs input box. Please pay attention to the version. The test phase is using 2.0.14. It is not certain that versions above 2.0.14 can run. When the operation is abnormal, please downgrade to a version below 2.0.14. As of 2024/08/02, TFT_eSPI does not work on versions higher than 2.0.14, see TFT_eSPI/issue3329.
2. Download T-Display-S3 , move to Arduino library folder (e.g. C:\Users\YourName\Documents\Arduino\libraries)
3. Copy all folders in lib folder to Arduino library folder (e.g. C:\Users\YourName\Documents\Arduino\libraries)
4. Enter the downloaded T-Display-S3/examples directory
5. Select any example and double-click the any_example.ino to open it
6. Select any example and double-click the `any_example.ino` to open it
7. Open ArduinoIDE ,`Tools` ，Make your selection according to the table below
    | Arduino IDE Setting                  | Value                             |
    | ------------------------------------ | --------------------------------- |
    | Board                                | **ESP32S3 Dev Module**            |
    | Port                                 | Your port                         |
    | USB CDC On Boot                      | Enable                            |
    | CPU Frequency                        | 240MHZ(WiFi)                      |
    | Core Debug Level                     | None                              |
    | USB DFU On Boot                      | Disable                           |
    | Erase All Flash Before Sketch Upload | Disable                           |
    | Events Run On                        | Core1                             |
    | Flash Mode                           | QIO 80MHZ                         |
    | Flash Size                           | **16MB(128Mb)**                   |
    | Arduino Runs On                      | Core1                             |
    | USB Firmware MSC On Boot             | Disable                           |
    | Partition Scheme                     | **16M Flash(3M APP/9.9MB FATFS)** |
    | PSRAM                                | **OPI PSRAM**                     |
    | Upload Mode                          | **UART0/Hardware CDC**            |
    | Upload Speed                         | 921600                            |
    | USB Mode                             | **CDC and JTAG**                  |
    * The options in bold are required, others are selected according to actual conditions.

8. Click `upload` , Wait for compilation and writing to complete

### Development Platforms

1. [Arduino IDE](https://www.arduino.cc/en/software)
2. [PlatformIO](https://platformio.org/)
3. [MicroPython](https://micropython.org/)

###  ESP-IDF

* `T-Display-S3` esp-idf version example, please jump to this [LilyGo-Display-IDF](https://github.com/Xinyuan-LilyGO/LilyGo-Display-IDF)

### Micropython

* [russhughes/st7789s3_mpy](https://github.com/russhughes/st7789s3_mpy)
* [Micropython](https://github.com/Xinyuan-LilyGO/lilygo-micropython)


## Related Videos

- [T-Display-S3 Arduino IDE Record](https://www.youtube.com/watch?v=PgtxisFvMcc)
- [How to quickly get started with T-Display S3](https://www.youtube.com/watch?v=bbcZ23tlHmA)
- [T-Display-S3 demo with the 1.9-inch ST7789 display](https://www.youtube.com/watch?v=2hlW0LzaUwY)
- [T-Display-S3 factory firmware demo](https://www.youtube.com/watch?v=8uFAKa5bIyg)
- [How to install the T-Display-S3 enclosure](https://www.youtube.com/watch?v=wC3h8hyogwg)

## Key Features

- ESP32-S3R8 Dual-core LX7 microprocessor
- Wi-Fi 802.11, BLE 5 + BT mesh
- 1.9" diagonal, Full-color TFT Display
- 170(H)RGB x320(V) 8-Bit Parallel Interface
- STEMMA QT / Qwiic
- JST-GH 1.25mm 2PIN

## Specifications

| Feature | Specification |
| :------------------------------: | :------------------------------: |
| MCU |	ESP32-S3R8 Dual-core LX7 microprocessor |
| Wireless Connectivity |	Wi-Fi 802.11, BLE 5 + BT mesh |
| Programming Platform |	Arduino-ide、 Micropython |
| Flash	| 16MB |
| PSRAM	| 8MB |
| Bat voltage detection |	GPIO4 |
| Onboard functions	| Boot + Reset + GPIO14 Button |
| LCD |	1.9" diagonal, Full-color TFT Display |
| Drive Chip	| ST7789V |
| Resolution |	170(H)RGB x320(V) 8-Bit Parallel Interface |
| Working power supply |	3.3v |
| Support	| STEMMA QT / Qwiic JST-SH 1.0mm 4-PIN |
|Connector |	JST-GH 1.25mm 2PIN |

## Pinout
<img src="/products/t-display-series/t-display-s3/index/image/t-display-s3-pin.jpg" alt="T-Display-S3 pin diagram" width=100%>




### Pin Mapping


#### Display


| ST7789V  | BL     | Power EN | RST    | CS     | DC     | WR     | RD     | D0     | D1     | D2     | D3     | D4     | D5     | D6     | D7     |
| :------: | :----: | :------: | :----: | :----: | :----: | :----: | :----: | :----: | :----: | :----: | :----: | :----: | :----: | :----: | :----: |
| ESP32-S3 | GPIO38 | GPIO15   | GPIO5  | GPIO6  | GPIO7  | GPIO8  | GPIO9  | GPIO39 | GPIO40 | GPIO41 | GPIO42 | GPIO45 | GPIO46 | GPIO47 | GPIO48 |

#### Button

| Button   | BOOT  | User   |
| :------: | :---: | :----: |
| ESP32-S3 | GPIO0 | GPIO14 |

#### Battery

| Battery  | ADC   |
| :------: | :---: |
| ESP32-S3 | GPIO4 |

#### I2C (QWIIC / STEMMA QT)

| I2C      | SDA    | SCL    |
| :------: | :----: | :----: |
| ESP32-S3 | GPIO18 | GPIO17 |

#### UART

| UART     | TX     | RX     |
| :------: | :----: | :----: |
| ESP32-S3 | GPIO43 | GPIO44 |

## Dimensions

<!-- No publishable PNG/JPG dimension preview was found in the shared product-image directory. -->

* [DWG File](https://github.com/Xinyuan-LilyGO/T-Display-S3/blob/main/dimensions/PCB.dwg)

## Package Contents

- **Standard configuration**
  - 1 × T-Display-S3
  - 2 × PH2.54 pins (1 × 12P)
  - 1 × JST 1.25 mm 2P cable
- **Reduced configuration**
  - 1 × T-Display-S3
  - 1 × JST 1.25 mm 2P cable
- **Touch configuration**
  - 1 × T-Display-S3 Touch Version
  - 2 × PH2.54 pins (1 × 12P)
  - 1 × JST 1.25 mm 2P cable
- **MIDI configuration**
  - 1 × T-Display-S3 MIDI
  - 1 × PH2.54 mm pin header (1 × 16P)
  - 2 × PH2.54 mm pin headers (1 × 12P)
  - 3 × 2.54 mm pin headers (1 × 3P)
  - 1 × USB Type-C to USB Type-C cable


![Packaging contents image 1](/products/t-display-series/t-display-s3/index/image/package-contents-1.jpg)

![Packaging contents image 2](/products/t-display-series/t-display-s3/index/image/package-contents-2.jpg)

![Packaging contents image 3](/products/t-display-series/t-display-s3/index/image/package-contents-3.jpg)

![Packaging contents image 4](/products/t-display-series/t-display-s3/index/image/package-contents-4.jpg)

## Schematic

* [T-Display-S3 Schematic](/products/t-display-series/t-display-s3/index/hardware/T_Display_S3.pdf)

## Datasheets

* [ESP32-S3 Datasheet](/datasheet/esp32-s3_datasheet_en.pdf)

## Software Development

* [T-Display-S3 GitHub Repository](https://github.com/Xinyuan-LilyGO/T-Display-S3/tree/main)

### Dependent Libraries

* [lvgl](https://github.com/lvgl/lvgl)
* [Arduino_GFX](https://github.com/moononournation/Arduino_GFX)
* [TFT-eSPI](https://github.com/Bodmer/TFT_eSPI)
* [ESP32_Host_MIDI](https://github.com/sauloverissimo/ESP32_Host_MIDI)
* [Gingoduino](https://github.com/sauloverissimo/gingoduino)
* [Adafruit_MPR121](https://github.com/adafruit/Adafruit_MPR121)

## FAQ

* **Q. Why does the screen stay off when the board runs from the battery?**<br>
  A. Set GPIO15 HIGH to enable the backlight. Add this at the start of `setup`:
  ```cpp
  void setup(){
    // Turn on display power
    pinMode(15, OUTPUT);
    digitalWrite(15, HIGH);
  }
  ```

* **Q. The program flashes successfully, but the screen stays blank. What should I check?**<br>
  A. If using **TFT_eSPI**, run `Arduino_GFXDemo` first. If the example works but **TFT_eSPI** does not, `User_Setup_Select` may have been overwritten. Reconfigure it as described below.

* **Q. How do I update **TFT_eSPI** or verify its pin configuration?**<br>
  A. Search for **TFT_eSPI** in the Arduino IDE library manager and update it. Open `User_Setup_Select.h` in the default `TFT_eSPI` library folder, disable the default `#include <User_Setup.h>`, and enable `Setup206_LilyGo_T_Display_S3` so TFT_eSPI uses the T-Display-S3 pin definition.
  ```cpp
  #include <User_Setups/Setup206_LilyGo_T_Display_S3.h> // For the LilyGo T-Display S3 based ESP32S3 with ST7789 170 x 320 TFT
  ```

* **Q. How do I enter upload mode when flashing is not possible?**<br>
  A. Connect USB, hold **BOOT**, press and release **RST**, release **BOOT**, and upload. Press **RST** afterward to exit download mode. If there is no **BOOT** button, disconnect GPIO0 from GND.

* **Q. What should I configure when using an external power supply instead of USB-C?**<br>
  A. Set `USB CDC On Boot` to **Disable** in Arduino IDE. USB-C will then stop redirecting serial messages, which are output through GPIO43 and GPIO44. In PlatformIO, add:
  ```ini
  build_flags =
      ; -DARDUINO_USB_CDC_ON_BOOT=1
      -UARDUINO_USB_CDC_ON_BOOT
  ```

* **Q. How can I verify the hardware if the previous steps fail?**<br>
  A. Flash the [factory firmware](https://github.com/Xinyuan-LILYGO/T-Display-S3/blob/main/firmware/README.MD) for a quick check.

* **Q. Can I power the board through the external 5V pin?**<br>
  A. See [issue 205](https://github.com/Xinyuan-LILYGO/T-Display-S3/issues/205).

* **Q. What is the default charging current?**<br>
  A. It is set to 500 mA per hour. See [issue 230](https://github.com/Xinyuan-LILYGO/T-Display-S3/issues/230) if you need to adjust it.

## Changelog

| Version | Release Date | Update Description |
| :-----: | :----------: | :----------------: |
