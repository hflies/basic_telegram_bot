TELEGRAM-BASED ACCESS CONTROL BOT (PYTHON)

OVERVIEW
This project implements a Telegram bot in Python that allows users to control access points such as doors or gates by sending simple commands through a chat interface. The bot listens for predefined commands and triggers corresponding actions, providing immediate feedback to the user.

The solution is designed as a lightweight and extensible control layer that can later be integrated with databases, microcontrollers, and physical access systems.

OBJECTIVE

Enable remote access control using Telegram messages

Provide a simple command-based interface for users

Prevent repeated or conflicting commands using time-based logic

Serve as a foundation for physical access control systems

FEATURES

Command-based control (door and gate)

User feedback via Telegram messages

Basic concurrency protection using time thresholds

Continuous message listening using a threaded loop

COMMAND LOGIC

Command "1"

Executes the action to open Door 1

Sends confirmation message to the user

Command "2"

Executes the action to open the gate

Includes a time lock to prevent multiple openings in short intervals

Sends an error message if the gate was recently activated

Invalid commands

Sends a help message with valid command instructions

TECHNOLOGY STACK

Python 3

Telegram Bot API (telepot)

Event-driven message handling

Time-based state control

PROJECT STRUCTURE

telegram_access_bot.py
README.txt

HOW IT WORKS

The bot connects to Telegram using a bot token

Listens continuously for incoming messages

Parses user commands

Executes logic based on the command received

Sends feedback messages to the user

Applies timing rules to avoid repeated activations

EXTENSIBILITY AND REAL-WORLD INTEGRATION

This project is designed to be extended with additional components, such as:

Database integration to store access states and logs

State-based control using relational or NoSQL databases

Integration with ESP32 or similar microcontrollers

Triggering physical relays for electric doors or gates

Communication between the bot and embedded devices via APIs, MQTT, or HTTP

This architecture allows Telegram to act as the user interface layer, while the physical access logic is handled by external systems.

LIMITATIONS

No user authentication or role management

No persistent state storage (in-memory only)

No encryption beyond Telegram transport

Single-instance execution

DISCLAIMER

This project is intended for educational, experimental, and prototyping purposes. Proper security measures should be implemented before deploying in production or controlling real physical infrastructure.

AUTHOR

Developed by a Data Scientist and Engineer with experience in Python automation, IoT integration, and control systems.