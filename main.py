
from getpass import getpass
from analyzer import analyze_password

GREEN = "\033[92m"
RED = "\033[91m"
YELLOW = "\033[93m"
CYAN = "\033[96m"
GRAY = "\033[90m"
RESET = "\033[0m"

VERSION = "1.0.0"


def show_banner():
    print(GREEN + "=" * 52)
    print("       PYDADGU SECURITY TOOLS")
    print("       PASSWORD STRENGTH ANALYZER")
    print("=" * 52 + RESET)
    print(GRAY + f"Version: {VERSION} | Local Analysis" + RESET)


def show_results(score, strength, suggestions):
    colors = {
        "WEAK": RED,
        "MEDIUM": YELLOW,
        "STRONG": CYAN,
        "VERY STRONG": GREEN
    }

    color = colors.get(strength, RESET)

    filled = score // 5
    bar = "#" * filled + "-" * (20 - filled)

    print("\n" + CYAN + "=" * 52)
    print("                 ANALYSIS REPORT")
    print("=" * 52 + RESET)

    print(f"\nSecurity Score : {color}{score}/100{RESET}")
    print(f"Strength       : {color}{strength}{RESET}")
    print(f"Progress       : {color}[{bar}]{RESET}")

    if suggestions:
        print(YELLOW + "\n[!] Recommendations:" + RESET)

        for suggestion in suggestions:
            print(f"    - {suggestion}")
    else:
        print(GREEN + "\n[+] No issues detected by current checks." + RESET)

    print(GRAY + "\n[+] Analysis completed locally.")
    print("[+] No password data saved or transmitted." + RESET)


def main():
    show_banner()

    while True:
        password = getpass("\n[>] Enter password: ")

        if not password:
            print(RED + "[!] Password cannot be empty." + RESET)
            continue

        score, strength, suggestions = analyze_password(password)
        del password

        show_results(score, strength, suggestions)

        again = input("\n[?] Analyze another password? (y/n): ")

        if again.strip().lower() != "y":
            print(GREEN + "\n[+] Session terminated." + RESET)
            break


if __name__ == "__main__":
    main()
