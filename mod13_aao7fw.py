import unittest
import re
from datetime import datetime

# ---------------------------------------------------------
#  Validation functions (replace with your own if needed)
# ---------------------------------------------------------

def validate_symbol(symbol: str) -> bool:
    """Symbol must be 1–7 alphabetic characters, all caps."""
    return bool(re.fullmatch(r"[A-Z]{1,7}", symbol))

def validate_chart_type(chart_type: str) -> bool:
    """Chart type must be '1' or '2'."""
    return chart_type in ["1", "2"]

def validate_time_series(time_series: str) -> bool:
    """Time series must be '1', '2', '3', or '4'."""
    return time_series in ["1", "2", "3", "4"]

def validate_date(date_str: str) -> bool:
    """Date must follow YYYY-MM-DD format."""
    try:
        datetime.strptime(date_str, "%Y-%m-%d")
        return True
    except ValueError:
        return False


# ---------------------------------------------------------
#  Unit Tests
# ---------------------------------------------------------

class TestProject3Inputs(unittest.TestCase):

    # ---------- SYMBOL ----------
    def test_valid_symbol(self):
        self.assertTrue(validate_symbol("A"))
        self.assertTrue(validate_symbol("TSLA"))
        self.assertTrue(validate_symbol("ABCDEFG"))

    def test_invalid_symbol(self):
        self.assertFalse(validate_symbol("abc"))        # lowercase
        self.assertFalse(validate_symbol("AAPL1"))      # contains number
        self.assertFalse(validate_symbol("ABCDEFGHI"))  # too long
        self.assertFalse(validate_symbol(""))           # empty

    # ---------- CHART TYPE ----------
    def test_valid_chart_type(self):
        self.assertTrue(validate_chart_type("1"))
        self.assertTrue(validate_chart_type("2"))

    def test_invalid_chart_type(self):
        self.assertFalse(validate_chart_type("3"))
        self.assertFalse(validate_chart_type("0"))
        self.assertFalse(validate_chart_type("a"))

    # ---------- TIME SERIES ----------
    def test_valid_time_series(self):
        for value in ["1", "2", "3", "4"]:
            self.assertTrue(validate_time_series(value))

    def test_invalid_time_series(self):
        self.assertFalse(validate_time_series("5"))
        self.assertFalse(validate_time_series("0"))
        self.assertFalse(validate_time_series("a"))

    # ---------- START DATE ----------
    def test_valid_start_date(self):
        self.assertTrue(validate_date("2024-01-31"))

    def test_invalid_start_date(self):
        self.assertFalse(validate_date("01-31-2024"))  # wrong format
        self.assertFalse(validate_date("2024-13-01"))  # invalid month
        self.assertFalse(validate_date("2024-02-30"))  # invalid day

    # ---------- END DATE ----------
    def test_valid_end_date(self):
        self.assertTrue(validate_date("2023-12-25"))

    def test_invalid_end_date(self):
        self.assertFalse(validate_date("2023/12/25"))
        self.assertFalse(validate_date("2023-00-10"))
        self.assertFalse(validate_date("abcd-ef-gh"))


# ---------------------------------------------------------
#  Run tests
# ---------------------------------------------------------

if __name__ == "__main__":
    unittest.main()
