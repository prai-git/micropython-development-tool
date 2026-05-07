# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

MicroPython tools and scripts for STM32 microcontrollers. The repo contains:

- **`pyboard.py`** — The official MicroPython `pyboard` utility (from [micropython/micropython](https://github.com/micropython/micropython/blob/master/tools/pyboard.py)). Provides the `Pyboard` class for communicating with MicroPython devices over serial, telnet, or subprocess channels. Also serves as a CLI tool for running scripts, executing commands, and managing the device filesystem.
- **`main.py`** — A demo MicroPython script (runs on-device) with a UART-driven menu for LED blink, button detect, UART echo, and ADC read on an STM32 board (UART2 at 115200 baud, PA5 LED, PC13 button, PA0 ADC).
- **`default files/`** — Skeleton `boot.py` and `main.py` templates for fresh MicroPython boards.

## Common Commands

Upload a file to the board:
```
python pyboard.py --device COMx -f cp main.py :
```

Run a script on the board:
```
python pyboard.py --device COMx main.py
```

Execute an inline command:
```
python pyboard.py --device COMx -c "import machine; print(machine.freq())"
```

Filesystem operations (ls, cat, rm, mkdir, rmdir):
```
python pyboard.py --device COMx -f ls :
python pyboard.py --device COMx -f cat :main.py
```

The device defaults to `/dev/ttyACM0` (Linux) or can be set via `PYBOARD_DEVICE` env var. On Windows, use the appropriate COM port (e.g., `COM3`).

## Key Details

- `pyboard.py` requires `pyserial` (`pip install pyserial`). Telnet connections use Python's built-in `telnetlib`.
- Scripts in `main.py` and `default files/` use MicroPython APIs (`machine`, `pyb`, `time`) — not CPython stdlib. These run on the target device, not the host.
- The board connects via ST-Link VCP or USB DFU. REPL baud rate is 115200.
