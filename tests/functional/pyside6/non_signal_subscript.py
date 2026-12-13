"""Test that subscripting a non-signal attribute keeps normal inference."""
# pylint: disable=missing-class-docstring,missing-function-docstring
from PySide6.QtCore import QObject
from PySide6.QtWidgets import QDoubleSpinBox


class MyObject(QObject):
    def __init__(self):
        self.boxes: list[QDoubleSpinBox] = []


def my_function(my_object: MyObject):
    my_object.boxes[0].setValue(0)
