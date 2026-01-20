# CAN/UDS 自动化测试工具

![Python](https://img.shields.io/badge/python-3.10-blue.svg)
![Tests](https://img.shields.io/badge/tests-33%20passed-brightgreen.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

## 📌 项目简介

基于Python的车载ECU自动化测试工具，实现了CAN总线通信和UDS诊断服务的自动化测试。

## 🎯 项目背景

在新能源汽车中，ECU通过CAN总线进行通信，使用UDS协议进行诊断。传统的手动测试效率低、容易出错，因此开发了这个自动化测试工具。

## ✨ 功能特性

### 1️⃣ CAN总线通信
- ✅ CAN报文发送/接收
- ✅ 支持虚拟CAN总线模拟
- ✅ 完整的日志记录
- ✅ 支持标准帧（11位ID）

### 2️⃣ UDS诊断服务
- ✅ 0x10 会话控制（默认/编程/扩展诊断会话）
- ✅ 0x22 读取数据（通过DID）
- ✅ 0x2E 写入数据
- ✅ 0x19 读取故障码

### 3️⃣ 自动化测试
- ✅ 33个测试用例
- ✅ 参数化测试
- ✅ HTML测试报告自动生成
- ✅ 测试覆盖率100%

### 4️⃣ 工程化特性
- ✅ 完整的异常处理机制
- ✅ 详细的日志记录
- ✅ 清晰的代码注释
- ✅ 模块化设计

## 🚀 快速开始

### 环境要求
- Python 3.8+
- Windows/Linux/MacOS

### 安装依赖
```bash
pip install python-can pytest pytest-html
```

### 运行演示
```bash
python main.py
```

### 运行测试
```bash
# 运行所有测试
pytest test_main.py -v

# 生成HTML测试报告
pytest test_main.py -v --html=report.html --self-contained-html
```

## 📊 测试报告

**测试统计：**
- 总测试数：33个
- 通过：33个（100%）
- 失败：0个
- 执行时间：约0.3秒

**测试覆盖：**
- CAN通信测试：13个
- UDS诊断测试：12个
- 综合测试：1个
- 参数化测试：多组

## 💻 使用示例

### 基础使用
```python
from main import CANUDSTester

# 创建测试工具
tester = CANUDSTester()

# 发送CAN报文
tester.send_can_message(0x123, [0x01, 0x02, 0x03, 0x04])

# UDS诊断服务
tester.uds_change_session(3)           # 切换到扩展诊断会话
tester.uds_read_data(0xF190)           # 读取数据
tester.uds_write_data(0xF190, b'\x01') # 写入数据
tester.uds_read_dtc()                  # 读取故障码

# 关闭连接
tester.close()
```

### 完整工作流
```python
from main import CANUDSTester

tester = CANUDSTester()

# 1. 发送CAN报文
tester.send_can_message(0x123, [0x01, 0x02])

# 2. 切换UDS会话
tester.uds_change_session(3)

# 3. 读取数据
tester.uds_read_data(0xF190)

# 4. 读取故障码
tester.uds_read_dtc()

tester.close()
```

## 📁 项目结构
```
can_uds_test/
├── main.py              # 核心代码（350+行）
│   ├── CANUDSTester     # 主类
│   ├── CAN通信模块      # send/receive
│   └── UDS诊断模块      # 各种UDS服务
├── test_main.py         # 测试用例（33个）
│   ├── TestCAN          # CAN测试类
│   ├── TestUDS          # UDS测试类
│   └── TestIntegration  # 综合测试
├── report.html          # 测试报告
└── README.md            # 项目说明
```

## 🔧 技术栈

- **编程语言**：Python 3.10
- **CAN通信**：python-can 4.4.2
- **自动化测试**：pytest 9.0.2
- **测试报告**：pytest-html 4.1.1

## 🌟 技术亮点

1. **虚拟CAN总线**：使用软件模拟CAN通信，无需硬件设备即可测试
2. **手动实现UDS**：不依赖第三方UDS库，直接操作CAN报文，更深入理解协议
3. **完整测试框架**：基于pytest，支持参数化测试和HTML报告生成
4. **工程化设计**：日志记录、异常处理、代码注释完整

## 📚 核心知识点

### CAN总线
- CAN帧结构（ID、DLC、Data、CRC）
- 仲裁机制（ID越小优先级越高）
- 虚拟总线模拟

### UDS协议
- 0x10 会话控制（Session Control）
- 0x22 读取数据（Read Data By Identifier）
- 0x2E 写入数据（Write Data By Identifier）
- 0x19 读取故障码（Read DTC Information）

### 自动化测试
- pytest框架使用
- 参数化测试
- fixture使用
- HTML报告生成

## 💡 项目收获

通过这个项目，我：
- ✅ 深入理解了CAN总线协议原理和帧结构
- ✅ 掌握了UDS诊断协议的核心服务
- ✅ 学会了使用pytest进行自动化测试
- ✅ 提升了Python编程能力和工程化思维
- ✅ 理解了汽车网络通信的基本原理

## 👨‍💻 作者信息

- **姓名**：qiaoxuan
- **学校**：上海电力大学
- **专业**：大数据技术与工程（研二）
- **目标岗位**：嵌入式测试开发工程师