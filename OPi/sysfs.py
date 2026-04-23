# -*- coding: utf-8 -*-
# Copyright (c) 2018 Richard Hull
# See LICENSE.md for details.

from contextlib import contextmanager
from OPi.constants import HIGH, LOW, IN, OUT, NONE, RISING, FALLING, BOTH, RED, GREEN

import os
import time

# Allow to wait up to 1 second for the file have the correct permissions
WAIT_PERMISSION_TIMEOUT = 1.0


def await_permissions(path):
    start_time = time.time()

    def timed_out():
        return time.time() - start_time >= WAIT_PERMISSION_TIMEOUT

    while not os.access(path, os.W_OK) and not timed_out():
        time.sleep(0.1)


@contextmanager
def value_descriptor(pin, mode="r"):
    path = "/sys/class/gpio/gpio{0}/value".format(pin)
    await_permissions(path)
    with open(path, mode) as fp:
        yield fp


def export(pin):
    path = "/sys/class/gpio/export"
    await_permissions(path)
    with open(path, "w") as fp:
        fp.write(str(pin))


def unexport(pin):
    path = "/sys/class/gpio/unexport"
    await_permissions(path)
    with open(path, "w") as fp:
        fp.write(str(pin))


def direction(pin, dir):
    assert dir in [IN, OUT]
    path = "/sys/class/gpio/gpio{0}/direction".format(pin)
    await_permissions(path)
    with open(path, "w") as fp:
        if dir == IN:
            fp.write("in")
        else:
            fp.write("out")


def input(pin):
    with value_descriptor(pin) as fp:
        value = fp.read()
        if value.strip() == str(LOW):
            return LOW
        else:
            return HIGH


def output(pin, value):
    str_value = "1" if value else "0"
    with value_descriptor(pin, "w") as fp:
        fp.write(str_value)


def edge(pin, trigger):
    assert trigger in [NONE, RISING, FALLING, BOTH]
    path = "/sys/class/gpio/gpio{0}/edge".format(pin)
    await_permissions(path)
    opts = {NONE: "none", RISING: "rising", FALLING: "falling", BOTH: "both"}
    with open(path, "w") as fp:
        fp.write(opts[trigger])


@contextmanager
def brightness_descriptor(pin, mode="r"):
    pass


def setled(led, value):
    pass


# Hardware PWM functionality:
#   resources: https://developer.toradex.com/knowledge-base/pwm-linux    &    https://www.faschingbauer.me/trainings/material/soup/hardware/pwm/topic.html


def PWM_Export(
    chip, pin
):  # some chips will have more than 1 pwm chip. the OPi PC+ only has 1 called pwmchip0. To list what chips are available use 'ls -l /sys/class/pwm'
    pass


def PWM_Unexport(chip, pin):
    pass


def PWM_Enable(chip, pin):  # enables PWM so that it can be controlled
    pass


def PWM_Disable(chip, pin):  # disables PWM
    pass


def PWM_Polarity(
    chip, pin, invert=False
):  # inverts the pwm signal. i.e rather than a higher duty cycle being brighter it becomes dimmer. Import to add as sometimes inverted is the defualt
    pass


def PWM_Period(chip, pin, pwm_period):  # in nanoseconds
    pass


def PWM_Frequency(chip, pin, pwm_frequency):  # in Hz
    pass


def PWM_Duty_Cycle_Percent(chip, pin, Duty_cycle):  # in percentage
    pass


def PWM_Duty_Cycle(chip, pin, Duty_cycle):  # in nanoseconds
    pass
