from typing import List, Tuple

def program1(n: int, W: int, heights: List[int], widths: List[int]) -> Tuple[int, int, List[int]]:
    """
    Solution to Program 1
    Parameters:
    n (int): number of paintings
    W (int): maximum width of the platform
    heights (List[int]): list of heights of the paintings
    widths (List[int]): list of widths of the paintings

    Returns:
    int: number of platforms used
    int: total height across all platforms
    List[int]: number of paintings on each platform
    """

    platforms = []
    current_width = 0
    max_height = 0
    current_paintings = 0
    total_height = 0

    # Iterate over each painting
    for i in range(n):
        # If adding the current painting exceeds platform width, complete the current platform
        if current_width + widths[i] > W:
            total_height += max_height
            platforms.append(current_paintings)

            # Reset variables for the next platform
            current_width = 0
            max_height = 0
            current_paintings = 0

        # Add the current painting to the platform
        current_width += widths[i]
        max_height = max(max_height, heights[i])
        current_paintings += 1

    # Add the last platform if there are remaining paintings
    if current_paintings > 0:
        total_height += max_height
        platforms.append(current_paintings)


    m = len(platforms)
    return m, total_height, platforms


if __name__ == '__main__':

    n, W = map(int, input().split())
    heights = list(map(int, input().split()))
    widths = list(map(int, input().split()))  
    m, total_height, num_paintings = program1(n, W, heights, widths)
    print(m)
    print(total_height)
    for i in num_paintings:
        print(i)
