# =============================================================================
# main.py — Application Entry Point for Python AI Chatbot
# =============================================================================
#
# This is the ONLY file you need to run to start the chatbot.
#
# What this file does:
#   1. Checks that Python 3.8+ is installed
#   2. Creates the root Tkinter window
#   3. Passes the window to ChatApp (which builds the entire UI)
#   4. Starts the Tkinter event loop (mainloop) to keep the window open
#
# HOW TO RUN:
#   Open a terminal/command prompt in this folder and type:
#       python main.py
#
# REQUIREMENTS:
#   - Python 3.8 or higher (download from https://python.org)
#   - Tkinter (built into Python — no installation needed)
#   - No other external libraries required!
# =============================================================================

import sys
import tkinter as tk

# ── Python version check ──────────────────────────────────────────────────────
# This project uses features from Python 3.8+ (e.g., str | None type hints)
if sys.version_info < (3, 8):
    print("=" * 50)
    print("ERROR: Python 3.8 or higher is required.")
    print(f"Your version: Python {sys.version}")
    print("Please upgrade Python at: https://python.org")
    print("=" * 50)
    sys.exit(1)

# ── Import our GUI module ────────────────────────────────────────────────────
from gui import ChatApp


# =============================================================================
# MAIN FUNCTION
# =============================================================================
def main():
    """
    Entry point of the Python AI Chatbot application.

    Steps:
      1. Create the Tkinter root window
      2. Initialize ChatApp with the root window
         → This builds all widgets, connects the chatbot engine, shows greeting
      3. Start root.mainloop() — the Tkinter event loop
         → This keeps the window open and listens for user interactions
         → The loop runs until the user closes the window
    """
    # Step 1: Create the root (main) Tkinter window
    root = tk.Tk()

    # Step 2: Initialize the ChatApp (builds the full GUI)
    app = ChatApp(root)

    # Step 3: Start the event loop — this blocks until the window is closed
    root.mainloop()


# =============================================================================
# Guard: Only run main() if this file is executed directly
# (not when imported as a module by another file)
# =============================================================================
if __name__ == "__main__":
    main()
