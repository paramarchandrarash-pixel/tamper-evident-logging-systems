# Tamper Evident Logging System

## Description
This project implements a tamper-evident logging system where log entries are cryptographically linked using hashing. Any modification, deletion, or reordering of logs can be detected.

## Features
- Add log entries
- View logs
- Verify log integrity
- Detect tampering

## Technologies Used
- Python
- JSON
- SHA-256 Hashing

## How to Run
1. Run main program:
   python main.py

2. Add logs and verify integrity

3. Run tampering test:
   python test_tampering.py

4. Verify again to detect tampering 