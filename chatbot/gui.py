# =============================================================================
# gui.py — Graphical User Interface for Python AI Chatbot
# =============================================================================
# This file builds the entire Tkinter-based GUI for the chatbot.
#
# Responsibilities:
#   ✅ Window setup, title, size, and centering
#   ✅ Header bar with bot name, avatar, online status badge
#   ✅ Scrollable chat display area (Text widget with tags)
#   ✅ Color-coded message bubbles (Blue = User, Dark = Bot)
#   ✅ Typing indicator animation ("Python AI Chatbot is typing...")
#   ✅ Input field with placeholder text
#   ✅ Send button and Clear Chat button with hover effects
#   ✅ Enter key binding for quick message sending
#   ✅ Threading to keep UI responsive during response processing
#
# Dependencies:
#   - tkinter        : Standard Python GUI library
#   - tkinter.font   : Custom font configuration
#   - threading      : Background response processing
#   - time           : Delay for typing simulation
#   - chatbot.py     : ChatbotEngine class for responses
# =============================================================================

import tkinter as tk
from tkinter import font as tkfont
import threading
import time
import datetime

from chatbot import ChatbotEngine


# =============================================================================
# COLOR PALETTE — Modern Deep Space Dark Theme
# =============================================================================
# Every color used in the UI is defined here as a constant.
# This makes it easy to update the theme by changing values in one place.
# =============================================================================
COLORS = {
    # ── Backgrounds ──────────────────────────────────────────────────────
    "bg_dark":        "#0D1117",   # Main window background (GitHub Dark style)
    "bg_sidebar":     "#161B22",   # Header & footer bar background
    "bg_chat":        "#0D1117",   # Chat text area background
    "bg_input":       "#21262D",   # Input field background
    "bg_user_bubble": "#1F6FEB",   # User message bubble (vivid blue)
    "bg_bot_bubble":  "#1C2128",   # Bot message bubble (dark card)

    # ── Text Colors ───────────────────────────────────────────────────────
    "text_primary":   "#E6EDF3",   # Main UI text (near-white)
    "text_secondary": "#8B949E",   # Subtle / muted text
    "text_user":      "#FFFFFF",   # Text inside user bubble
    "text_bot":       "#C9D1D9",   # Text inside bot bubble
    "header_text":    "#FFFFFF",   # Header title text

    # ── Accent Colors ─────────────────────────────────────────────────────
    "accent":         "#1F6FEB",   # Primary blue accent
    "accent_hover":   "#388BFD",   # Lighter blue on hover
    "danger":         "#F85149",   # Clear button / error (red)
    "danger_hover":   "#FF7B72",   # Lighter red on hover
    "bot_name_color": "#58A6FF",   # Bot name in chat (sky blue)
    "status_online":  "#3FB950",   # Green online indicator dot
    "timestamp":      "#6E7681",   # Message timestamp text
    "border":         "#30363D",   # Separator / border lines
}


