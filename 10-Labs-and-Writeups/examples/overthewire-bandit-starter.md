# OverTheWire Bandit (Levels 0 → 3) — Starter Writeup

- **Platform**: OverTheWire (`overthewire.org/wargames/bandit/`)
- **Difficulty**: Beginner
- **OS**: Linux

## Level 0 → 1
- **Goal**: Connect via SSH on port `2220` as `bandit0` and read `readme`.
  ```bash
  ssh bandit0@bandit.labs.overthewire.org -p 2220
  ls -la && cat readme
  ```

## Level 1 → 2
- **Goal**: Read a file named `-` (dashed filename).
  ```bash
  cat ./-
  ```
- **Takeaway**: Prefixing `./` prevents the shell from interpreting `-` as a command flag.

## Level 2 → 3
- **Goal**: Read a file with spaces in its name (`--spaces in this filename--`).
  ```bash
  cat -- "--spaces in this filename--"
  ```
- **Takeaway**: `--` signals end of options; quotes preserve spaces.
