from typing import List, Tuple

def program2(n: int, W: int, heights: List[int], widths: List[int]) -> Tuple[int, int, List[int]]:
    platforms = []
    current_width = 0
    max_height = 0
    total_height = 0
    current_paintings_count = 0

    # Find the index of the painting with the smallest height
    min_height_index = heights.index(min(heights))

    # Start with the painting with the smallest height
    current_width += widths[min_height_index]
    max_height = heights[min_height_index]
    current_paintings_count += 1

    # Try to add paintings to the left and right of the smallest painting
    left = min_height_index - 1
    right = min_height_index + 1
    while left >= 0 or right < n:
        if left >= 0 and current_width + widths[left] <= W:
            current_width += widths[left]
            max_height = max(max_height, heights[left])
            current_paintings_count += 1
            left -= 1
        elif right < n and current_width + widths[right] <= W:
            current_width += widths[right]
            max_height = max(max_height, heights[right])
            current_paintings_count += 1
            right += 1
        else:
            platforms.append(current_paintings_count)
            total_height += max_height
            # Reset for new platform
            current_width = 0
            max_height = 0
            current_paintings_count = 0

            # Avoid missing out on remaining paintings
            if left >= 0:
                current_width += widths[left]
                max_height = heights[left]
                current_paintings_count += 1
                left -= 1
            elif right < n:
                current_width += widths[right]
                max_height = heights[right]
                current_paintings_count += 1
                right += 1

    if current_paintings_count > 0:
        platforms.append(current_paintings_count)
        total_height += max_height

    return len(platforms), total_height, platforms

if __name__ == '__main__':
    n, W = map(int, input().split())
    heights = list(map(int, input().split()))
    widths = list(map(int, input().split()))
    m, total_height, num_paintings = program2(n, W, heights, widths)
    print(m)
    print(total_height)
    for i in num_paintings:
        print(i)
