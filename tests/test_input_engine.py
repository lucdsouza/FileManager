import unittest
from unittest.mock import MagicMock

from utils import InputEngine


class TestInputEngine(unittest.TestCase):
    def setUp(self):
        self.single_key = None
        self.combo_key = None

        self.input_engine = InputEngine(
            keys={
                "TEST": ("j", None),
                "TEST1": ("j", "l"),
                "TEST2": ("space", None)
                },
            get_key_callback=lambda: self.single_key,
            get_combo_callback=lambda: self.combo_key,
            special_keys_map={"space": " "}
        )

        self.input_engine.subscribe("TEST", MagicMock())
        self.input_engine.subscribe("TEST1", MagicMock())
        self.input_engine.subscribe("TEST2", MagicMock())

    def test_single_key_press(self):
        self.single_key = 106 # Decimal unicode for j.
        self.combo_key = None

        self.input_engine.process_input()

        self.input_engine._subscribers["TEST"][0].assert_called_once()

    def test_combo_key_press(self):
        self.single_key = 106 # Decimal unicode for j.
        self.combo_key = 108 # Decimal unicode for l.

        self.input_engine.process_input()

        self.input_engine._subscribers["TEST"][0].assert_not_called()
        self.input_engine._subscribers["TEST1"][0].assert_called_once()

    def test_space_mapped(self):
        self.single_key = 32 # Decimal unicode for space.
        self.combo_key = None

        self.input_engine.process_input()

        self.input_engine._subscribers["TEST2"][0].assert_called_once()

