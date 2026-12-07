import unittest
from csv_profiler import profile_csv_text


class TestCsvProfiler(unittest.TestCase):
    def test_profile_infers_types_and_nulls(self) -> None:
        sample = "id,score,city\n1,9.5,BLR\n2,,NYC\n3,8.0,BLR\n"
        profiles = {p.name: p for p in profile_csv_text(sample)}
        self.assertEqual(profiles["id"].inferred_type, "int")
        self.assertEqual(profiles["score"].inferred_type, "float")
        self.assertEqual(profiles["score"].null_count, 1)
        self.assertEqual(profiles["city"].unique_count, 2)


if __name__ == "__main__":
    unittest.main()
