import unittest

from utils import Observer


class TestObserver(unittest.TestCase):
    def setUp(self):
        self.observer = Observer()

    def test_subscribe(self):
        self.observer.subscribe("SUBS", lambda a: a)

        self.assertTrue(
            "SUBS" in self.observer._subscribers,
            "Subscribers should have a 'SUBS' event."
        )

        self.assertEqual(
            len(self.observer._subscribers["SUBS"]),
            1,
            "Subscribers for the event 'SUBS' should be 1."
        )

    def test_notify(self):
        def test_func(a):
            self.assertEqual(a, 10, "Notify argument should be 10.")

        self.observer.subscribe("NOTF", test_func)

        self.observer.notify("NOTF", 10)

    def test_unsubscribe(self):
        def test_func(a):
            return True

        self.observer.subscribe("UNSUB", test_func)
        self.observer.unsubscribe("UNSUB", test_func)

        self.assertEqual(
            len(self.observer._subscribers["UNSUB"]),
            0,
            "Subscribers for the event 'UNSUB' should be 0."
        )
