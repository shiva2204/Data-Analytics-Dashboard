"""Run from the project directory with python -m unittest -v."""
import unittest
from pathlib import Path

from streamlit.testing.v1 import AppTest


class DashboardTests(unittest.TestCase):
    def setUp(self):
        path = Path(__file__).with_name("dashboard.py")
        self.app = AppTest.from_file(str(path), default_timeout=20).run()
        self.assertFalse(self.app.exception)

    def upload(self, data):
        self.app.file_uploader[0].upload("input.csv", data, "text/csv").run()
        self.assertFalse(self.app.exception)

    def test_sample_and_all_charts(self):
        self.assertEqual([m.value for m in self.app.metric], ["12", "4", "0"])
        for mode in ("Histogram", "Box plot", "Scatter plot"):
            self.app.radio[0].set_value(mode).run()
            self.app.selectbox[1].set_value("channel").run()
            self.assertFalse(self.app.exception)
            self.assertEqual(len(self.app.get("plotly_chart")), 1)

    def test_sample_scatter_defaults(self):
        self.app.radio[0].set_value("Scatter plot").run()
        self.assertEqual(self.app.selectbox[0].value, "orders")
        self.assertEqual(self.app.selectbox[2].value, "returns")
        self.assertFalse(self.app.exception)

    def test_two_numeric_columns_without_sample_names(self):
        self.upload(b"qty,price\n2,10\n5,14\n")
        self.app.radio[0].set_value("Scatter plot").run()
        self.assertEqual(self.app.selectbox[0].value, "qty")
        self.assertEqual(self.app.selectbox[2].value, "price")
        self.assertFalse(self.app.exception)

    def test_upload_widget_limit(self):
        self.assertEqual(self.app.file_uploader[0].proto.max_upload_size_mb, 5)

    def test_text_only(self):
        self.upload(b"name,city\nAda,Pune\nSam,Delhi\n")
        self.assertTrue(self.app.info)
        self.assertEqual(len(self.app.get("plotly_chart")), 0)
        self.assertEqual(len(self.app.dataframe), 3)

    def test_single_numeric_column(self):
        self.upload(b"cost\n12\n24\n")
        self.assertNotIn("Scatter plot", self.app.radio[0].options)
        self.app.radio[0].set_value("Box plot").run()
        self.assertFalse(self.app.exception)
        self.assertEqual(len(self.app.get("plotly_chart")), 1)

    def test_counts_missing_values(self):
        self.upload(b"item,qty\nA,4\nB,\n")
        self.assertEqual(self.app.metric[2].value, "1")

    def test_invalid_inputs(self):
        for data in (b"", b"name,qty\n", b"\xff", b"a,b\n1,2\n3,4,5\n"):
            with self.subTest(data=data):
                self.app.file_uploader[0].clear().run()
                self.upload(data)
                self.assertTrue(self.app.error)
                self.assertEqual(len(self.app.metric), 0)

    def test_file_limit(self):
        self.upload(b"x" * 5_000_001)
        self.assertIn("5 MB", self.app.error[0].value)


if __name__ == "__main__":
    unittest.main()
