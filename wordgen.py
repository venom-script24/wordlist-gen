import itertools
import sys
import time
from pathlib import Path


# ANSI Color Codes for Terminal Styling
class Colors:
    CYAN = "\033[96m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    MAGENTA = "\033[95m"
    RED = "\033[91m"
    BOLD = "\033[1m"
    DIM = "\033[2m"
    RESET = "\033[0m"


def print_banner():
    banner = f"""{Colors.CYAN}{Colors.BOLD}
╔══════════════════════════════════════════════════════════╗
║                                                          ║
║   █░█░█ █▀█ █▀█ █▀▄ █░░ █ █▀ ▀█▀   █▀▀ █▀▀ █▄░█          ║
║   ▀▄▀▄▀ █▄█ █▀▄ █▄▀ █▄▄ █ ▄█ ░█░   █▄█ ██▄ █░▀█          ║
║                                                          ║
║          {Colors.RESET}{Colors.DIM}Custom Security & Testing Data Builder{Colors.CYAN}{Colors.BOLD}          ║
╚══════════════════════════════════════════════════════════╝{Colors.RESET}
"""
    print(banner)


def print_section(title):
    print(f"\n{Colors.MAGENTA}{Colors.BOLD}┌──[ {title} ]{'─' * (48 - len(title))}┐{Colors.RESET}")


def styled_input(prompt_text):
    return input(f"  {Colors.CYAN}➤{Colors.RESET} {prompt_text:<36}: {Colors.YELLOW}").strip()


def loading_animation(message, duration=1.2):
    spinner = ["⠋", "⠙", "⠹", "⠸", "⠼", "⠴", "⠦", "⠧", "⠇", "⠏"]
    end_time = time.time() + duration
    i = 0
    while time.time() < end_time:
        sys.stdout.write(f"\r  {Colors.CYAN}{spinner[i % len(spinner)]}{Colors.RESET} {message}...")
        sys.stdout.flush()
        time.sleep(0.08)
        i += 1
    sys.stdout.write(f"\r  {Colors.GREEN}✔{Colors.RESET} {message} complete!   \n")


def get_user_details():
    print_section("TARGET & PERSONAL DETAILS")
    print(f"  {Colors.DIM}(Press Enter to skip any field){Colors.RESET}\n")

    fields = [
        ("First Name", "Enter first name"),
        ("Middle Name", "Enter middle name"),
        ("Last Name", "Enter last name"),
        ("DOB", "Enter DOB (DDMMYYYY)"),
        ("Phone", "Enter phone number"),
        ("Father Name", "Enter father name"),
        ("Mother Name", "Enter mother name"),
        ("Brother Name", "Enter brother name"),
        ("Sister Name", "Enter sister name"),
        ("Pet Name", "Enter pet name"),
        ("Special Characters", "Preferred special chars (e.g. @#!)"),
    ]

    details = {}
    for key, label in fields:
        details[key] = styled_input(label)
        print(Colors.RESET, end="")

    return details


def generate_test_data(details, limit=10000):
    special_chars = details.get("Special Characters") or "@#"
    words = [v for k, v in details.items() if v and k != "Special Characters"]

    # Add case variations for testing
    variations = set()
    for word in words:
        variations.add(word.lower())
        variations.add(word.upper())
        variations.add(word.capitalize())

    # Apply permitted special characters
    test_values = set()
    for word in variations:
        test_values.add(word)
        for char in special_chars:
            test_values.add(word + char)
            test_values.add(char + word)

    # Generate limited combinations of two values
    combinations = set()
    for first, second in itertools.permutations(test_values, 2):
        combinations.add(f"{first}_{second}")
        if len(combinations) >= limit:
            break

    return sorted(test_values | combinations)[:limit]


def save_wordlist(wordlist):
    print_section("EXPORT CONFIGURATION")
    filename = styled_input("Output filename (default: wordlist.txt)")
    print(Colors.RESET, end="")

    if not filename:
        filename = "wordlist.txt"
    if not filename.endswith(".txt"):
        filename += ".txt"

    output_path = Path(filename)

    loading_animation("Writing entries to disk", duration=0.8)

    with output_path.open("w", encoding="utf-8") as file:
        file.write("\n".join(wordlist))

    # Summary Box
    print(f"""
{Colors.GREEN}{Colors.BOLD}╔══════════════════════════════════════════════════════════╗
║                   GENERATION COMPLETE                    ║
╠══════════════════════════════════════════════════════════╣{Colors.RESET}
  {Colors.BOLD}Total Entries :{Colors.RESET} {Colors.CYAN}{len(wordlist)}{Colors.RESET}
  {Colors.BOLD}Saved File    :{Colors.RESET} {Colors.YELLOW}{output_path.resolve()}{Colors.RESET}
{Colors.GREEN}{Colors.BOLD}╚══════════════════════════════════════════════════════════╝{Colors.RESET}
""")


def main():
    print_banner()
    details = get_user_details()

    print_section("GENERATION SETTINGS")
    limit_input = styled_input("Maximum test entries (default: 1000)")
    print(Colors.RESET, end="")

    try:
        limit = int(limit_input) if limit_input else 1000
        if limit < 1:
            raise ValueError
    except ValueError:
        print(f"\n  {Colors.RED}✖ Error: Please enter a valid positive number.{Colors.RESET}")
        return

    print()
    loading_animation("Generating permutations & variations", duration=1.0)
    wordlist = generate_test_data(details, limit)

    save_wordlist(wordlist)


if __name__ == "__main__":
    main()