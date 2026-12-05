"""Interactive CyberSecurity Terminal Quiz (Ports, OSI, Event IDs, OWASP, Tools)."""

import argparse
import random

QUESTIONS = [
    ("Which TCP port does SSH use by default?", "22"),
    ("Which TCP port does HTTPS use by default?", "443"),
    ("Which TCP port does SMB use on modern Windows?", "445"),
    ("Which OSI layer handles IP addressing and routing (number 1-7)?", "3"),
    ("Which OSI layer handles TCP and UDP (number 1-7)?", "4"),
    ("What Windows Event ID logs a failed logon attempt?", "4625"),
    ("What Windows Event ID indicates the Security audit log was cleared?", "1102"),
    ("Which Nmap flag enables OS detection?", "-O"),
    ("Which Nmap flag scans all 65,535 TCP ports?", "-p-"),
    ("Which password hashing algorithm is OWASP's top recommendation?", "Argon2id"),
]


def run_quiz(count: int) -> None:
    pool = random.sample(QUESTIONS, k=min(count, len(QUESTIONS)))
    score = 0
    print("=== CyberSecurity Quick Quiz ===\n")
    for i, (q, ans) in enumerate(pool, 1):
        user_ans = input(f"Q{i}. {q}\n> ").strip()
        if user_ans.lower() == ans.lower():
            print("  Correct!\n")
            score += 1
        else:
            print(f"  Incorrect. Answer: {ans}\n")
    print(f"Final Score: {score}/{len(pool)}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Interactive CyberSecurity Quiz CLI")
    parser.add_argument("-n", "--num", type=int, default=5, help="Number of questions")
    parser.add_argument("--check", action="store_true", help="Validate question bank and exit")
    args = parser.parse_args()

    if args.check:
        assert len(QUESTIONS) >= 10
        print(f"Quiz bank OK ({len(QUESTIONS)} questions loaded).")
        return
    run_quiz(args.num)


if __name__ == "__main__":
    main()
