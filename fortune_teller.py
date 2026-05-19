#!/usr/bin/env python3
"""
🔮 Terminal Fortune Teller
A mystical CLI tool that peers into your future (or just makes stuff up).
"""

import json
import random
import time
import sys
import os
import argparse
from datetime import datetime


# ─── ANSI Colors ────────────────────────────────────────────────────────────
class Colors:
    PURPLE    = "\033[95m"
    CYAN      = "\033[96m"
    YELLOW    = "\033[93m"
    GREEN     = "\033[92m"
    RED       = "\033[91m"
    BOLD      = "\033[1m"
    DIM       = "\033[2m"
    RESET     = "\033[0m"
    MAGENTA   = "\033[35m"
    BLUE      = "\033[34m"


# ─── Helpers ─────────────────────────────────────────────────────────────────
def slow_print(text, delay=0.03, color=""):
    """Print text one character at a time for dramatic effect."""
    reset = Colors.RESET if color else ""
    print(color, end="", flush=True)
    for char in text:
        print(char, end="", flush=True)
        time.sleep(delay)
    print(reset)


def thinking_animation(message="The spirits are thinking", duration=2):
    """Display a loading animation."""
    frames = ["🔮 .", "🔮 ..", "🔮 ...", "🔮 ...."]
    end_time = time.time() + duration
    i = 0
    while time.time() < end_time:
        frame = f"\r{Colors.PURPLE}{message}{frames[i % len(frames)]}{Colors.RESET}"
        print(frame, end="", flush=True)
        time.sleep(0.3)
        i += 1
    print("\r" + " " * 50 + "\r", end="")  # Clear the line


def draw_crystal_ball():
    """ASCII art crystal ball."""
    ball = f"""
{Colors.PURPLE}
        ___..--''''--..___
    .-''               `'-.
   /    .-'````````'-.    \\
  /   .'               '.  \\
 /  .'   {Colors.CYAN}* . * . * .{Colors.PURPLE}   '.  \\
|  /   {Colors.CYAN}* . * . * . *{Colors.PURPLE}   \\ |
| |   {Colors.CYAN}. * . * . * . .{Colors.PURPLE}   ||
| |   {Colors.CYAN}* . * . * . * .{Colors.PURPLE}   ||
 \\ \\   {Colors.CYAN}. * . * . * .{Colors.PURPLE}   / /
  \\  '.               .'  /
   \\   '-.._______.-'   /
    '-.___           ___.-'
          '''-----'''
         [___________]
{Colors.RESET}"""
    print(ball)


def get_zodiac_sign(month, day):
    """Return zodiac sign based on birthday."""
    signs = [
        ((1, 20), (2, 18), "Aquarius ♒"),
        ((2, 19), (3, 20), "Pisces ♓"),
        ((3, 21), (4, 19), "Aries ♈"),
        ((4, 20), (5, 20), "Taurus ♉"),
        ((5, 21), (6, 20), "Gemini ♊"),
        ((6, 21), (7, 22), "Cancer ♋"),
        ((7, 23), (8, 22), "Leo ♌"),
        ((8, 23), (9, 22), "Virgo ♍"),
        ((9, 23), (10, 22), "Libra ♎"),
        ((10, 23), (11, 21), "Scorpio ♏"),
        ((11, 22), (12, 21), "Sagittarius ♐"),
        ((12, 22), (1, 19), "Capricorn ♑"),
    ]
    for start, end, sign in signs:
        if (month == start[0] and day >= start[1]) or \
           (month == end[0] and day <= end[1]):
            return sign
    return "Capricorn ♑"


