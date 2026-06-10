# athan

A command-line tool that shows Islamic prayer times for any city, right in your terminal. Built because I got tired of opening a browser just to check when Maghrib is.

## Usage

Install with uv:

```
uv add "git+https://github.com/ryan-kasem/athan-cli.git"
```

Show all 5 prayer times for today (defaults to San Diego):

```
athan
```

Show prayer times for a different city:

```
athan --location "New York"
athan --location "Karachi" --country PK
```

Show only the next upcoming prayer and how long until it:

```
athan --next
```

Change the calculation method (useful outside the US):

```
athan --method 3   # Muslim World League
athan --method 4   # Umm Al-Qura (Makkah)
```

Available methods:
- `2` — ISNA (default, good for North America)
- `3` — Muslim World League
- `4` — Umm Al-Qura, Makkah
- `5` — Egyptian General Authority
