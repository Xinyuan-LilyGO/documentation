---
title: LILYGO T-Deck Plus
show_source: false
tags: ESP32-S3, LoRa, GPS, Trackball, Keyboard, Touch
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t-deck" />
<SkuBadge sku="H737-A" />

<ImageGallery :columns="3" :images="[
  { src: '/products/t-deck-series/t-deck-plus/index/image/t-deck-plus-1.jpg', alt: 'T-Deck Plus 正面图' },
  { src: '/products/t-deck-series/t-deck-plus/index/image/t-deck-plus-2.jpg', alt: 'T-Deck Plus 实物图' },
  { src: '/products/t-deck-series/t-deck-plus/index/image/t-deck-plus-zh.jpg', alt: 'T-Deck Plus 引脚图' }
]" />

## 概述

LILYGO T-Deck Plus 是 T-Deck 的升级版本，基于 ESP32-S3 主控，搭载 2.8 英寸 ST7789 LCD（320×240）、GT911 电容触摸、轨迹球导航模块、物理键盘（I²C）、SX1262 LoRa、MIA-M10Q GNSS、ES7210 麦克风阵列和 TF 卡，支持 2000mAh 锂电池供电。

> **注意：**
> 1. T-Deck-Plus 的 Grove 接口引脚已分配给 GPS 模块，Grove 接口不可使用。T-Deck Plus 具备 GT911 电容触摸屏；标准 T-Deck 版本无触摸屏，使用轨迹球导航代替。
> 2. LoRa 无线电模块与其他外设共享 SPI 总线。一次只能选择一个 SPI 设备，因此请确保在与 SX1262 通信之前，所有其他 SPI 设备的 CS 线都处于高电平（非活动状态）。
> 3. 使用电池供电时，**GPIO10 必须设置为高电平**。如果电路板通过 USB 供电，则可以忽略此要求。

## 快速开始

> 详细步骤请参阅同目录的[快速开始指南](quick-start.md)。

<ProductFirmwareFlasher product-id="t-deck-plus-1" />

### 示例应用

