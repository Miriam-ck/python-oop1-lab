#!/usr/bin/env python3

class Book:
    """Represents an online book in the bookstore."""

    def __init__(self, title, page_count):
        self.title = title
        self._page_count = None
        self.page_count = page_count  # runs the setter below

    @property
    def page_count(self):
        return self._page_count

    @page_count.setter
    def page_count(self, value):
        # Only accept whole numbers
        if isinstance(value, int):
            self._page_count = value
        else:
            print("page_count must be an integer")

    def turn_page(self):
        print("Flipping the page...wow, you read fast!")
        