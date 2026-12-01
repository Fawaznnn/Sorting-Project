import pygame
import sys
import random
import math
import time

# ---------------------------
# DRAW TEXT BOX (MENU HINTS AND WRAPPING)
# ---------------------------
def draw_text_box(screen, text, font, rect, text_color=(255, 255, 0), bg_color=(50, 0, 100), padding=10):
    pygame.draw.rect(screen, bg_color, rect, border_radius=10)
    words = text.split(' ')
    lines = []
    current_line = ''
    for word in words:
        test_line = current_line + word + ' '
        if font.size(test_line)[0] < rect.width - 2*padding:
            current_line = test_line
        else:
            lines.append(current_line)
            current_line = word + ' '
    lines.append(current_line)

    y_offset = rect.top + padding
    for line in lines:
        line_surface = font.render(line.strip(), True, text_color)
        screen.blit(line_surface, (rect.left + padding, y_offset))
        y_offset += font.get_height()

# ---------------------------
# CRAZY NEON MENU FOR TOWER INPUT
# ---------------------------
def crazy_menu(screen):
    WIDTH, HEIGHT = screen.get_size()
    font_big = pygame.font.SysFont("impact", 50)
    font_small = pygame.font.SysFont("consolas", 28)
    clock = pygame.time.Clock()

    input_text = ""
    active = False

    # Sounds
    try:
        key_sound = pygame.mixer.Sound("laser_tap.wav")
    except:
        key_sound = None
        print("Keypress sound missing.")

    hint_text = "Feed your tower codes separated by spaces or press Enter for random towers!"

    while True:
        screen.fill((10, 10, 10))
        for i in range(0, WIDTH, 20):
            color = (
                100 + int(80 * math.sin(pygame.time.get_ticks() / 300 + i)),
                20,
                200 + int(55 * math.cos(pygame.time.get_ticks() / 400 + i)),
            )
            pygame.draw.rect(screen, color, (i, 0, 20, HEIGHT))

        title = font_big.render("SORTING DUNGEON", True, (255, 255, 255))
        screen.blit(title, (WIDTH//2 - title.get_width()//2, 40))

        # Neon input box
        box_color = (0, 255, 255) if active else (255, 0, 255)
        pygame.draw.rect(screen, box_color, (150, 200, 600, 70), 4, border_radius=12)
        pygame.draw.rect(screen, (10, 10, 10), (152, 202, 596, 66), 0, border_radius=10)

        # Input text with horizontal scroll
        input_surface = font_small.render(input_text, True, (0, 255, 255))
        if input_surface.get_width() > 590:
            screen.blit(input_surface, (150+6 - (input_surface.get_width()-590), 215))
        else:
            screen.blit(input_surface, (160, 215))

        # Draw hint text
        draw_text_box(screen, hint_text, font_small, pygame.Rect(80, 300, 740, 80))

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                active = 150 <= event.pos[0] <= 750 and 200 <= event.pos[1] <= 270
            if event.type == pygame.KEYDOWN:
                if active:
                    if key_sound: key_sound.play()
                    if event.key == pygame.K_RETURN:
                        if input_text.strip() == "":
                            return [random.randint(1, 100) for _ in range(20)]
                        else:
                            try:
                                return list(map(int, input_text.strip().split()))
                            except:
                                return [random.randint(1, 100) for _ in range(20)]
                    elif event.key == pygame.K_BACKSPACE:
                        input_text = input_text[:-1]
                    else:
                        input_text += event.unicode
                elif not active and event.key == pygame.K_RETURN:
                    return [random.randint(1, 100) for _ in range(20)]

        pygame.display.flip()
        clock.tick(60)

# ---------------------------
# CHOOSE SORTING ALGORITHM MENU
# ---------------------------
def choose_algorithm(screen):
    WIDTH, HEIGHT = screen.get_size()
    font_big = pygame.font.SysFont("impact", 50)
    font_small = pygame.font.SysFont("consolas", 30)
    clock = pygame.time.Clock()

    options = ["Insertion Sort", "Bubble Sort", "Selection Sort", "Quick Sort"]
    selected = 0

    while True:
        screen.fill((15, 15, 15))

        title = font_big.render("Choose Sorting Algorithm", True, (255, 255, 255))
        screen.blit(title, (WIDTH//2 - title.get_width()//2, 50))

        for i, opt in enumerate(options):
            color = (255, 255, 0) if i == selected else (180, 180, 180)
            text = font_small.render(opt, True, color)
            screen.blit(text, (WIDTH//2 - text.get_width()//2, 180 + i*60))

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    selected = (selected - 1) % len(options)
                elif event.key == pygame.K_DOWN:
                    selected = (selected + 1) % len(options)
                elif event.key == pygame.K_RETURN:
                    return options[selected]

        pygame.display.flip()
        clock.tick(60)

# ---------------------------
# SORTING FUNCTIONS (Generators)
# ---------------------------
def insertion_sort(arr, swap_sound=None):
    swap_count = 0
    step = 0
    for i in range(1, len(arr)):
        key = arr[i]
        j = i-1
        step += 1
        yield arr, i, None, step, swap_count

        while j>=0 and arr[j] > key:
            arr[j+1] = arr[j]
            swap_count += 1
            if swap_sound: swap_sound.play()
            step += 1
            yield arr, j, j+1, step, swap_count
            j -= 1
        arr[j+1] = key
        step += 1
        yield arr, i, None, step, swap_count

def bubble_sort(arr, swap_sound=None):
    n = len(arr)
    swap_count = 0
    step = 0
    for i in range(n):
        for j in range(0, n-i-1):
            step += 1
            yield arr, j, j+1, step, swap_count
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
                swap_count += 1
                if swap_sound: swap_sound.play()
                step += 1
                yield arr, j, j+1, step, swap_count

def selection_sort(arr, swap_sound=None):
    n = len(arr)
    swap_count = 0
    step = 0
    for i in range(n):
        min_idx = i
        for j in range(i+1, n):
            step += 1
            yield arr, min_idx, j, step, swap_count
            if arr[j] < arr[min_idx]:
                min_idx = j
        if min_idx != i:
            arr[i], arr[min_idx] = arr[min_idx], arr[i]
            swap_count += 1
            if swap_sound: swap_sound.play()
            step += 1
            yield arr, i, min_idx, step, swap_count

def quick_sort_gen(arr, low=0, high=None, swap_sound=None, step=0, swap_count=0):
    if high is None:
        high = len(arr) - 1

    stack = [(low, high)]
    while stack:
        low, high = stack.pop()
        if low < high:
            pivot = arr[high]
            i = low - 1
            for j in range(low, high):
                step += 1
                yield arr, j, high, step, swap_count
                if arr[j] < pivot:
                    i += 1
                    arr[i], arr[j] = arr[j], arr[i]
                    swap_count += 1
                    if swap_sound: swap_sound.play()
                    step += 1
                    yield arr, i, j, step, swap_count
            arr[i+1], arr[high] = arr[high], arr[i+1]
            swap_count += 1
            if swap_sound: swap_sound.play()
            step += 1
            yield arr, i+1, high, step, swap_count
            pi = i+1
            stack.append((low, pi-1))
            stack.append((pi+1, high))

# ---------------------------
# DRAW TOWERS + SIDEBAR
# ---------------------------
def draw_towers(screen, arr, highlight=None, swap_index=None, step=0, swap_count=0, time_elapsed=0, algorithm="Insertion Sort"):
    WIDTH, HEIGHT = screen.get_size()
    SIDEBAR_WIDTH = 300
    BG_COLOR = (15, 15, 15)
    TEXT_COLOR = (255, 255, 255)
    HIGHLIGHT_COLOR = (255, 60, 60)
    SWAP_COLOR = (0, 255, 255)
    font = pygame.font.SysFont("consolas", 20)
    title_font = pygame.font.SysFont("impact", 30)

    n = len(arr)
    tower_area_width = WIDTH - SIDEBAR_WIDTH - 20
    tower_width = max(tower_area_width // n, 5)
    max_val = max(arr)

    screen.fill(BG_COLOR)

    for i in range(n):
        x = 10 + i * tower_width
        h = int(arr[i] * (HEIGHT - 120) / max_val)
        color = (int(50 + 205 * arr[i]/max_val), int(100 + 120 * arr[i]/max_val), 255 - int(200 * arr[i]/max_val))
        if i == swap_index:
            color = SWAP_COLOR
        elif i == highlight:
            color = HIGHLIGHT_COLOR
        pygame.draw.rect(screen, (0,0,0), (x+3, HEIGHT - h +3, tower_width -3, h))
        pygame.draw.rect(screen, color, (x, HEIGHT - h, tower_width -3, h))
        value_text = font.render(str(arr[i]), True, TEXT_COLOR)
        screen.blit(value_text, (x, HEIGHT - h - 20))

    # Title
    title = title_font.render("SORTING DUNGEON", True, TEXT_COLOR)
    screen.blit(title, (tower_area_width//2 - title.get_width()//2, 10))

    # Sidebar
    pygame.draw.rect(screen, (30,30,30), (WIDTH - SIDEBAR_WIDTH, 0, SIDEBAR_WIDTH, HEIGHT))
    y = 80
    stats = [
        ("Algorithm", algorithm),
        ("Step", step),
        ("Swaps", swap_count),
        ("Best Case", "O(n)" if algorithm=="Insertion Sort" else "O(n²)" if algorithm in ["Bubble Sort","Selection Sort"] else "O(n log n)"),
        ("Avg Case", "O(n²)" if algorithm!="Quick Sort" else "O(n log n)"),
        ("Worst Case", "O(n²)" if algorithm!="Quick Sort" else "O(n²)"),
        ("Time", f"{time_elapsed:.4f}s"),
        ("Space", f"{sys.getsizeof(arr) + n*sys.getsizeof(int())} B")
    ]
    for label, val in stats:
        pygame.draw.rect(screen, (50,150,255), (WIDTH - SIDEBAR_WIDTH + 20, y, 260, 35), border_radius=6)
        text = font.render(f"{label}: {val}", True, (0,0,0))
        screen.blit(text, (WIDTH - SIDEBAR_WIDTH + 25, y+5))
        y += 45

    pygame.display.flip()

# ---------------------------
# MAIN GAME
# ---------------------------
def main_game(screen, tower_values, algorithm):
    clock = pygame.time.Clock()

    # Sounds
    try:
        swap_sound = pygame.mixer.Sound("electric_zap.wav")
    except:
        swap_sound = None
        print("Swap sound missing.")
    try:
        finish_sound = pygame.mixer.Sound("synth_rise.wav")
    except:
        finish_sound = None
        print("Finish sound missing.")

    if algorithm == "Insertion Sort":
        sort_gen = insertion_sort(tower_values, swap_sound)
    elif algorithm == "Bubble Sort":
        sort_gen = bubble_sort(tower_values, swap_sound)
    elif algorithm == "Selection Sort":
        sort_gen = selection_sort(tower_values, swap_sound)
    elif algorithm == "Quick Sort":
        sort_gen = quick_sort_gen(tower_values, swap_sound=swap_sound)
    else:
        sort_gen = insertion_sort(tower_values, swap_sound)

    sorting_started = False
    step = 0
    swap_count = 0
    time_elapsed = 0
    highlight = None
    swap_index = None

    while True:
        clock.tick(60)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE and not sorting_started:
                    sorting_started = True
                    start_time = time.time()

        if sorting_started:
            try:
                tower_values, highlight, swap_index, step, swap_count = next(sort_gen)
                time_elapsed = time.time() - start_time
            except StopIteration:
                sorting_started = False
                if finish_sound: finish_sound.play()
                # keep stats visible after sorting ends

        draw_towers(screen, tower_values, highlight, swap_index, step, swap_count, time_elapsed, algorithm)

# ---------------------------
# RUN
# ---------------------------
if __name__ == "__main__":
    pygame.init()
    WIDTH, HEIGHT = 1200, 650
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Sorting Dungeon - Multi Algorithm")

    tower_values = crazy_menu(screen)
    algorithm = choose_algorithm(screen)
    main_game(screen, tower_values, algorithm)
