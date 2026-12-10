#!/usr/bin/env python3

class Coffee:
    """Represents a coffee sold by the bookstore."""

    def __init__(self, size, price):
        self._size = None
        self.size = size  # runs the setter below
        self.price = price

    @property
    def size(self):
        return self._size

    @size.setter
    def size(self, value):
        # Only the three menu sizes are allowed
        if value in ("Small", "Medium", "Large"):
            self._size = value
        else:
            print("size must be Small, Medium, or Large")

    def tip(self):
        print("This coffee is great, here’s a tip!")
        self.price += 1