# اطلاعات وظایف: توان موردنیاز و زیرسیستم
tasks = {
    'T1': {'power': 5, 'subsystem': 'Navigation'},
    'T2': {'power': 4, 'subsystem': 'Sampling'},
    'T3': {'power': 6, 'subsystem': 'Communication'},
    'T4': {'power': 3, 'subsystem': 'Navigation'},
    'T5': {'power': 7, 'subsystem': 'Sampling'}
}

# محدودیت توان در هر بازه زمانی
time_slots_power = [10, 6, 12, 8, 10]

# تعداد بازه‌ها و وظایف
num_slots = 5
task_names = list(tasks.keys())

# بررسی اینکه آیا تخصیص فعلی معتبر است یا نه
def is_valid(assignment, task, slot):
    # هیچ بازه‌ای نباید بیش از یک وظیفه داشته باشد
    if slot in assignment.values():
        return False

    # توان مصرفی نباید از حد مجاز بازه بیشتر شود
    if tasks[task]['power'] > time_slots_power[slot]:
        return False

    # وظایف با زیرسیستم یکسان نباید در بازه‌های مجاور باشند
    for other_task, other_slot in assignment.items():
        if abs(slot - other_slot) == 1:
            if tasks[task]['subsystem'] == tasks[other_task]['subsystem']:
                return False

    return True

# الگوریتم جستجوی بازگشتی برای تخصیص وظایف
def backtrack(assignment, task_index):
    # اگر همه وظایف تخصیص داده شده باشند، جواب پیدا شده
    if task_index == len(task_names):
        return assignment

    task = task_names[task_index]

    for slot in range(num_slots):
        if is_valid(assignment, task, slot):
            assignment[task] = slot
            result = backtrack(assignment, task_index + 1)
            if result:
                return result
            # بازگشت به عقب
            del assignment[task]

    return None

# اجرای الگوریتم با دادن دیکشنری خالی
solution = backtrack({}, 0)

# نمایش نتیجه
if solution:
    print("✅ Schedule found:")
    for task in sorted(solution.keys()):
        print(f"{task} ➡️ Time Slot {solution[task]+1}")
else:
    print("🚫 No valid schedule found.")
