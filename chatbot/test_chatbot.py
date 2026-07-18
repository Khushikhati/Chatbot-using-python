import sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
sys.path.insert(0, r'C:\Users\khati\Downloads\chatbot')

from responses import get_random_joke, get_random_quote, get_fallback, RESPONSES
from chatbot import ChatbotEngine

bot = ChatbotEngine()

tests = [
    ('hello',                  'Greeting'),
    ('hi there',               'Hi greeting'),
    ('good morning',           'Good morning'),
    ('what is python',         'Python question'),
    ('tell me about AI',       'AI question'),
    ('what is machine learning','ML question'),
    ('tell me a joke',         'Joke request'),
    ('motivate me',            'Motivation'),
    ('give me a quote',        'Quote request'),
    ('25 + 15',                'Math: addition'),
    ('100 / 4',                'Math: division'),
    ('2 ** 8',                 'Math: power'),
    ('what is the time',       'Time query'),
    ('what is today date',     'Date query'),
    ('how are you',            'How are you'),
    ('thank you',              'Thank you'),
    ('what can you do',        'Capabilities'),
    ('help',                   'Help command'),
    ('bye',                    'Goodbye'),
    ('xyzqwertyunknown',       'Fallback response'),
]

print('=== Python AI Chatbot — Full Test Suite ===\n')
passed = 0
failed = 0
for user_input, label in tests:
    response = bot.get_response(user_input)
    ok = bool(response and len(response.strip()) > 0)
    status = 'PASS' if ok else 'FAIL'
    if ok:
        passed += 1
    else:
        failed += 1
    safe = response.encode('ascii', errors='replace').decode('ascii')
    short = (safe[:55] + '...') if len(safe) > 55 else safe
    print(f'[{status}] {label:25s} | "{user_input}" -> {short}')

print(f'\n=== Results: {passed} PASSED, {failed} FAILED ===')

# Test greeting
print('\n=== Greeting Test ===')
greeting = bot.get_greeting()
safe_g = greeting.encode('ascii', errors='replace').decode('ascii')
print('Greeting (first 80 chars):', safe_g[:80] + '...')

# Test edge cases
print('\n=== Edge Case Tests ===')
empty = bot.get_response('')
print(f'Empty input: {empty.encode("ascii", errors="replace").decode("ascii")}')
div_zero = bot.get_response('10 / 0')
print(f'Division by zero: {div_zero.encode("ascii", errors="replace").decode("ascii")}')

print('\nAll done!')
