import unittest
from SS03 import determine_winner 

class TestMatchWinner(unittest.TestCase):

    def test_team_a_wins(self):
        """Test case 1: Đội A thắng trận đấu (score_a > score_b)"""
        match_data = {
            "match_id": "M01",
            "team_a": "T1",
            "team_b": "GenG",
            "score_a": 2,
            "score_b": 1,
            "status": "Completed"
        }
        result = determine_winner(match_data)
        self.assertEqual(result, "T1", "Thất bại: Hàm phải trả về 'T1' khi Đội A thắng.")

    def test_team_b_wins(self):
        """Test case bổ sung: Đội B thắng trận đấu (score_b > score_a)"""
        match_data = {
            "match_id": "M01",
            "team_a": "T1",
            "team_b": "GenG",
            "score_a": 0,
            "score_b": 3,
            "status": "Completed"
        }
        result = determine_winner(match_data)
        self.assertEqual(result, "GenG", "Thất bại: Hàm phải trả về 'GenG' khi Đội B thắng.")

    def test_match_draw(self):
        """Test case 2: Trận đấu có kết quả hòa (score_a == score_b)"""
        match_data = {
            "match_id": "M02",
            "team_a": "JDG",
            "team_b": "BLG",
            "score_a": 1,
            "score_b": 1,
            "status": "Completed"
        }
        result = determine_winner(match_data)
        self.assertEqual(result, "Draw", "Thất bại: Hàm phải trả về 'Draw' khi tỷ số hòa.")

    def test_match_pending(self):
        """Test case 3: Trận đấu chưa diễn ra (status = 'Pending')"""
        match_data = {
            "match_id": "M03",
            "team_a": "G2",
            "team_b": "FNC",
            "score_a": 0,
            "score_b": 0,
            "status": "Pending"
        }
        result = determine_winner(match_data)
        self.assertEqual(result, "Not Started", "Thất bại: Phải trả về 'Not Started' nếu trận đấu đang Pending.")

    def test_missing_keys_exception(self):
        """Test case bẫy dữ liệu lỗi (KeyError): Khuyết thiếu key trong dictionary"""
        invalid_match = {
            "match_id": "M04",
            "team_a": "T1",
            # Thiếu team_b, score_a, score_b
            "status": "Completed"
        }
        result = determine_winner(invalid_match)
        self.assertEqual(result, "Data Error", "Thất bại: Phải trả về 'Data Error' khi thiếu cấu trúc dữ liệu.")


unittest.main()