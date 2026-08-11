<div align="center">

<img src="logo.png" alt="Zodiac Finder Logo" width="120" />

# ♈ Zodiac Finder
**A simple CLI script that determines your zodiac sign from your birth month and day — accepting the month as a number, full name, or abbreviation.**

[![Python](https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![CLI](https://img.shields.io/badge/Interface-CLI-4B5563)](#)
[![Logic](https://img.shields.io/badge/Type-Conditional%20Logic-9333EA)](#)

</div>

---

## What is Zodiac Finder?

Zodiac Finder is a small **command-line script** that asks for your birth date and prints your **Western zodiac sign**. It's a practical exercise in conditional logic and flexible user-input handling in Python.

- Accepts the month as a **number** (`1`–`12`), a **full name** (`january`), or a common **abbreviation** (`jan`).
- Accepts the day as an integer and checks it against the correct date range for each sign.
- Covers all **12 zodiac signs**, including the date ranges that span across two months (e.g., Capricorn spans December → January).

---

## How It Works

| Step | Detail |
|---|---|
| ✍️ **1. Read input** | Prompts for the month (flexible format) and the day (integer), normalizing the month to lowercase |
| 📅 **2. Match date range** | A chain of `if` / `elif` conditions checks the day against the correct range for each month/sign combination |
| ♊ **3. Print result** | Prints the matching zodiac sign, or an "Invalid input" message if nothing matches |

---

## Zodiac Date Ranges

| Sign | Date Range |
|---|---|
| ♑ Capricorn | Dec 22 – Jan 19 |
| ♒ Aquarius | Jan 20 – Feb 18 |
| ♓ Pisces | Feb 19 – Mar 20 |
| ♈ Aries | Mar 21 – Apr 19 |
| ♉ Taurus | Apr 20 – May 20 |
| ♊ Gemini | May 21 – Jun 20 |
| ♋ Cancer | Jun 21 – Jul 22 |
| ♌ Leo | Jul 23 – Aug 22 |
| ♍ Virgo | Aug 23 – Sep 22 |
| ♎ Libra | Sep 23 – Oct 22 |
| ♏ Scorpio | Oct 23 – Nov 21 |
| ♐ Sagittarius | Nov 22 – Dec 21 |

---

## Example Session

```
You Can Write Month's Number Or Full Name Or abbreviation Such As 'jan'
Write The Month :July
Enter The Day :15
Your Zodiac Sign is => Cancer
```

```
Write The Month :11
Enter The Day :30
Your Zodiac Sign is => Sagittarius
```

---

## Project Structure

```
.
├── zodiac_finder.py     # Main script (month/day input + zodiac sign logic)
└── README.md
```

---

## Requirements

- **Python 3**
- No external dependencies — pure standard library

---

## Setup & Usage

### 1. Clone the repository

```bash
git clone <this-repo-url>
cd <repo-name>
```

### 2. Run the script

```bash
python zodiac_finder.py
```

### 3. Follow the prompts

Enter the month (number, full name, or abbreviation like `jan`), then the day of the month. The script prints your zodiac sign.

---

## Known Limitations

- **Only some months support full-name matching** — a few branches only check the number or abbreviation (e.g., May only matches `"5"` or `"may"`, not a `"may"` abbreviation conflict, but months like May don't have a separate abbreviation since the full name and abbreviation are the same).
- **No input validation on the day** — entering a day like `35` or a negative number isn't rejected before the range checks; it will just fall through to `"Invalid input"`.
- **`int(input(...))` will crash on non-numeric input** — entering text for the day (e.g., `"fifteen"`) raises a `ValueError` instead of showing a friendly error message.
- **Long `if`/`elif` chain** — the logic works but could be simplified with a lookup table of `(month, day_range) → sign` for easier maintenance.

---

## Key Takeaways

- Practical use of chained `if` / `elif` conditions with `range()` to model real-world date logic.
- Handling multiple valid input formats (number, full name, abbreviation) for the same field.
- A good candidate for refactoring into a **dictionary-based lookup** or a **list of `(sign, start_date, end_date)` tuples** for cleaner, more maintainable code.

---

## License

This project is for educational purposes, built as a practice exercise in Python conditional logic and user input handling.

---

<div align="center">
<sub>Zodiac Finder · built with Python</sub>
</div>
