# Painting Platform Optimizer — Python

Two Python algorithms that solve an **optimal platform packing problem**: given N paintings with heights and widths, arrange them onto platforms of maximum width W to minimize the total height used (where each platform's height is determined by its tallest painting).

---

## Problem

You have N paintings with known heights and widths. You must place all paintings onto platforms, where:
- Each platform has a maximum width W
- Paintings are placed **in their given order** (Program 1) or with a **greedy rearrangement** (Program 2)
- A platform's height cost = the **maximum height** of any painting on it
- **Goal:** minimize total height across all platforms

---

## Algorithms

### Program 1 — Greedy Sequential (Left to Right)

Iterates paintings in order, filling each platform until the next painting would exceed width W, then starting a new platform.

**Time Complexity:** O(n)  
**Space Complexity:** O(n)

```python
for each painting:
    if adding it exceeds W:
        close current platform, start new one
    add painting to current platform
```

### Program 2 — Min-Height Anchor Greedy

Finds the painting with the **smallest height** and uses it as the anchor for the first platform. Then expands left and right from that anchor, greedily fitting paintings until the platform is full.

**Rationale:** Starting from the shortest painting minimizes the height cost of the first platform, deferring taller paintings to later platforms.

**Time Complexity:** O(n)  
**Space Complexity:** O(n)

---

## Input Format

```
<N> <W>
<height_1> <height_2> ... <height_N>
<width_1> <width_2> ... <width_N>
```

## Output Format

```
<number_of_platforms>
<total_height>
<paintings_on_platform_1>
<paintings_on_platform_2>
...
```

---

## Example

**Input:**
```
5 10
3 8 2 6 4
4 3 5 2 6
```

**Run Program 1:**
```bash
echo "5 10
3 8 2 6 4
4 3 5 2 6" | python program1.py
```

**Output:**
```
2
10
3
2
```
*(2 platforms: first holds paintings 1–3 (width=12? → 1–2), second holds rest)*

---

## Run

**Requirements:** Python 3.6+

```bash
# Program 1 — sequential greedy
python program1.py

# Program 2 — min-height anchor greedy
python program2.py
```

Both read from stdin.

---

## Project Structure

```
painting-platform-optimizer/
├── program1.py   # Sequential greedy algorithm
├── program2.py   # Min-height anchor greedy algorithm
├── pain.py       # Development scratch file
└── README.md
```

---

## Technologies

- Python 3.6+
- Type hints (`typing.List`, `typing.Tuple`)
- stdin/stdout I/O