# =============================================================================
# CLASS: ChatApp
# =============================================================================
class ChatApp:
    """
    Main GUI application class for Python AI Chatbot.

    This class builds all Tkinter widgets and connects the GUI
    to the ChatbotEngine. It manages:
      - Widget creation and layout
      - User interactions (button clicks, key presses)
      - Message display with color-coded styles
      - Typing animation using threading
    """

    def __init__(self, root: tk.Tk):
        """
        Constructor — sets up the window and all UI components.

        Args:
            root (tk.Tk): The main Tkinter window object passed from main.py.
        """
        self.root = root
        self.bot = ChatbotEngine()   # Create the chatbot logic engine
        self.is_typing = False        # Prevents multiple responses at once
        self.placeholder_active = True  # Tracks if placeholder text is showing

        # Build the interface step by step
        # NOTE: Order matters for Tkinter pack layout.
        # Bottom elements (input bar) must be packed BEFORE the expanding
        # chat area, so they reserve their space first.
        self._setup_window()     # 1. Configure window properties & fonts
        self._build_header()     # 2. Top header bar
        self._build_input_area() # 3. Bottom input bar  ← packed before chat area
        self._build_chat_area()  # 4. Scrollable chat display (fills remaining space)

        # Show the bot's greeting 500ms after window opens
        self.root.after(500, lambda: self._display_bot_message(self.bot.get_greeting()))

    # =========================================================================
    # WINDOW SETUP
    # =========================================================================
    def _setup_window(self):
        """
        Configure the main Tkinter window properties.

        Sets the title, size, background color, minimum size,
        and centers the window on the user's screen.
        Also pre-defines all fonts used throughout the UI.
        """
        self.root.title("Python AI Chatbot — BCA Final Year Project")
        self.root.geometry("860x700")
        self.root.minsize(620, 520)
        self.root.configure(bg=COLORS["bg_dark"])

        # ── Center the window on the screen ─────────────────────────────
        self.root.update_idletasks()
        screen_w = self.root.winfo_screenwidth()
        screen_h = self.root.winfo_screenheight()
        win_w, win_h = 860, 700
        x = (screen_w - win_w) // 2
        y = (screen_h - win_h) // 2
        self.root.geometry(f"{win_w}x{win_h}+{x}+{y}")

        # ── Define all fonts used in the UI ─────────────────────────────
        # Using Segoe UI — clean, modern font available on Windows
        self.font_title     = tkfont.Font(family="Segoe UI", size=17, weight="bold")
        self.font_subtitle  = tkfont.Font(family="Segoe UI", size=9)
        self.font_msg       = tkfont.Font(family="Segoe UI", size=11)
        self.font_sender    = tkfont.Font(family="Segoe UI", size=9, weight="bold")
        self.font_timestamp = tkfont.Font(family="Segoe UI", size=8)
        self.font_button    = tkfont.Font(family="Segoe UI", size=11, weight="bold")
        self.font_input     = tkfont.Font(family="Segoe UI", size=11)
        self.font_clear     = tkfont.Font(family="Segoe UI", size=10, weight="bold")
        self.font_badge     = tkfont.Font(family="Segoe UI", size=9, weight="bold")

    # =========================================================================
    # HEADER BAR
    # =========================================================================
    def _build_header(self):
        """
        Build the top header bar.

        Contains:
          - Robot emoji avatar (left)
          - Bot name "Python AI Chatbot" (center-left)
          - Online status indicator (green dot + text)
          - Version badge (right corner)
        """
        # ── Outer header frame ───────────────────────────────────────────
        header = tk.Frame(self.root, bg=COLORS["bg_sidebar"], pady=14)
        header.pack(fill=tk.X, side=tk.TOP)

        # ── Bottom border line ───────────────────────────────────────────
        border = tk.Frame(self.root, bg=COLORS["border"], height=1)
        border.pack(fill=tk.X)

        # ── LEFT SIDE: Avatar + Name + Status ────────────────────────────
        left_frame = tk.Frame(header, bg=COLORS["bg_sidebar"])
        left_frame.pack(side=tk.LEFT, padx=20)

        # Bot avatar emoji
        avatar = tk.Label(
            left_frame,
            text="🤖",
            font=tkfont.Font(size=30),
            bg=COLORS["bg_sidebar"],
            fg=COLORS["header_text"],
        )
        avatar.pack(side=tk.LEFT, padx=(0, 14))

        # Name and status stacked vertically
        name_col = tk.Frame(left_frame, bg=COLORS["bg_sidebar"])
        name_col.pack(side=tk.LEFT)

        # Bot name label
        tk.Label(
            name_col,
            text="Python AI Chatbot",
            font=self.font_title,
            bg=COLORS["bg_sidebar"],
            fg=COLORS["bot_name_color"],
        ).pack(anchor=tk.W)

        # Status row: green dot + text
        status_row = tk.Frame(name_col, bg=COLORS["bg_sidebar"])
        status_row.pack(anchor=tk.W)

        tk.Label(
            status_row,
            text="●",
            font=tkfont.Font(size=8),
            bg=COLORS["bg_sidebar"],
            fg=COLORS["status_online"],
        ).pack(side=tk.LEFT)

        tk.Label(
            status_row,
            text="  Online  •  AI Chatbot  •  Python + Tkinter",
            font=self.font_subtitle,
            bg=COLORS["bg_sidebar"],
            fg=COLORS["text_secondary"],
        ).pack(side=tk.LEFT)

        # ── RIGHT SIDE: Version Badge ─────────────────────────────────────
        right_frame = tk.Frame(header, bg=COLORS["bg_sidebar"])
        right_frame.pack(side=tk.RIGHT, padx=20)

        tk.Label(
            right_frame,
            text="  v1.0  BCA Project  ",
            font=self.font_badge,
            bg=COLORS["accent"],
            fg=COLORS["header_text"],
            padx=10,
            pady=4,
        ).pack()

    # =========================================================================
    # CHAT DISPLAY AREA
    # =========================================================================
    def _build_chat_area(self):
        """
        Build the scrollable chat display using a Tkinter Text widget.

        The Text widget is kept in DISABLED (read-only) state by default.
        We temporarily enable it to insert messages, then disable it again.

        Text tags are used to style different parts of the chat:
          - "user_sender"  : "You •  HH:MM AM/PM" label
          - "user_msg"     : Blue bubble, right-aligned
          - "bot_sender"   : "🤖 Python AI Chatbot • HH:MM" label
          - "bot_msg"      : Dark bubble, left-aligned
          - "timestamp"    : Small muted timestamp text
          - "typing"       : Italic "Python AI Chatbot is typing..." text
          - "spacer"       : Empty space between message groups
        """
        # Outer container frame
        chat_outer = tk.Frame(self.root, bg=COLORS["bg_chat"])
        chat_outer.pack(fill=tk.BOTH, expand=True)

        # Vertical scrollbar
        scrollbar = tk.Scrollbar(chat_outer)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        # Main chat Text widget
        self.chat_text = tk.Text(
            chat_outer,
            state=tk.DISABLED,          # Read-only by default
            wrap=tk.WORD,               # Wrap long lines at word boundaries
            bg=COLORS["bg_chat"],
            fg=COLORS["text_primary"],
            font=self.font_msg,
            padx=16,
            pady=10,
            bd=0,
            relief=tk.FLAT,
            cursor="arrow",             # Use arrow cursor (not I-beam)
            yscrollcommand=scrollbar.set,
            spacing1=2,                 # Padding above each line
            spacing3=6,                 # Padding below each line
        )
        self.chat_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.chat_text.yview)

        # ── Configure Text Tags (Message Styles) ─────────────────────────

        # User sender label — right-aligned, blue text
        self.chat_text.tag_configure(
            "user_sender",
            foreground=COLORS["accent"],
            font=self.font_sender,
            justify=tk.RIGHT,
        )
        # User message bubble — blue background, right-aligned with large left margin
        self.chat_text.tag_configure(
            "user_msg",
            foreground=COLORS["text_user"],
            background=COLORS["bg_user_bubble"],
            font=self.font_msg,
            justify=tk.RIGHT,
            lmargin1=220, lmargin2=220,   # Push text to the right
            rmargin=16,
            spacing1=5, spacing3=5,
        )
        # Bot sender label — left-aligned, sky blue
        self.chat_text.tag_configure(
            "bot_sender",
            foreground=COLORS["bot_name_color"],
            font=self.font_sender,
            justify=tk.LEFT,
        )
        # Bot message bubble — dark card background, left-aligned with large right margin
        self.chat_text.tag_configure(
            "bot_msg",
            foreground=COLORS["text_bot"],
            background=COLORS["bg_bot_bubble"],
            font=self.font_msg,
            justify=tk.LEFT,
            lmargin1=16, lmargin2=16,
            rmargin=220,                  # Push text to the left
            spacing1=5, spacing3=5,
        )
        # Spacer between message groups
        self.chat_text.tag_configure("spacer", spacing1=10, spacing3=2)
        # Typing indicator — italic, muted
        self.chat_text.tag_configure(
            "typing",
            foreground=COLORS["text_secondary"],
            font=tkfont.Font(family="Segoe UI", size=10, slant="italic"),
        )

    # =========================================================================
    # INPUT AREA
    # =========================================================================
    def _build_input_area(self):
        """
        Build the bottom input bar containing:
          - 🗑 Clear Chat button  (left)
          - Text entry field      (center, stretches to fill space)
          - Send ➤ button         (right)

        Also binds:
          - <Return> key   → send message
          - <FocusIn>      → remove placeholder text
          - <FocusOut>     → restore placeholder if empty
          - <Enter>/<Leave>→ hover effects on buttons
        """
        # ── Outer bar frame ───────────────────────────────────────────────
        # Pack with side=BOTTOM so it is always anchored at the window bottom.
        # This must be packed BEFORE the chat area (expand=True) is added.
        bar = tk.Frame(self.root, bg=COLORS["bg_sidebar"], pady=14)
        bar.pack(fill=tk.X, side=tk.BOTTOM)

        # ── Top separator line (between chat and input bar) ───────────────
        tk.Frame(self.root, bg=COLORS["border"], height=1).pack(
            fill=tk.X, side=tk.BOTTOM
        )

        inner = tk.Frame(bar, bg=COLORS["bg_sidebar"])
        inner.pack(fill=tk.X, padx=16)

        # ── Clear Chat Button ─────────────────────────────────────────────
        self.clear_btn = tk.Button(
            inner,
            text="🗑  Clear",
            font=self.font_clear,
            bg=COLORS["bg_input"],
            fg=COLORS["danger"],
            activebackground=COLORS["danger"],
            activeforeground="#FFFFFF",
            relief=tk.FLAT,
            bd=0,
            padx=14,
            pady=9,
            cursor="hand2",
            command=self._clear_chat,
        )
        self.clear_btn.pack(side=tk.LEFT, padx=(0, 12))
        self.clear_btn.bind("<Enter>", lambda e: self.clear_btn.config(
            bg=COLORS["danger"], fg="#FFFFFF"))
        self.clear_btn.bind("<Leave>", lambda e: self.clear_btn.config(
            bg=COLORS["bg_input"], fg=COLORS["danger"]))

        # ── Input Field with visible border frame ─────────────────────────
        # The outer frame acts as a colored border around the Entry widget
        input_border = tk.Frame(inner, bg=COLORS["accent"], padx=2, pady=2)
        input_border.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 12))

        self.input_entry = tk.Entry(
            input_border,
            font=self.font_input,
            bg=COLORS["bg_input"],
            fg=COLORS["text_secondary"],    # Starts grey (placeholder color)
            insertbackground=COLORS["accent"],  # Text cursor color
            relief=tk.FLAT,
            bd=0,
        )
        self.input_entry.pack(fill=tk.X, ipady=10, padx=10)

        # Insert placeholder text
        self.input_entry.insert(0, "Type a message and press Enter or Send...")

        # Bind events
        self.input_entry.bind("<Return>",   self._on_enter_pressed)
        self.input_entry.bind("<FocusIn>",  self._on_focus_in)
        self.input_entry.bind("<FocusOut>", self._on_focus_out)

        # Give focus to the input field immediately
        self.input_entry.focus()

        # ── Send Button ───────────────────────────────────────────────────
        self.send_btn = tk.Button(
            inner,
            text="Send  ➤",
            font=self.font_button,
            bg=COLORS["accent"],
            fg=COLORS["header_text"],
            activebackground=COLORS["accent_hover"],
            activeforeground=COLORS["header_text"],
            relief=tk.FLAT,
            bd=0,
            padx=22,
            pady=9,
            cursor="hand2",
            command=self._send_message,
        )
        self.send_btn.pack(side=tk.LEFT)
        self.send_btn.bind("<Enter>", lambda e: self.send_btn.config(bg=COLORS["accent_hover"]))
        self.send_btn.bind("<Leave>", lambda e: self.send_btn.config(bg=COLORS["accent"]))

    # =========================================================================
    # PLACEHOLDER LOGIC
    # =========================================================================
    def _on_focus_in(self, event):
        """Remove placeholder text when user clicks into the input field."""
        if self.placeholder_active:
            self.input_entry.delete(0, tk.END)
            self.input_entry.config(fg=COLORS["text_primary"])
            self.placeholder_active = False

    def _on_focus_out(self, event):
        """Restore placeholder text if the user leaves the field empty."""
        if not self.input_entry.get():
            self.input_entry.insert(0, "Type a message and press Enter or Send...")
            self.input_entry.config(fg=COLORS["text_secondary"])
            self.placeholder_active = True

    # =========================================================================
    # SEND MESSAGE FLOW
    # =========================================================================
    def _on_enter_pressed(self, event):
        """Called when user presses the Enter/Return key."""
        self._send_message()

    def _send_message(self):
        """
        Handle the send action (button click or Enter key).

        Flow:
          1. Read and validate the input text
          2. Clear the input field
          3. Display the user's message in chat
          4. Show the typing indicator
          5. Start a background thread to get bot response
        """
        # Prevent sending while bot is already responding
        if self.is_typing:
            return

        user_text = self.input_entry.get()

        # Ignore placeholder or empty input
        if self.placeholder_active or not user_text.strip():
            return

        # Clear the input field after reading
        self.input_entry.delete(0, tk.END)
        self.placeholder_active = False

        # Display the user's message in the chat area
        self._display_user_message(user_text)

        # Lock sending and show typing indicator
        self.is_typing = True
        self._show_typing_indicator()

        # Get bot response in a background thread (keeps UI responsive)
        threading.Thread(
            target=self._process_bot_response,
            args=(user_text,),
            daemon=True,     # Thread will auto-close when main window closes
        ).start()

    def _process_bot_response(self, user_text: str):
        """
        Run in a background thread to get the bot's response.

        Adds a short delay to simulate "thinking", then uses
        root.after() to safely update the Tkinter UI from the main thread.
        (Tkinter is NOT thread-safe — never update widgets from other threads!)

        Args:
            user_text (str): The message the user sent.
        """
        time.sleep(0.65)  # Simulate thinking delay

        # Get the chatbot's response
        response = self.bot.get_response(user_text)

        # Schedule UI updates back on the main thread
        self.root.after(0,   self._hide_typing_indicator)
        self.root.after(80,  lambda: self._display_bot_message(response))
        self.root.after(120, lambda: setattr(self, "is_typing", False))

    # =========================================================================
    # DISPLAY MESSAGES
    # =========================================================================
    def _display_user_message(self, message: str):
        """
        Insert a user message into the chat area (right side, blue bubble).

        Steps:
          1. Temporarily enable the Text widget for editing
          2. Insert a spacer, sender label, and message text
          3. Apply appropriate text tags for styling
          4. Disable the widget again (read-only)
          5. Auto-scroll to the bottom

        Args:
            message (str): The user's message text.
        """
        timestamp = datetime.datetime.now().strftime("%I:%M %p")

        self.chat_text.config(state=tk.NORMAL)  # Temporarily allow editing
        self.chat_text.insert(tk.END, "\n", "spacer")
        self.chat_text.insert(tk.END, f"  You  •  {timestamp}\n", "user_sender")
        self.chat_text.insert(tk.END, f"  {message}  \n", "user_msg")
        self.chat_text.config(state=tk.DISABLED)  # Lock back to read-only
        self.chat_text.see(tk.END)                 # Scroll to the latest message

    def _display_bot_message(self, message: str):
        """
        Insert a bot message into the chat area (left side, dark bubble).

        Args:
            message (str): The bot's response text (may contain newlines/emojis).
        """
        timestamp = datetime.datetime.now().strftime("%I:%M %p")

        self.chat_text.config(state=tk.NORMAL)
        self.chat_text.insert(tk.END, "\n", "spacer")
        self.chat_text.insert(tk.END, f"  🤖 Python AI Chatbot  •  {timestamp}\n", "bot_sender")
        self.chat_text.insert(tk.END, f"  {message}  \n", "bot_msg")
        self.chat_text.config(state=tk.DISABLED)
        self.chat_text.see(tk.END)

    # =========================================================================
    # TYPING INDICATOR
    # =========================================================================
    def _show_typing_indicator(self):
        """
        Show an italic "Python AI Chatbot is typing..." indicator in the chat.
        This is removed before the actual response appears.
        """
        self.chat_text.config(state=tk.NORMAL)
        self.chat_text.insert(tk.END, "\n  🤖 Python AI Chatbot is typing...\n", "typing")
        self.chat_text.config(state=tk.DISABLED)
        self.chat_text.see(tk.END)

    def _hide_typing_indicator(self):
        """
        Remove the typing indicator before showing the actual response.
        Deletes the last 2 lines which contain the typing message.
        """
        self.chat_text.config(state=tk.NORMAL)
        end = self.chat_text.index(tk.END)
        line_num = int(end.split(".")[0])
        if line_num > 2:
            self.chat_text.delete(f"{line_num - 2}.0", tk.END)
        self.chat_text.config(state=tk.DISABLED)

    # =========================================================================
    # CLEAR CHAT
    # =========================================================================
    def _clear_chat(self):
        """
        Clear all chat messages and reset the conversation.

        Deletes all text from the chat area, resets the bot's message
        counter, and shows a fresh "Chat cleared!" message.
        """
        self.chat_text.config(state=tk.NORMAL)
        self.chat_text.delete("1.0", tk.END)   # Delete everything
        self.chat_text.config(state=tk.DISABLED)

        # Reset bot session counter
        self.bot.message_count = 0

        # Show confirmation after a short delay
        self.root.after(200, lambda: self._display_bot_message(
            "💬 Chat cleared! Fresh start — how can I help you? 😊\n\n"
            "Type 'help' to see what I can do!"
        ))
