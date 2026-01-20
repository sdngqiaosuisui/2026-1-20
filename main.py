"""
CAN/UDS 自动化测试工具
作者：qiaoxuan
学校：上海电力大学
"""

import can
import logging

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

class CANUDSTester:
    """CAN/UDS自动化测试工具"""

    def __init__(self):
        """初始化CAN"""
        # 创建虚拟CAN总线
        self.bus = can.interface.Bus(channel='test', interface='virtual')
        logging.info("✅ CAN总线初始化成功")

    # ===== CAN功能 =====

    def send_can_message(self, can_id, data):
        """
        发送CAN报文

        Args:
            can_id: CAN ID (0x000-0x7FF)
            data: 数据列表，例如 [0x01, 0x02, 0x03]

        Returns:
            bool: 成功返回True
        """
        try:
            msg = can.Message(
                arbitration_id=can_id,
                data=data,
                is_extended_id=False
            )
            self.bus.send(msg)
            logging.info(f"📤 发送CAN: ID=0x{can_id:03X}, Data={data}")
            return True
        except Exception as e:
            logging.error(f"❌ 发送失败: {e}")
            return False

    def receive_can_message(self, timeout=1.0):
        """
        接收CAN报文

        Args:
            timeout: 超时时间（秒）

        Returns:
            can.Message 或 None
        """
        try:
            msg = self.bus.recv(timeout=timeout)
            if msg:
                logging.info(
                    f"📥 接收CAN: ID=0x{msg.arbitration_id:03X}, "
                    f"Data={list(msg.data)}"
                )
            return msg
        except Exception as e:
            logging.error(f"❌ 接收失败: {e}")
            return None

    # ===== UDS模拟功能（简化版，不依赖udsoncan）=====

    def uds_send_request(self, service_id, data=[]):
        """
        发送UDS请求（手动实现，不依赖udsoncan）

        Args:
            service_id: 服务ID，例如 0x10, 0x22, 0x19
            data: 附加数据

        Returns:
            bool: 成功返回True
        """
        try:
            # 构造UDS请求报文
            uds_data = [service_id] + data

            # 通过CAN发送（使用诊断ID 0x7E0）
            self.send_can_message(0x7E0, uds_data)
            logging.info(f"✅ UDS请求成功: Service=0x{service_id:02X}")
            return True
        except Exception as e:
            logging.error(f"❌ UDS请求失败: {e}")
            return False

    def uds_change_session(self, session):
        """
        UDS会话控制 (0x10)

        Args:
            session: 会话类型
                1 - 默认会话
                2 - 编程会话
                3 - 扩展诊断会话

        Returns:
            bool: 成功返回True
        """
        return self.uds_send_request(0x10, [session])

    def uds_read_data(self, did):
        """
        UDS读取数据 (0x22)

        Args:
            did: 数据标识符，例如 0xF190

        Returns:
            bool: 成功返回True
        """
        # DID是2字节，需要拆分成高字节和低字节
        did_high = (did >> 8) & 0xFF
        did_low = did & 0xFF
        return self.uds_send_request(0x22, [did_high, did_low])

    def uds_write_data(self, did, data):
        """
        UDS写入数据 (0x2E)

        Args:
            did: 数据标识符
            data: 要写入的数据（bytes或list）

        Returns:
            bool: 成功返回True
        """
        did_high = (did >> 8) & 0xFF
        did_low = did & 0xFF

        if isinstance(data, bytes):
            data = list(data)

        return self.uds_send_request(0x2E, [did_high, did_low] + data)

    def uds_read_dtc(self):
        """
        UDS读取故障码 (0x19)

        Returns:
            bool: 成功返回True
        """
        # 0x19 0x02 0xFF 表示读取所有故障码
        return self.uds_send_request(0x19, [0x02, 0xFF])

    # ===== 工具功能 =====

    def close(self):
        """关闭连接"""
        try:
            self.bus.shutdown()
            logging.info("🔴 连接已关闭")
        except:
            pass


# ===== 演示程序 =====
if __name__ == "__main__":
    print("="*60)
    print("CAN/UDS 自动化测试工具 - 演示")
    print("="*60)

    # 创建测试工具
    tester = CANUDSTester()

    # 测试CAN通信
    print("\n📌 测试1: CAN通信")
    tester.send_can_message(0x123, [0x01, 0x02, 0x03, 0x04])

    # 测试UDS会话
    print("\n📌 测试2: UDS会话控制")
    tester.uds_change_session(3)

    # 测试读取数据
    print("\n📌 测试3: UDS读取数据")
    tester.uds_read_data(0xF190)

    # 测试读取故障码
    print("\n📌 测试4: UDS读取故障码")
    tester.uds_read_dtc()

    # 关闭连接
    tester.close()
    print("\n✅ 演示完成！")