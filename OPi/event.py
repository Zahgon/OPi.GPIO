# -*- coding: utf-8 -*-
# Copyright (c) 2018 Richard Hull
# See LICENSE.md for details.

import threading
import select

from select import EPOLLIN, EPOLLET, EPOLLPRI

from OPi.constants import NONE, RISING, FALLING, BOTH
from OPi import sysfs


_threads = {}


class _worker(threading.Thread):

    # TODO: implement bouncetime
    def __init__(self, pin, trigger, callback=None):
        super(_worker, self).__init__()
        self.daemon = True
        self._pin = pin
        self._trigger = trigger
        self._event_detected = False
        self._lock = threading.Lock()
        self._finished = False
        self._callbacks = []
        if callback is not None:
            self.add_callback(callback)

    def add_callback(self, callback):
        pass

    def event_detected(self):
        pass

    def cancel(self):
        pass

    def run(self):
        pass

    def join(self):
        pass

    def notify_callbacks(self):
        pass


def blocking_wait_for_edge(pin, trigger, timeout=-1):
    pass


def edge_detected(pin):
    pass


def add_edge_detect(pin, trigger, callback=None):
    pass


def remove_edge_detect(pin):
    pass


def add_edge_callback(pin, callback):
    pass


def cleanup(pin=None):
    pass
