---
title: 快速开始
show_source: false
---

# T-Circle快速开始

> T-Circle T-Circle 是无主控的圆形屏幕驱动板。它不能独立烧录或运行程序，必须连接外部 ESP32 或其他 MCU。

## 硬件连接

使用 3.3 V 逻辑电平的外部主控，并按下表连接 12 针接口：

| T-Circle 针脚 | 信号 | 外部主控功能 |
| :--: | :--: | :-- |
| 1 | 3V3 | 3.3 V 电源 |
| 2 / 8 | GND | 地 |
| 3 | RS | LCD 数据/命令选择（DC） |
| 4 | MOSI | SPI MOSI |
| 5 | SCK | SPI SCK |
| 6 | CS | SPI CS |
| 7 | BL_EN | 背光使能 |
| 9 | INT | CST816D 触摸中断 |
| 10 | SDA | CST816D I2C SDA |
| 11 | SCL | CST816D I2C SCL |
| 12 | RST | 复位 |

1. 断开所有电源后再连接排线或连接器。
2. 将 T-Circle 的 `3V3` 和 `GND` 连接到外部主控的 3.3 V 电源和地。
3. 将 LCD 信号连接到一组 SPI GPIO，将触摸信号连接到一组 I2C GPIO。
4. 确认外部主控的所有信号均为 3.3 V 电平，再接通电源。

## 软件

T-Circle 不对应 Arduino IDE 中的独立开发板型号，也没有板载 USB 烧录接口。请在外部主控项目中完成以下配置：

- 使用 GC9D01N 的 4 线 SPI 显示驱动。
- 使用 CST816D 的 I2C 触摸驱动。
- 根据外部主控修改 SPI、I2C、`BL_EN` 和 `RST` 的 GPIO。
- 参考 [T-Circle GitHub 仓库](https://github.com/Xinyuan-LilyGO/T-Circle)中的测试工程。

如果使用 ESP32，Arduino 或 PlatformIO 的开发板设置应选择实际连接的 ESP32 开发板，而不是 T-Circle。

## 常见问题

**Q：为什么连接 USB 后无法烧录？**
A：T-Circle 没有 USB 和 MCU。请将 USB 连接到外部 ESP32 或其他主控，并从该主控烧录程序。

**Q：可以直接使用 T-Circle S3 的示例吗？**
A：不能直接使用。T-Circle S3 示例面向 T-Circle S3 上集成的 ESP32-S3。使用 T-Circle 时，需要在外部主控项目中完成屏幕和触摸的引脚配置。
