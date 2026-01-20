"""
测试用例
"""

import pytest
from main import CANUDSTester

class TestCAN:
    """测试CAN通信功能"""

    @pytest.fixture
    def tester(self):
        """创建测试对象"""
        t = CANUDSTester()
        yield t
        t.close()

    def test_send_normal_message(self, tester):
        """测试发送正常报文"""
        result = tester.send_can_message(0x123, [0x01, 0x02, 0x03])
        assert result == True

    def test_send_empty_data(self, tester):
        """测试发送空数据"""
        result = tester.send_can_message(0x123, [])
        assert result == True

    def test_send_max_data(self, tester):
        """测试发送最大长度数据（8字节）"""
        result = tester.send_can_message(0x123, [0xFF] * 8)
        assert result == True

    def test_send_min_id(self, tester):
        """测试最小CAN ID"""
        result = tester.send_can_message(0x000, [0x01])
        assert result == True

    def test_send_max_id(self, tester):
        """测试最大CAN ID"""
        result = tester.send_can_message(0x7FF, [0x01])
        assert result == True

    # 参数化测试：测试多个CAN ID
    @pytest.mark.parametrize("can_id", [
        0x100, 0x200, 0x300, 0x400, 0x500,
        0x600, 0x700
    ])
    def test_multiple_can_ids(self, tester, can_id):
        """测试多个不同的CAN ID"""
        result = tester.send_can_message(can_id, [0x01, 0x02])
        assert result == True

    # 参数化测试：测试不同数据长度
    @pytest.mark.parametrize("data_len", [0, 1, 2, 4, 6, 8])
    def test_different_data_lengths(self, tester, data_len):
        """测试不同的数据长度"""
        data = [0x01] * data_len
        result = tester.send_can_message(0x123, data)
        assert result == True


class TestUDS:
    """测试UDS诊断功能"""

    @pytest.fixture
    def tester(self):
        """创建测试对象"""
        t = CANUDSTester()
        yield t
        t.close()

    def test_session_default(self, tester):
        """测试默认会话"""
        result = tester.uds_change_session(1)
        assert result == True

    def test_session_programming(self, tester):
        """测试编程会话"""
        result = tester.uds_change_session(2)
        assert result == True

    def test_session_extended(self, tester):
        """测试扩展诊断会话"""
        result = tester.uds_change_session(3)
        assert result == True

    # 参数化测试：测试所有会话类型
    @pytest.mark.parametrize("session", [1, 2, 3])
    def test_all_sessions(self, tester, session):
        """测试所有会话类型"""
        result = tester.uds_change_session(session)
        assert result == True

    def test_read_data(self, tester):
        """测试读取数据"""
        result = tester.uds_read_data(0xF190)
        assert result == True  # 修改：现在返回bool

    def test_write_data(self, tester):
        """测试写入数据"""
        result = tester.uds_write_data(0xF190, b'\x01\x02\x03\x04')
        assert result == True

    def test_read_dtc(self, tester):
        """测试读取故障码"""
        result = tester.uds_read_dtc()
        assert result == True  # 修改：现在返回bool

    # 参数化测试：测试读取多个DID
    @pytest.mark.parametrize("did", [
        0xF190, 0xF191, 0xF192, 0xF193, 0xF194
    ])
    def test_read_multiple_dids(self, tester, did):
        """测试读取多个不同的DID"""
        result = tester.uds_read_data(did)
        assert result == True  # 修改：现在返回bool


class TestIntegration:
    """综合测试"""

    @pytest.fixture
    def tester(self):
        """创建测试对象"""
        t = CANUDSTester()
        yield t
        t.close()

    def test_complete_workflow(self, tester):
        """测试完整工作流"""
        # 1. 发送CAN报文
        assert tester.send_can_message(0x123, [0x01, 0x02]) == True

        # 2. 切换UDS会话
        assert tester.uds_change_session(3) == True

        # 3. 读取数据
        result = tester.uds_read_data(0xF190)
        assert result == True  # 修改：现在返回bool

        # 4. 读取故障码
        result = tester.uds_read_dtc()
        assert result == True  # 修改：现在返回bool