def load_fortunes():
    """Load fortunes from JSON file or use defaults."""
    fortune_file = os.path.join(os.path.dirname(__file__), "fortunes.json")
    try:
        with open(fortune_file, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return get_default_fortunes()


def get_default_fortunes():
    """Fallback fortunes if JSON file is missing."""
    return {
        "wisdom": [
            "The best time to start was yesterday. The second best time is after more coffee.",
            "You are one decision away from a completely different life. Choose wisely (or randomly, like you usually do).",
        ],
        "roasts": [
            "The stars say you're doing great. The stars are clearly not paying attention.",
            "Your potential is limitless. Unfortunately, so is your ability to procrastinate.",
        ],
        "lucky": [
            "Your lucky number is 404 — not found, just like your motivation.",
            "Lucky color: The color of your screen at 2AM. You know the one.",
        ],
        "warnings": [
            "Beware of anyone who says 'it's just a quick fix' in a pull request.",
            "The universe warns: Do NOT read the comments section today.",
        ],
        "advice": [
            "Drink water. Touch grass. Close 47 of your browser tabs.",
            "The ancient spirits advise: commit your code before switching branches.",
        ],
    }


# ─── Fortune Modes ───────────────────────────────────────────────────────────
def daily_fortune(name, fortunes):
    """Generate a daily fortune seeded by name + date (consistent per day)."""
    today = datetime.now().strftime("%Y-%m-%d")
    seed = sum(ord(c) for c in name + today)
    random.seed(seed)

    category = random.choice(list(fortunes.keys()))
    fortune = random.choice(fortunes[category])

    random.seed()  # Reset seed
    return category, fortune


def full_reading(name, fortunes):
    """Give a full mystical reading across all categories."""
    print(f"\n{Colors.BOLD}{Colors.YELLOW}✨ Full Mystical Reading for {name} ✨{Colors.RESET}\n")
    for category, messages in fortunes.items():
        fortune = random.choice(messages)
        label = category.upper().replace("_", " ")
        print(f"  {Colors.CYAN}[{label}]{Colors.RESET}")
        slow_print(f"  → {fortune}\n", delay=0.02, color=Colors.YELLOW)
        time.sleep(0.3)


def lucky_numbers(name):
    """Generate personalized lucky numbers."""
    seed = sum(ord(c) for c in name)
    random.seed(seed)
    numbers = random.sample(range(1, 100), 6)
    random.seed()
    return sorted(numbers)


def compatibility_check(name1, name2):
    """Check compatibility between two names."""
    score = (sum(ord(c) for c in name1.lower()) +
             sum(ord(c) for c in name2.lower())) % 101

    if score >= 80:
        verdict = "💖 A match made in the cosmos!"
        color = Colors.GREEN
    elif score >= 60:
        verdict = "😊 Pretty solid — the stars approve."
        color = Colors.CYAN
    elif score >= 40:
        verdict = "🤔 Could work... with a lot of effort."
        color = Colors.YELLOW
    else:
        verdict = "💀 The spirits weep. Just kidding. Maybe."
        color = Colors.RED

    return score, verdict, color


def magic_8ball(question):
    """Classic magic 8-ball responses."""
    responses = [
        ("It is certain.", Colors.GREEN),
        ("Without a doubt.", Colors.GREEN),
        ("Yes, definitely!", Colors.GREEN),
        ("Most likely.", Colors.GREEN),
        ("Signs point to yes.", Colors.GREEN),
        ("Reply hazy, try again.", Colors.YELLOW),
        ("Ask again later.", Colors.YELLOW),
        ("Cannot predict now.", Colors.YELLOW),
        ("Don't count on it.", Colors.RED),
        ("My sources say no.", Colors.RED),
        ("Very doubtful.", Colors.RED),
        ("Outlook not so good.", Colors.RED),
        ("The spirits are laughing. That's not a good sign.", Colors.RED),
        ("Only if Mercury isn't in retrograde (it always is).", Colors.YELLOW),
        ("The crystal ball is buffering... please wait.", Colors.CYAN),
    ]
    return random.choice(responses)


# ─── Main UI ─────────────────────────────────────────────────────────────────
def print_header():
    """Print the app header."""
    os.system("cls" if os.name == "nt" else "clear")
    print(f"{Colors.PURPLE}{Colors.BOLD}")
    print("  ╔══════════════════════════════════════════╗")
    print("  ║       🔮  TERMINAL FORTUNE TELLER  🔮      ║")
    print("  ║      Peer into the mists of destiny...   ║")
    print("  ╚══════════════════════════════════════════╝")
    print(f"{Colors.RESET}")


def print_menu():
    """Print the interactive menu."""
    options = [
        ("1", "🌟", "Daily Fortune"),
        ("2", "📖", "Full Reading"),
        ("3", "🎱", "Magic 8-Ball"),
        ("4", "🔢", "Lucky Numbers"),
        ("5", "💕", "Compatibility Check"),
        ("6", "♈", "Zodiac Insight"),
        ("7", "🚪", "Exit"),
    ]
    print(f"\n{Colors.CYAN}  Choose your destiny:{Colors.RESET}\n")
    for key, icon, label in options:
        print(f"  {Colors.YELLOW}[{key}]{Colors.RESET} {icon}  {label}")
    print()


def run_interactive(name, fortunes):
    """Run the interactive menu loop."""
    while True:
        print_header()
        draw_crystal_ball()
        print(f"  {Colors.MAGENTA}Welcome, {Colors.BOLD}{name}{Colors.RESET}"
              f"{Colors.MAGENTA}. The spirits await...{Colors.RESET}")
        print_menu()

        choice = input(f"  {Colors.CYAN}Your choice: {Colors.RESET}").strip()

        print()

        # ── Daily Fortune ──────────────────────────────────────────────────
        if choice == "1":
            thinking_animation("Consulting the ancient scrolls", 2)
            category, fortune = daily_fortune(name, fortunes)
            print(f"\n  {Colors.YELLOW}✨ Your Fortune for Today ✨{Colors.RESET}")
            print(f"  {Colors.DIM}[{category.upper()}]{Colors.RESET}")
            print()
            slow_print(f"  \"{fortune}\"", delay=0.04, color=Colors.PURPLE)

        # ── Full Reading ───────────────────────────────────────────────────
        elif choice == "2":
            thinking_animation("Summoning all cosmic energies", 3)
            full_reading(name, fortunes)

        # ── Magic 8-Ball ───────────────────────────────────────────────────
        elif choice == "3":
            question = input(f"  {Colors.CYAN}Ask the spirits a yes/no question:\n  > {Colors.RESET}")
            if question.strip():
                thinking_animation("The orb swirls with ancient wisdom", 2)
                answer, color = magic_8ball(question)
                print(f"\n  {Colors.YELLOW}🎱 The Magic 8-Ball says:{Colors.RESET}")
                slow_print(f"\n  \"{answer}\"", delay=0.05, color=color)
            else:
                print(f"  {Colors.RED}The spirits cannot answer the void.{Colors.RESET}")

        # ── Lucky Numbers ──────────────────────────────────────────────────
        elif choice == "4":
            thinking_animation("Calculating your cosmic numerology", 2)
            numbers = lucky_numbers(name)
            print(f"\n  {Colors.YELLOW}🔢 Your Lucky Numbers:{Colors.RESET}")
            display = "  →  " + "  ·  ".join(
                f"{Colors.GREEN}{Colors.BOLD}{n:02d}{Colors.RESET}" for n in numbers
            )
            print(display)
            print(f"\n  {Colors.DIM}(Use these for good luck. Results may vary. Not financial advice.){Colors.RESET}")

        # ── Compatibility ──────────────────────────────────────────────────
        elif choice == "5":
            other = input(f"  {Colors.CYAN}Enter the other person's name: {Colors.RESET}").strip()
            if other:
                thinking_animation("Analyzing cosmic chemistry", 2)
                score, verdict, color = compatibility_check(name, other)
                print(f"\n  {Colors.YELLOW}💕 Compatibility: {name} + {other}{Colors.RESET}")
                print(f"\n  Cosmic Score: ", end="")
                bar = "█" * (score // 5) + "░" * (20 - score // 5)
                print(f"{color}{bar} {score}%{Colors.RESET}")
                slow_print(f"\n  {verdict}", delay=0.05, color=color)
            else:
                print(f"  {Colors.RED}You must name someone for the spirits to judge.{Colors.RESET}")

        # ── Zodiac ─────────────────────────────────────────────────────────
        elif choice == "6":
            try:
                birthday = input(f"  {Colors.CYAN}Enter your birthday (MM/DD): {Colors.RESET}").strip()
                month, day = map(int, birthday.split("/"))
                sign = get_zodiac_sign(month, day)
                thinking_animation("Consulting the celestial charts", 2)
                print(f"\n  {Colors.YELLOW}✨ Your Zodiac Sign:{Colors.RESET}")
                slow_print(f"\n  You are a {Colors.BOLD}{sign}{Colors.RESET}", color=Colors.PURPLE)
                print(f"\n  {Colors.DIM}(The stars have spoken. Arguing is futile.){Colors.RESET}")
            except (ValueError, AttributeError):
                print(f"  {Colors.RED}The spirits couldn't parse that date. Try MM/DD format.{Colors.RESET}")

        # ── Exit ───────────────────────────────────────────────────────────
        elif choice == "7":
            slow_print(
                f"\n  The crystal ball dims... May your bugs be few and your coffee strong. Farewell, {name}.\n",
                delay=0.03,
                color=Colors.PURPLE
            )
            sys.exit(0)

        else:
            print(f"  {Colors.RED}The spirits don't recognize that choice. Try again.{Colors.RESET}")

        input(f"\n  {Colors.DIM}[Press Enter to return to the mystic realm...]{Colors.RESET}")


# ─── Entry Point ─────────────────────────────────────────────────────────────
def main():
    parser = argparse.ArgumentParser(
        description="🔮 Terminal Fortune Teller — Mystical wisdom at your fingertips",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python fortune_teller.py
  python fortune_teller.py --name "Alice"
  python fortune_teller.py --quick
        """
    )
    parser.add_argument("--name", type=str, help="Your name (skip the prompt)")
    parser.add_argument("--quick", action="store_true", help="Get a single fortune and exit")
    args = parser.parse_args()

    fortunes = load_fortunes()

    # Get name
    if args.name:
        name = args.name
    else:
        print_header()
        draw_crystal_ball()
        name = input(f"  {Colors.CYAN}The spirits require your name, seeker: {Colors.RESET}").strip()
        if not name:
            name = "Mysterious Stranger"

    # Quick mode — just print one fortune and exit
    if args.quick:
        category, fortune = daily_fortune(name, fortunes)
        print(f"\n{Colors.PURPLE}🔮 {fortune}{Colors.RESET}\n")
        sys.exit(0)

    run_interactive(name, fortunes)


if __name__ == "__main__":
    main()