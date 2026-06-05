# Port Scanner

A simple TCP port scanner implemented in Python.

## Description

This script scans a fixed list of ports on a target host and reports whether each port is OPEN or CLOSED.

## Features

- Scans ports: 21, 22, 23, 25, 53, 80, 110, 443
- Uses Python socket connections
- Prints scan start time and target information
- Handles keyboard interrupt, DNS resolution errors, and socket connection errors

## Requirements

- Python 3

## Usage

Run the script from the command line:

```bash
python3 port_scanner.py
```

## Notes

- The target host is currently hard-coded as `127.0.0.1`.
- You can modify `target_host` and `ports_to_scan` inside `port_scanner.py` to scan a different host or port range.
