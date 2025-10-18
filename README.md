# System Status Dashboard

Welcome to the **System Status Dashboard**, the only dashboard that tells you about your system *and* insults your operating system logos with ASCII art!

## What is this?

Ever wanted to see your system stats, but also get a side of questionable logo art that lawyers would sue us for if they cared? This Python script is for you.

- **Windows users:** Enjoy a blocky logo that's definitely not the Microsoft one.
- **Linux users:** Behold the mighty penguin, or at least, what we think a penguin looks like in ASCII.
- **Mac users:** Sorry, we love you, but we couldn't figure out how to draw an apple with keyboard symbols. Maybe next update?

## Features

- Shows your CPU usage (so you know whether Chrome is eating all your RAM).
- Shows your memory usage (see above).
- Gives you the OS name and version (in case you've forgotten).
- Displays a logo that is only "inspired" by your OS. For legal reasons, it’s not affiliated with anyone.

## How to run

```bash
python dashboard.py
```

If it crashes, blame your operating system. Or just install the dependencies:

```bash
pip install psutil
```

## Example Output

```
     ===========================
     Note: Logos are for illustration only 
     and not affiliated with Windows or Linux.

    ===========================
    ===========================
       SYSTEM STATUS DASHBOARD
    ===========================
                                               ██████   ██████
OS:        Windows                             ██████   ██████
Version:   10.0.19045                          ██████   ██████
CPU usage: 12%                                 
Memory:    42%                                 ██████   ██████
Edition:   Professional                        ██████   ██████
                                               ██████   ██████
===========================
```

## Why does it look like this?

Because we're programmers, not artists.

## FAQ

**Q:** Is this dashboard useful?
**A:** Define "useful".

**Q:** Is the logo accurate?
**A:** About as accurate as a weather forecast from 1998.

**Q:** Will my computer explode if I run this?
**A:** Only if your CPU usage hits 100% and you chant "sudo" three times.

---

Enjoy, and remember: ASCII art is forever. Your system stats? Not so much.