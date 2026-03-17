import time

# Data input
numbers = [1,2] #
target = 3 #


steps = 0
solutions = []


RESET = "\033[0m"
GREEN = "\033[92m"
RED = "\033[91m"
YELLOW = "\033[93m"
CYAN = "\033[96m"


def subset_sum(index, current_sum, path, prefix=""):
    global steps
    steps += 1

    print(prefix + CYAN + f"🔍 Path: {path} | Total: {current_sum}" + RESET)
    time.sleep(0.7) 
    
    if current_sum == target:
        print(prefix + GREEN + f"🎯 KOMBINASI DITEMUKAN: {path}" + RESET)
        solutions.append(path.copy())
        time.sleep(0.7)
        return

    if index >= len(numbers) or current_sum > target:
        print(prefix + RED + "❌ Gagal (melebihi target / kombinasi habis)" + RESET)
        time.sleep(0.5)
        return

    print(prefix + YELLOW + f"├── Ambil {numbers[index]}" + RESET)
    time.sleep(0.5)

    subset_sum(
        index + 1,
        current_sum + numbers[index],
        path + [numbers[index]],
        prefix + "│   "  
    )   

    
    print(prefix + RED + f"⬅ Backtrack dari {numbers[index]}" + RESET)
    time.sleep(0.7)

    
    print(prefix + YELLOW + f"└── Skip {numbers[index]}" + RESET)
    time.sleep(0.5)

    subset_sum(
        index + 1,
        current_sum,
        path,
        prefix + "    "
    )



subset_sum(0, 0, [])


print("\n" + "="*40)
print(GREEN + "SEMUA SOLUSI:" + RESET)
for sol in solutions:
    print("->", sol)

print(f"\nTotal langkah: {steps}")