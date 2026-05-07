# MicroPython on STM32 – Quick Start Guide

## Overview

MicroPython brings the power of Python to STM32 microcontrollers, enabling rapid prototyping, interactive testing, and simplified embedded development. This guide covers setup, flashing firmware, and working with key peripherals.

## Why Use MicroPython on STM32?

* **Instant REPL Access** for real-time testing of peripherals
* **Rapid Iteration** with script-based deployment (`main.py`)
* **Simplified Coding** using Python’s high-level syntax
* **Automation-Friendly** via tools like `pyboard.py`
* **Direct Peripheral Control** through modules like `machine` and `pyb`
* **Live Debugging** without hardware debuggers

## Minimum Hardware Requirements

| Feature       | Recommended         |
| ------------- | ------------------- |
| Flash         | ≥ 256 KB            |
| RAM           | ≥ 32 KB             |
| CPU           | ARM Cortex-M4 or M7 |
| Clock Speed   | ≥ 48 MHz            |
| USB Interface | Required            |
| Programmer    | ST-Link or USB DFU  |

> Supported boards: [micropython.org/stm32](https://micropython.org/stm32)

## Flashing Firmware with STM32CubeProgrammer

1. Download firmware: [MicroPython Downloads](https://micropython.org/download/)
2. Connect board via ST-Link
3. Launch CubeProgrammer and erase flash
4. Load `.hex` or `.bin` file
5. Flash and verify

## Getting Started with REPL

* Use PuTTY/Tera Term, baud rate `115200`
* REPL starts on reset
* Interact with Python code live

## Uploading Files with `pyboard.py`

```bash
python pyboard.py --device COMx -f cp main.py :
```

* [pyboard.py Docs](https://docs.micropython.org/en/v1.12/reference/pyboard.py.html)
* [pyboard.py GitHub](https://github.com/micropython/micropython/blob/master/tools/pyboard.py)

## Rebuilding MicroPython from Source

```bash
git clone https://github.com/micropython/micropython.git
sudo apt install gcc-arm-none-eabi gdb-multiarch build-essential
make -C ports/stm32 submodules
make BOARD=<BOARD_NAME>
```

---

