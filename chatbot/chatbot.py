# =============================================================================
# chatbot.py — Chatbot Brain / Logic Engine
# =============================================================================
# This file contains the core AI logic of the Python AI Chatbot.
# It processes user input and returns appropriate responses.
# This is a RULE-BASED chatbot — no machine learning required!
#
# How it works (step by step):
#   1. Receive the user's raw text input
#   2. Convert text to lowercase for case-insensitive matching
#   3. Check for math expressions → evaluate with eval()
#   4. Check for date / time queries → return live datetime
#   5. Check for joke / motivation requests → return random item
#   6. Scan the RESPONSES dictionary for keyword matches
#   7. If nothing matched → return a polite fallback message
#
# Classes:
#   ChatbotEngine — main class with get_response() as the entry method
# =============================================================================

import re
import datetime
from responses import (
    RESPONSES,
    get_random_joke,
    get_random_quote,
    get_fallback,
    get_response_for_key,
)


# =============================================================================
# CLASS: ChatbotEngine
# =============================================================================
class ChatbotEngine:
    """
    The core chatbot engine that processes user input and generates responses.

    This is a rule-based engine: it matches user input against a dictionary
    of keywords and returns pre-written responses. No AI/ML training required.

    Attributes:
        message_count (int)  : Counts messages sent in the current session.
        bot_name      (str)  : The chatbot's display name.
        version       (str)  : Version number of the chatbot.
    """

    def __init__(self):
        """
        Constructor — initialize the chatbot with default values.
        Called automatically when a ChatbotEngine object is created.
        """
        self.message_count = 0   # Tracks how many messages have been exchanged
        self.bot_name = "Python AI Chatbot"
        self.version = "1.0"

    # =========================================================================
    # PUBLIC METHOD: get_response
    # =========================================================================
    def get_response(self, user_input: str) -> str:
        """
        Main public method — takes user input and returns the bot's response.

        This is the ONLY method the GUI needs to call to get a response.
        All the internal logic (math, date, jokes, keywords) is handled here.

        Args:
            user_input (str): The raw text typed by the user.

        Returns:
            str: The chatbot's response text (may include emojis/newlines).
        """
        # ── Guard: check for empty input ─────────────────────────────────
        user_input = user_input.strip()
        if not user_input:
            return "Please type something so I can help you! 😊"

        # Increment message counter for this session
        self.message_count += 1

        # Convert to lowercase for case-insensitive comparisons
        text = user_input.lower()

        # ── Priority 1: Math expression detection ─────────────────────────
        math_result = self._try_math(text)
        if math_result is not None:
            return math_result

        # ── Priority 2: Date query ────────────────────────────────────────
        if any(word in text for word in ["date", "today", "what day", "which day"]):
            return self._get_date_response()

        # ── Priority 3: Time query ────────────────────────────────────────
        if any(word in text for word in ["time", "clock", "what time", "current time"]):
            return self._get_time_response()

        # ── Priority 4: Joke request ──────────────────────────────────────
        if any(word in text for word in ["joke", "funny", "laugh", "make me laugh", "humor", "comedy"]):
            return f"😄 Here's one for you:\n\n{get_random_joke()}"

        # ── Priority 5: Motivation / Quote request ────────────────────────
        if any(word in text for word in ["motivat", "inspir", "quote", "encourage", "uplift"]):
            return f"Here's something to inspire you today! 🌟\n\n{get_random_quote()}"

        # ── Priority 6: Keyword matching from RESPONSES dictionary ─────────
        response = self._match_keywords(text)
        if response:
            return response

        # ── Priority 7: No match found — return polite fallback ────────────
        return get_fallback()

    # =========================================================================
    # PRIVATE METHOD: _try_math
    # =========================================================================
    def _try_math(self, text: str) -> str | None:
        """
        Detect and evaluate a simple math expression from the user's input.

        Uses regex to extract only safe characters (digits and operators),
        then uses Python's built-in eval() to calculate the result.

        Supported operations: +, -, *, /, ** (power), % (modulo), ()

        Examples:
            "25 + 15"          → "25 + 15 = 40"
            "what is 10 * 5"   → "10 * 5 = 50"
            "100 / 4"          → "100 / 4 = 25"
            "2 ** 8"           → "2 ** 8 = 256"

        Args:
            text (str): Lowercased user input.

        Returns:
            str | None: Formatted math result, or None if not a math query.
        """
        # Regex: extract a substring containing only math-safe characters
        # This prevents code injection attacks by whitelisting characters
        math_pattern = re.search(r"[\d\s\.\+\-\*\/\%\(\)\^]+", text)

        if math_pattern:
            expression = math_pattern.group().strip()

            # Replace ^ with ** for Python's exponentiation operator
            expression = expression.replace("^", "**")

            # Only proceed if the expression has at least one digit AND one operator
            has_digits   = bool(re.search(r"\d", expression))
            has_operator = bool(re.search(r"[\+\-\*\/\%]", expression))

            if has_digits and has_operator:
                try:
                    result = eval(expression)  # Safely evaluate the math expression

                    # Display as integer if the result is a whole number (e.g., 40.0 → 40)
                    if isinstance(result, float) and result.is_integer():
                        result = int(result)

                    return (
                        f"🧮 Let me calculate that for you!\n\n"
                        f"   {expression.strip()} = {result}\n\n"
                        f"Math is fun! 😄 Ask me another one!"
                    )
                except ZeroDivisionError:
                    return "❌ Oops! You can't divide by zero — that's undefined in mathematics! 😅"
                except Exception:
                    pass  # Not a valid math expression, continue to other checks

        return None  # Not a math query

    # =========================================================================
    # PRIVATE METHOD: _get_date_response
    # =========================================================================
    def _get_date_response(self) -> str:
        """
        Get the current date and return it in a user-friendly format.

        Uses Python's datetime module to get the live system date.

        Returns:
            str: A formatted string containing today's date.

        Example output:
            "Today's date is: Saturday, 18 July 2026"
        """
        now = datetime.datetime.now()
        date_str = now.strftime("%A, %d %B %Y")   # e.g., Saturday, 18 July 2026
        return (
            f"📅 Today's date is:\n\n"
            f"   {date_str}\n\n"
            f"Hope you're having a great day! 😊"
        )

    # =========================================================================
    # PRIVATE METHOD: _get_time_response
    # =========================================================================
    def _get_time_response(self) -> str:
        """
        Get the current time and return it in a user-friendly format.

        Uses Python's datetime module to get the live system time.

        Returns:
            str: A formatted string containing the current time.

        Example output:
            "The current time is: 12:45:30 PM"
        """
        now = datetime.datetime.now()
        time_str = now.strftime("%I:%M:%S %p")    # e.g., 12:45:30 PM
        return (
            f"🕐 The current time is:\n\n"
            f"   {time_str}\n\n"
            f"Time flies when you're having fun! ⏰"
        )

    # =========================================================================
    # PRIVATE METHOD: _match_keywords
    # =========================================================================
    def _match_keywords(self, text: str) -> str | None:
        """
        Scan the user's text for known keywords in the RESPONSES dictionary.

        Iterates through all keys in RESPONSES and checks if that key
        appears as a substring in the user's input text.

        For example, if user types "tell me about python programming",
        the keyword "python" is found and its response is returned.

        Args:
            text (str): Lowercased user input.

        Returns:
            str | None: A matching response string, or None if no keyword found.
        """
        for keyword in RESPONSES:
            if keyword in text:
                response = get_response_for_key(keyword)
                # Only return if there's an actual response (not empty list)
                if response:
                    return response

        return None  # No keyword matched

    # =========================================================================
    # PUBLIC METHOD: get_greeting
    # =========================================================================
    def get_greeting(self) -> str:
        """
        Generate a personalized greeting message based on the time of day.

        This is called once when the application starts to welcome the user.
        It checks the current hour to decide between morning/afternoon/evening.

        Returns:
            str: A time-appropriate greeting message with feature overview.
        """
        now = datetime.datetime.now()
        hour = now.hour

        # Choose greeting and emoji based on hour of the day
        if 5 <= hour < 12:
            time_greeting = "Good Morning"
            emoji = "☀️"
        elif 12 <= hour < 17:
            time_greeting = "Good Afternoon"
            emoji = "🌤️"
        elif 17 <= hour < 21:
            time_greeting = "Good Evening"
            emoji = "🌆"
        else:
            time_greeting = "Good Night"
            emoji = "🌙"

        return (
            f"{emoji} {time_greeting}! I'm {self.bot_name}, your AI assistant.\n\n"
            f"Here's what I can help you with:\n"
            f"  💬 General conversation & greetings\n"
            f"  🐍 Python & AI concept explanations\n"
            f"  😄 Programming jokes\n"
            f"  💡 Motivational quotes\n"
            f"  🧮 Simple calculations (e.g., 25 + 15)\n"
            f"  📅 Current date & time\n"
            f"  🎓 BCA & study-related answers\n\n"
            f"Type 'help' to see all commands, or just start chatting! 🚀"
        )
