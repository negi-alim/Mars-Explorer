import random 
import copy

# پارامترهای اصلی
GROUP_SIZE = 10
REPEAT_TIMES = 20
MEMBER_SIZE = 10
PANEL_COUNT = 5

# تابع تناسب: مجموع نور دریافت‌شده در جاهایی که پنل داریم
def fitness(member, sunlight_list):
    total = 0
    for i in range(len(member)):
        if member[i] == 1:
            total += sunlight_list[i]
    return total


# انتخاب: از ۳ عضو تصادفی، بهترین رو برمی‌داریم
def selection(group, sunlight_list):
    options = random.sample(group, 3)
    options.sort(key=lambda x: fitness(x, sunlight_list), reverse=True)
    return copy.deepcopy(options[0])

# تقاطع دو نقطه‌ای، حفظ ۵ عدد 1
def crossover(member1, member2):
    points = sorted(random.sample(range(MEMBER_SIZE), 2))
    p1, p2 = points[0], points[1]
    
    new_member = member1[:p1] + member2[p1:p2] + member1[p2:]

    while sum(new_member) > PANEL_COUNT:
        idx = random.choice([i for i in range(MEMBER_SIZE) if new_member[i] == 1])
        new_member[idx] = 0
    while sum(new_member) < PANEL_COUNT:
        idx = random.choice([i for i in range(MEMBER_SIZE) if new_member[i] == 0])
        new_member[idx] = 1
    return new_member

# جهش: تعویض یک 1 و یک 0 برای حفظ ۵ عدد 1
def mutation(member):
    ones = [i for i, val in enumerate(member) if val == 1]
    zeros = [i for i, val in enumerate(member) if val == 0]
    if ones and zeros:
        i1 = random.choice(ones)
        i0 = random.choice(zeros)
        member[i1], member[i0] = 0, 1
    return member

# ساخت گروه اولیه از عضوهایی که دقیقاً ۵ پنل دارن
def make_initial_group():
    group = []
    while len(group) < GROUP_SIZE:
        member = [0] * MEMBER_SIZE
        panel_positions = random.sample(range(MEMBER_SIZE), PANEL_COUNT)
        for pos in panel_positions:
            member[pos] = 1
        group.append(member)
    return group

# اجرای الگوریتم
def optimize_panels(sunlight_list):
    if len(sunlight_list) != MEMBER_SIZE or any(not (0 <= val <= 10) for val in sunlight_list):
        return "⚠️ Input must be a list of 10 values between 0 and 10."

    group = make_initial_group()

    for _ in range(REPEAT_TIMES):
        new_group = []
        for _ in range(GROUP_SIZE):
            parent1 = selection(group, sunlight_list)
            parent2 = selection(group, sunlight_list)
            child = crossover(parent1, parent2)
            child = mutation(child)
            new_group.append(child)
        group = new_group

    best_member = max(group, key=lambda x: fitness(x, sunlight_list))
    return best_member

# نمایش خروجی نهایی
def show_result(member, sunlight_list):
    print("Panels  :", member)
    print("Sunlight:", sunlight_list)

    total = 0
    parts = []
    for i in range(len(member)):
        if member[i] == 1:
            parts.append(str(sunlight_list[i]))
            total += sunlight_list[i]
    print("🌞 Total sunlight: " + " + ".join(parts) + " = " + str(total))

# ورودی تستی
test_input = [3, 9, 2, 10, 5, 7, 1, 6, 8, 4]

# اجرای کد
output = optimize_panels(test_input)
if isinstance(output, str):
    print(output)
else:
    show_result(output, test_input)
