# encoding=utf-8
import csv
from koradserial import KoradSerial
import serial.tools.list_ports

class SerialReadVoltCurrent():
    """CMD line Tool for reading volt and current from USB serial port"""
    def __init__(self):
        """Init"""
        self.com_port = None
        self.device = None
        if self.com_port:
            self.connect(port)
    
    def connect(self, port):
        """连接到指定串口
        :param port: 串口端口名称
        """
        try:
            self.device = KoradSerial(port)
            self.com_port = port
            return True
        except Exception as e:
            print(f"连接串口 {port}失败: {e}")
            return False

    def find_com_port(self):
        """ List all USB Serial Ports in your local PC"""
        ports_list = serial.tools.list_ports.comports()
        available_ports = []
        for comport in ports_list:
            available_ports.append(comport[0])
        return available_ports

    def read_com(self):
        """read data or content from serial coms"""
        if not self.device:
            raise RuntimeError("未连接到串口设备")
        #这里根据实际需要实现读取逻辑
        return ""

    def send_com(self, text=""):
        """发送命令到串口设备
        :param text:的命令
        """
        if not self.device:
            raise RuntimeError("未连接到串口设备")
        
        if not text:
            return "OK"
            
        try:
            #根据命令类型选择正确的处理方法
            if text.startswith("VOUT"):
                channel_num = text[4] if len(text) > 4 else "1"
                if text.endswith("?"):
                    # 读取电压输出
                    voltage = self.device.channels[int(channel_num)-1].output_voltage
                    return str(voltage) if voltage is not None else "0.0"
            elif text.startswith("IOUT"):
                channel_num = text[4] if len(text) > 4 else "1"
                if text.endswith("?"):
                    # 读取电流输出
                    current = self.device.channels[int(channel_num)-1].output_current
                    return str(current) if current is not None else "0.0"
            # 添加其他命令处理...
                
        except Exception as e:
            print(f"执行命令 {text} 时出错: {e}")
            return str(e)
        
        return "OK"

    def save_result_to_csv(self, data_list, write_header=False):
         """save results to csv
        :param data_list:入的数据列表
        :param write_header: 是否写入表头
        """
        try:
            # 使用with语句确保文件正确关闭
            with open('result.csv', 'a', encoding='utf-8', newline='') as f:
                csv_writer = csv.writer(f)
                
                #只在首次写入时添加表头
                if write_header:
                    csv_writer.writerow(["timestamp", "voltage", "current"])
                
                #写入数据
                if data_list:
                    import time
                    timestamp = time.strftime("%Y-%m-%d %H:%M:%S")
                    row = [timestamp] + list(data_list)
                    csv_writer.writerow(row)            
        except Exception as e:
            print(f"保存CSV文件时出错: {e}")

if __name__ == '__main__':
    tool = SerialReadVoltCurrent()
    #显示可用串口
    available_ports = tool.find_com_port()
    if available_ports:
        print("可用串口:")
        for i, port in enumerate(available_ports):
            print(f"  {i+1}. {port}")
        port_choice = input("请选择串口编号 (直接回车跳过连接): ")
        if port_choice.isdigit() and 1 <= int(port_choice) <= len(available_ports):
            selected_port = available_ports[int(port_choice)-1]
            if tool.connect(selected_port):
                print(f"已连接到 {selected_port}")
            else:
                print("连接失败")
    else:
        print("未找到可用串口")
    
    # 创建CSV文件并写入表头
    tool.save_result_to_csv([], write_header=True)
    
    while True:
        print("> ", end="")
        cmd = input().strip()

        if cmd == 'exit':
            break
        if cmd == 'help':
            print("可用命令:")
            print("  VOUT1?     - 读取通道1电压输出")
            print("  IOUT1?     - 读取通道1电流输出")
            print("  exit       - 退出程序")

        if cmd.startswith('VOUT'):
            result = tool.send_com(text=cmd)
            print(f"电压: {result}V")
            tool.save_result_to_csv([result, ""])

        elif cmd.startswith('IOUT'):
            result = tool.send_com(text=cmd)
            print(f"电流: {result}A")
            tool.save_result_to_csv(["", result])
            
        elif cmd:  #其他命令
            result = tool.send_com(text=cmd)
            if result != "OK":
                print(f"结果: {result}")
    
    # 关闭连接
    if tool.device:
        tool.device.close()
    print("程序已退出")