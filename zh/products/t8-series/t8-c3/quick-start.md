---
title: 快速开始
show_source: false
---

# T8-C3 快速开始

## PlatformIO

1. 安装 [VS Code](https://code.visualstudio.com/) 和 PlatformIO IDE。
2. 克隆 [T8-C3 仓库](https://github.com/Xinyuan-LilyGO/T8-C3)：
   ```bash
   git clone https://github.com/Xinyuan-LilyGO/T8-C3.git
   ```
3. 打开仓库，选择 `esp32-c3-devkitm-1` 环境。
4. 通过 USB Type-C 连接开发板，编译并上传示例。

## Arduino IDE

1. 安装 [Arduino IDE](https://www.arduino.cc/en/software)，并添加 Arduino-ESP32 开发板支持。
2. 在「工具 → 开发板」中选择 **ESP32C3 Dev Module**。
3. 连接 USB Type-C，选择串口后上传程序。

## MicroPython

1. 从 [MicroPython ESP32-C3 下载页](https://micropython.org/download/esp32c3/)下载固件。
2. 使用 esptool 擦除并烧录，固件写入地址为 `0x0`：
   ```bash
   esptool --chip esp32c3 erase_flash
   esptool --chip esp32c3 write_flash 0x0 firmware.bin
   ```

## TF 卡示例

T8-C3 的 TF 卡使用 SPI 模式，CS=GPIO6、SCK=GPIO4、MISO=GPIO5、MOSI=GPIO7。官方图片把 MISO 标成 GPIO2，但原理图和仓库示例使用 GPIO5。不要使用 T8-S3 的 GPIO10–13 配置。

```cpp
#include <SD.h>
#include <SPI.h>

SPIClass spi(FSPI);
void setup() {
  Serial.begin(115200);
  spi.begin(4, 5, 7, 6);
  if (!SD.begin(6, spi)) Serial.println("TF init failed");
}
void loop() {}
```

## 注意事项

- T8-C3 没有 PSRAM，请不要选择 ESP32 Wrover 或 ESP32-S3 板卡配置。
- GPIO18/19 用于原生 USB D−/D+，GPIO20/21 用于 UART0。
- 使用电池时先确认电池极性和 JST-PH 1.25 mm 接口规格。
