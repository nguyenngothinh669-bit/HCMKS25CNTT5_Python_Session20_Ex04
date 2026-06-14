import unittest
# Import trực tiếp hàm helper tính toán cần kiểm thử từ main
from main import calculate_actual_pay

class TestRosterSalary(unittest.TestCase):

    def test_calculate_pay_active_player(self):
        """Test Case 1: Tuyển thủ đang Active trạng thái -> Trả về chuẩn xác 100% lương"""
        active_player = {
            "player_id": "P01",
            "name": "Faker",
            "role": "Mid Lane",
            "salary": 5000.0,
            "status": "Active"
        }
        self.assertEqual(calculate_actual_pay(active_player), 5000.0)

    def test_calculate_pay_benched_player(self):
        """Test Case 2: Tuyển thủ đang Benched (Dự bị) -> Khấu trừ trả về đúng 50% lương gốc"""
        benched_player = {
            "player_id": "P03",
            "name": "Ruler",
            "role": "ADC",
            "salary": 6000.0,
            "status": "Benched"
        }
        # Kiểm tra tính chính xác của thuật toán khấu trừ lương
        self.assertEqual(calculate_actual_pay(benched_player), 3000.0)

if __name__ == "__main__":
    unittest.main() 