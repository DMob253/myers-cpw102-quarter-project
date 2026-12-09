import unittest
from UFix import maintenance_items


class TestUFix(unittest.TestCase):

    def test_engine_oil_interval(self):
        self.assertEqual(maintenance_items["Engine Oil and Filter"], 7500)

    def test_spark_plug_interval(self):
        self.assertEqual(maintenance_items["Spark Plugs"], 97500)

    def test_coolant_interval(self):
        self.assertEqual(maintenance_items["Engine Coolant"], 150000)


if __name__ == "__main__":
    unittest.main()


from UFix import maintenance_items


def test_engine_oil_interval():
    assert maintenance_items["Engine Oil and Filter"] == 7500


def test_spark_plug_interval():
    assert maintenance_items["Spark Plugs"] == 97500


def test_coolant_interval():
    assert maintenance_items["Engine Coolant"] == 150000