| 示例 | PlatformIO/Arduino | 描述 |
| :------ | :----------------: | :---------- |
| [UnitTest](https://github.com/Xinyuan-LilyGO/T-Deck/tree/master/examples/UnitTest) | ✓ | 出厂硬件单元测试 |
| [Keyboard_T_Deck_Master](https://github.com/Xinyuan-LilyGO/T-Deck/tree/master/examples/Keyboard_T_Deck_Master) | ✓ | 读取键盘输入 |
| [Keyboard_ESP32C3](https://github.com/Xinyuan-LilyGO/T-Deck/tree/master/examples/Keyboard_ESP32C3) | ✓ | ESP32-C3 键盘 I2C 从机 |
| [Microphone](https://github.com/Xinyuan-LilyGO/T-Deck/tree/master/examples/Microphone) | ✓ | 噪声检测示例 |
| [Touchpad](https://github.com/Xinyuan-LilyGO/T-Deck/tree/master/examples/Touchpad) | ✓ | 读取触摸坐标 |
| [GPSShield](https://github.com/Xinyuan-LilyGO/T-Deck/tree/master/examples/GPSShield) | ✓ | GPS 扩展板示例 |

> 如果启用麦克风，板子中间的 BOOT 按键（GPIO0）将不可用。

### PlatformIO

1. 安装 [Visual Studio Code](https://code.visualstudio.com/) 并安装 "PlatformIO IDE" 扩展，安装后重启。
2. 从 GitHub 下载 [T-Deck 项目代码](https://github.com/Xinyuan-LilyGO/T-Deck)，在 VS Code 中打开。
3. 在 `platformio.ini` 中取消注释选择所需示例，点击 (✔) 编译，连接设备后点击 (→) 烧录。

### Arduino

1. 安装 [Arduino IDE](https://www.arduino.cc/en/software) 和 [Arduino ESP32](https://docs.espressif.com/projects/arduino-esp32/en/latest/)。
2. 将 `lib` 目录中的所有文件夹复制到 Arduino 库目录（`~/Documents/Arduino/libraries`）。
3. 在"工具"菜单中选择正确的设置，如下表所示。

| Arduino IDE 设置 | 值 |
| :-----: | :---: |
| Board | ESP32S3 Dev Module |
| Upload Speed | 921600 |
| USB Mode | **Hardware CDC and JTAG** |
| USB CDC On Boot | Enabled |
| USB Firmware MSC On Boot | Disabled |
| USB DFU On Boot | Disabled |
| CPU Frequency | 240MHz (WiFi) |
| Flash Mode | QIO 80MHz |
| Flash Size | **16MB (128Mb)** |
| Core Debug Level | None |
| Partition Scheme | **16M Flash (3MB APP/9.9MB FATFS)** |
| PSRAM | **OPI PSRAM** |
| Upload Mode | **UART0/Hardware CDC** |
| Arduino Runs On | Core 1 |
| Events Run On | Core 1 |

4. 选择正确的端口，上传程序。若无法上传，请按住 BOOT（轨迹球中间按键）后插入 USB，再点击上传，上传完成后按 RST 键退出下载模式。

### 开发平台

1. [Platform IO](https://platformio.org/)
2. [Arduino IDE](https://www.arduino.cc/en/software)
3. [VS Code](https://code.visualstudio.com/)
4. [Micropython](https://micropython.org/)


## 相关视频

- [T-Deck Plus 开箱与使用 Meshtastic 发送第一条消息](https://www.youtube.com/watch?v=0YDCKUdCwJI)

## 主要特性

- ESP32-S3FN16R8：16MB Flash，8MB OPI PSRAM，Wi-Fi + 蓝牙 5.0
- 2.8 英寸 ST7789 LCD（320×240），GT911 电容触摸，轨迹球导航
- SX1262 LoRa（433MHz~915MHz 可选），MIA-M10Q GNSS
- ES7210 音频编解码器 + MSM381A3729H9CP 麦克风阵列
- 2000mAh 锂聚合物电池，物理键盘（I²C），TF 卡

## 产品参数

<img src="/products/t-deck-series/t-deck-plus/index/image/t-deck-info-zh.jpg" alt="T-Deck Plus 概述图" width=100%>

| 组件 | 描述 |
| :--: | :--: |
| MCU | ESP32-S3FN16R8 Dual-core LX7 |
| Flash | 16MB |
| PSRAM | 8MB (OPI) |
| LoRa | SX1262（433MHz~915MHz 可选） |
| GNSS | MIA-M10Q |
| 屏幕 | 2.8 英寸 ST7789 LCD (320×240) |
| 触摸 | GT911 电容触摸（I²C，INT=GPIO16） |
| 控制方式 | 触摸屏 + 轨迹球导航模块 |
| 输入 | 物理键盘（I²C） |
| 音频 | ES7210 + MSM381A3729H9CP 麦克风阵列 |
| 电池 | 2000mAh 锂聚合物电池 |
| 存储 | TF 卡 |
| 无线 | 2.4GHz Wi-Fi + Bluetooth 5.0 (LE) |
| USB | 1 × USB Type-C |
| IO 扩展 | 2mm 间距 6pin 接口 |
| 扩展接口 | GPS 扩展接口 + 2 × JST GH 1.25mm + 4pin 接口 |
| 按键 | RST + BOOT（轨迹球） |
| 开关 | 电源开关 |
| 定位孔 | 2mm 定位孔 |
| 尺寸 | 100×68×11mm |

## 引脚图

<img src="/products/t-deck-series/t-deck-plus/index/image/t-deck-plus-zh.jpg" alt="T-Deck Plus 引脚图" width=100%>

### 引脚映射

#### 外设供电

| Power    | POWER_ON   |
| :------: | :--------: |
| ESP32-S3 | **GPIO10** |

使用电池供电时，须将 **GPIO10 置为高电平**，开启外设电源。

#### 扬声器

| I2S      | WS    | BCK   | DOUT  |
| :------: | :---: | :---: | :---: |
| ESP32-S3 | GPIO5 | GPIO7 | GPIO6 |

#### 电池检测

| Battery  | ADC   |
| :------: | :---: |
| ESP32-S3 | GPIO4 |

#### 触摸屏

| GT911    | INT    |
| :------: | :----: |
| ESP32-S3 | GPIO16 |

#### 键盘

| Keyboard | SDA    | SCL    | INT    | BL    |
| :------: | :----: | :----: | :----: | :---: |
| ESP32-S3 | GPIO18 | GPIO8  | GPIO46 |       |
| ESP32-C3 | GPIO2  | GPIO10 |        | GPIO9 |

键盘的 ESP32-C3 作为 I2C 从机（`0x55`）控制背光。GPIO46 是 ESP32-S3 的键盘中断输入。

#### TF 卡

| TF       | CS     | SCK    | MOSI   | MISO   |
| :------: | :----: | :----: | :----: | :----: |
| ESP32-S3 | GPIO39 | GPIO40 | GPIO41 | GPIO38 |

#### 屏幕

| ST7789   | CS     | DC     | BL     | SCK    | MOSI   | MISO   |
| :------: | :----: | :----: | :----: | :----: | :----: | :----: |
| ESP32-S3 | GPIO12 | GPIO11 | GPIO42 | GPIO40 | GPIO41 | GPIO38 |

#### LoRa

| SX1262   | CS    | BUSY   | RST    | DIO1   | SCK    | MOSI   | MISO   |
| :------: | :---: | :----: | :----: | :----: | :----: | :----: | :----: |
| ESP32-S3 | GPIO9 | GPIO13 | GPIO17 | GPIO45 | GPIO40 | GPIO41 | GPIO38 |

屏幕、TF 卡和 LoRa 共用 SPI 总线，片选引脚分别为 GPIO12、GPIO39 和 GPIO9。

#### 轨迹球

| Trackball | G01 (Down) | G02 (Up) | G03 (Right) | G04 (Left) | Center / BOOT |
| :-------: | :--------: | :------: | :---------: | :--------: | :-----------: |
| ESP32-S3  | GPIO3      | GPIO2    | GPIO15      | GPIO1      | GPIO0         |

启用麦克风后，GPIO0 上的轨迹球中键（BOOT）不可用。

#### 麦克风

| ES7210   | MCLK   | LRCK   | SCK    | DIN    |
| :------: | :----: | :----: | :----: | :----: |
| ESP32-S3 | GPIO48 | GPIO21 | GPIO47 | GPIO14 |

#### GNSS

| MIA-M10Q | TX     | RX     |
| :------: | :----: | :----: |
| ESP32-S3 | GPIO43 | GPIO44 |

## 尺寸图

<!-- 待核对：请补充权威产品信息。 -->

## 包装清单

- **868 MHz 配置**
  - 1 × T-Deck
  - 1 × 电源线
  - 1 × 6 针排针
  - 1 × 868 MHz FPC 天线
- **T-Keyboard 配置**
  - 1 × T-Deck
  - 1 × 电源线
  - 1 × 6 针排针
- **433 MHz 配置**
  - 1 × T-Deck
  - 1 × 电源线
  - 1 × 6 针排针
  - 1 × 433 MHz FPC 天线


![包装清单图片 1](/products/t-deck-series/t-deck-plus/index/image/package-contents-1.jpg)

![包装清单图片 2](/products/t-deck-series/t-deck-plus/index/image/package-contents-2.jpg)

![包装清单图片 3](/products/t-deck-series/t-deck-plus/index/image/package-contents-3.jpg)

![包装清单图片 4](/products/t-deck-series/t-deck-plus/index/image/package-contents-4.jpg)

## 原理图

* [T-Deck 原理图](/products/t-deck-series/t-deck/index/hardware/T-Deck.pdf)

## 数据手册

* [ESP32-S3 Datasheet](/datasheet/esp32-s3_datasheet_en.pdf)
* [T-Deck ANT 868-915MHz](/datasheet/T-Deck%20ANT%20868-915MHZ.pdf)
* [T-Deck ANT 433MHz](/datasheet/T-Deck%20ANT%20433MHZ.pdf)

## 软件开发

* [T-Deck GitHub 仓库](https://github.com/Xinyuan-LilyGO/T-Deck)

### 依赖库

* [AceButton](https://github.com/bxparks/AceButton)
* [Arduino_GFX](https://github.com/moononournation/Arduino_GFX)
* [ESP32-audioI2S](https://github.com/schreibfaul1/ESP32-audioI2S)
* [RadioLib](https://github.com/jgromes/RadioLib)
* [SensorLib](https://github.com/lewisxhe/SensorsLib)
* [TFT_eSPI](https://github.com/Bodmer/TFT_eSPI)
* [TinyGPSPlus](https://github.com/mikalhart/TinyGPSPlus)
* [TouchLib](https://github.com/mmMicky/TouchLib)
* [LVGL 8.4.0](https://github.com/lvgl/lvgl/tree/v8.4.0)

## 常见问题

* **Q. T-Deck Plus 是否有触摸屏功能？**
  A. 有。T-Deck Plus 配备 GT911 电容触摸屏，同时保留轨迹球导航模块。标准 T-Deck 版本没有触摸屏。

* **Q. Grove 接口可以使用吗？**
  A. T-Deck-Plus 的 Grove 接口引脚已分配给 GPS 模块，Grove 接口不可使用。

* **Q. 为什么板子一直烧录失败？**
  A. 按住轨迹球中间按键（BOOT），然后插入 USB，此时芯片进入下载模式，再点击上传。上传完成后按 RST 键退出下载模式。

* **Q. LoRa 初始化出现 `Radio init failed: -2` 怎么办？**
  A. 该错误通常表示程序没有检测到 SX1262。请确认初始化 LoRa 前已将 GPIO10 设为 HIGH，并将其他 SPI 设备的 CS 脚拉高，例如 TFT_CS=12、SD_CS=39。还需要确认代码使用 T-Deck Plus 的 LoRa 引脚：CS=9、DIO1=45、RST=17、BUSY=13。

* **Q. 如何判断 T-Deck Plus 是否正在充电或已经充满？**
  A. 连接 USB 后，可以从设备底部观察蓝色充电指示灯。蓝灯亮起表示正在充电；蓝灯熄灭表示电池已充满。通过这种方式可以确认设备是否能够正常充满。

  ![T-Deck Plus 底部蓝色充电指示灯位置](/products/t-deck-series/t-deck-plus/index/image/t-deck-plus-charging-led.jpg)

* **Q. 为什么 Arduino IDE 提示升级库文件？**
  A. 建议不升级，不同版本的库文件可能不兼容。

## 版本迭代

| Version | Update date | Update description |
| :-----: | :---------: | :---------------- |
| T-Deck-Plus V1.0 | — | 初始版本 |


## 外设初始化代码

以下代码片段展示了使用上述引脚定义初始化各外设的最小配置。将 [引脚映射](#引脚映射) 中的 `#define` 代码块复制到你的程序中，然后使用相应的初始化片段。

> **所有 SPI 操作前** — 先将其他 CS 线拉高：
> ```cpp
> digitalWrite(BOARD_SDCARD_CS, HIGH);
> digitalWrite(BOARD_TFT_CS,    HIGH);
> digitalWrite(RADIO_CS_PIN,    HIGH);
> ```

### 电源使能（电池供电时必须）

```cpp
// 电池供电时必须设为 HIGH；USB 供电时调用也无害
pinMode(BOARD_POWERON, OUTPUT);
digitalWrite(BOARD_POWERON, HIGH);
```

### 屏幕（ST7789 — Arduino_GFX）

```cpp
#include <Arduino_GFX_Library.h>

Arduino_DataBus *bus = new Arduino_ESP32SPI(
    BOARD_TFT_DC, BOARD_TFT_CS,
    BOARD_SPI_SCK, BOARD_SPI_MOSI, BOARD_SPI_MISO);

Arduino_GFX *gfx = new Arduino_ST7789(bus, -1, 0, true, 320, 240);

void setup() {
    pinMode(BOARD_TFT_BACKLIGHT, OUTPUT);
    digitalWrite(BOARD_TFT_BACKLIGHT, HIGH);
    gfx->begin();
    gfx->fillScreen(BLACK);
}
```

### 屏幕（ST7789 — TFT_eSPI）

> 需要为 T-Deck 配置 `User_Setup.h` — 参考 [2024-07-26 提交](https://github.com/Xinyuan-LilyGO/T-Deck/commit/6adb8884c689f174c29a6d7172a0daa367a582eb) 获取正确的初始化序列。

```cpp
#include <TFT_eSPI.h>

TFT_eSPI tft;

void setup() {
    pinMode(BOARD_TFT_BACKLIGHT, OUTPUT);
    digitalWrite(BOARD_TFT_BACKLIGHT, HIGH);
    tft.init();
    tft.setRotation(1);
    tft.fillScreen(TFT_BLACK);
}
```

### LoRa（SX1262 — RadioLib）

```cpp
#include <SPI.h>
#include <RadioLib.h>

SX1262 radio = new Module(
    RADIO_CS_PIN,   // CS
    RADIO_DIO1_PIN, // DIO1 / IRQ
    RADIO_RST_PIN,  // RST
    RADIO_BUSY_PIN  // BUSY
);

void setup() {
    pinMode(BOARD_POWERON, OUTPUT); digitalWrite(BOARD_POWERON, HIGH);
    delay(200);

    pinMode(BOARD_SDCARD_CS, OUTPUT); digitalWrite(BOARD_SDCARD_CS, HIGH);
    pinMode(BOARD_TFT_CS,    OUTPUT); digitalWrite(BOARD_TFT_CS,    HIGH);
    pinMode(RADIO_CS_PIN,    OUTPUT); digitalWrite(RADIO_CS_PIN,    HIGH);

    SPI.begin(BOARD_SPI_SCK, BOARD_SPI_MISO, BOARD_SPI_MOSI, RADIO_CS_PIN);

    // frequency (MHz), bandwidth (kHz), spreading factor, coding rate, sync word, output power (dBm)
    int state = radio.begin(915.0, 125.0, 7, 5, RADIOLIB_SX126X_SYNC_WORD_PRIVATE, 22);
    if (state != RADIOLIB_ERR_NONE) {
        Serial.printf("LoRa 初始化失败: %d\n", state);
    }
}
```

### GPS（MIA-M10Q — TinyGPSPlus）

> 仅 T-Deck Plus 具备。Grove 接口引脚已分配给 GPS 模块，Grove 接口不可作为通用接口使用。

```cpp
#include <TinyGPSPlus.h>

TinyGPSPlus gps;

void setup() {
    // GPS 通过 UART 通信（ESP32-S3 上使用 Serial1）
    Serial1.begin(9600, SERIAL_8N1, BOARD_GPS_TX_PIN, BOARD_GPS_RX_PIN);
}

void loop() {
    while (Serial1.available()) {
        gps.encode(Serial1.read());
    }
    if (gps.location.isUpdated()) {
        Serial.printf("纬度: %.6f  经度: %.6f\n",
            gps.location.lat(), gps.location.lng());
    }
}
```

### 键盘（I²C）

```cpp
#include <Wire.h>

#define KEYBOARD_ADDR 0x55

void setup() {
    Wire.begin(BOARD_I2C_SDA, BOARD_I2C_SCL);
    pinMode(BOARD_KEYBOARD_INT, INPUT_PULLUP);
}

void loop() {
    if (digitalRead(BOARD_KEYBOARD_INT) == LOW) {
        Wire.requestFrom(KEYBOARD_ADDR, 1);
        if (Wire.available()) {
            char key = Wire.read();
            Serial.printf("按键: %c\n", key);
        }
    }
}
```

### 轨迹球

```cpp
void setup() {
    pinMode(BOARD_TBOX_G01, INPUT);
    pinMode(BOARD_TBOX_G02, INPUT);
    pinMode(BOARD_TBOX_G03, INPUT);
    pinMode(BOARD_TBOX_G04, INPUT);
}
```

### 麦克风（ES7210 — I²S）

> 启用麦克风后，**GPIO0（BOOT / 轨迹球中间按键）不可用**。

```cpp
#include <driver/i2s.h>

void setup() {
    i2s_config_t i2s_config = {
        .mode = (i2s_mode_t)(I2S_MODE_MASTER | I2S_MODE_RX),
        .sample_rate = 16000,
        .bits_per_sample = I2S_BITS_PER_SAMPLE_16BIT,
        .channel_format = I2S_CHANNEL_FMT_RIGHT_LEFT,
        .communication_format = I2S_COMM_FORMAT_STAND_I2S,
        .intr_alloc_flags = ESP_INTR_FLAG_LEVEL1,
        .dma_buf_count = 4,
        .dma_buf_len = 256,
        .use_apll = false,
    };
    i2s_pin_config_t pin_config = {
        .mck_io_num   = BOARD_ES7210_MCLK,
        .bck_io_num   = BOARD_ES7210_SCK,
        .ws_io_num    = BOARD_ES7210_LRCK,
        .data_in_num  = BOARD_ES7210_DIN,
        .data_out_num = I2S_PIN_NO_CHANGE,
    };
    i2s_driver_install(I2S_NUM_0, &i2s_config, 0, NULL);
    i2s_set_pin(I2S_NUM_0, &pin_config);
}
```

### SD 卡（SPI）

```cpp
#include <SD.h>

void setup() {
    SPI.begin(BOARD_SPI_SCK, BOARD_SPI_MISO, BOARD_SPI_MOSI);
    if (!SD.begin(BOARD_SDCARD_CS)) {
        Serial.println("SD 卡初始化失败");
    }
}
```
