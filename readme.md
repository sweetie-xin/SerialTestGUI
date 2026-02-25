# SerialTestGUI

基于PyQt5的串口测试图形界面应用程序，用于控制Korad系列电源供应器，可以读取电压和电流输出，并提供数据记录功能。

## 功能特性

- 图形化界面控制电源供应器
- 实时显示电压和电流输出值
- 串口设备自动检测和选择
- 数据导出至CSV文件
- 支持MySQL数据库存储

## 环境要求

- Python 3.x
- PyQt5
- pyserial
- pandas
- pymysql
- paramiko

## 安装依赖

```bash
pip install pyqt5 pyserial pandas pymysql paramiko

## 使用方法
1. 连接Korad电源供应器到计算机USB端口
2. 运行主程序：python main.py
3. 在下拉菜单中选择对应的串口
4. 点击"volt"按钮获取电压值
5. 点击"current"按钮获取电流值
6. 文件说明
main.py - 主GUI应用程序
MainWindow.py - Qt Designer生成的界面定义
koradserial.py - Korad电源供应器通信协议实现
SerialReadFromSerialCMDLineTool.py - 串口通信命令行工具
test_koradserial.py - 单元测试文件


### 注意事项
- 确保正确设置串口参数（波特率等）
- 需要管理员权限访问串口设备
- MySQL数据库配置需在代码中修改用户名密码等信息

### 命令支持
VOUT1? - 读取通道1电压输出
IOUT1? - 读取通道1电流输出
VSET1:3.3 - 设置通道1电压为3.3V
ISET1:1.0 - 设置通道1电流为1.0A
OUT1 - 开启输出
OUT0 - 关闭输出


### 故障排除
如果无法连接到设备，请检查：
电源供应器是否正确连接
串口驱动是否安装
是否有其他程序占用串口
设备权限是否正确设置