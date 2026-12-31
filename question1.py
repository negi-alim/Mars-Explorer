from collections import deque
import copy

# جهت‌های مجاز برای حرکت (بالا، پایین، چپ، راست)
directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

def find_path(terrain):
    # بررسی معتبر بودن ورودی
    if len(terrain) != 5 or any(len(row) != 5 for row in terrain):
        return "⚠️ Grid must be 5x5."
    if any(cell not in (0, 1) for row in terrain for cell in row):
        return "⚠️ Grid can only contain 0 and 1."

    start = (0, 0)
    target = (4, 4)

    # .بررسی اینکه نقطه شروع و پایان قابل عبور باشند یعنی 0 باشند و 1 نباشند
    if terrain[start[0]][start[1]] != 0 or terrain[target[0]][target[1]] != 0:
        return "⚠️ Start or destination is blocked."

    # BFS برای یافتن کوتاه‌ترین مسیر
    queue = deque()
    queue.append((start, [start]))
    visited = set()
    visited.add(start)

    while queue:
        current, path = queue.popleft()
        if current == target:
            return mark_path(terrain, path)
        for dr, dc in directions:
            nr, nc = current[0] + dr, current[1] + dc
            next_pos = (nr, nc)
            if 0 <= nr < 5 and 0 <= nc < 5 and terrain[nr][nc] == 0 and next_pos not in visited:
                visited.add(next_pos)
                queue.append((next_pos, path + [next_pos]))
    return "🚫 No path found."

def mark_path(original_map, path):
    # کپی نقشه برای نمایش مسیر
    marked_map = copy.deepcopy(original_map)
    for r, c in path:
        marked_map[r][c] = '*'

    print("✅ Path found! Marked with *:")
    for row in marked_map:
        print(" ".join(str(cell) for cell in row))

    print(f"📏 Path length: {len(path)} steps")
    print("🧭 Path coordinates (row, col):")
    print(path)

    return path

# نمونه‌ای از ورودی (شما می‌توانید این را تغییر دهید)
mars_map = [
    [0, 0, 0, 0, 0],
    [0, 1, 0, 1, 0],
    [0, 0, 0, 1, 0],
    [1, 1, 0, 0, 0],
    [0, 0, 0, 1, 0]
]

# اجرای کاوش
result = find_path(mars_map)
if isinstance(result, str):  # پیام خطا یا متن
    print(result)
