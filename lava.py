import math, time, os, sys, select, tty, termios

def get_key():
    if select.select([sys.stdin], [], [], 0) == ([sys.stdin], [], []):
        return sys.stdin.read(1)
    return None

def draw():
    old_settings = termios.tcgetattr(sys.stdin)
    try:
        while True:
            sys.stdout.write("\033[2J\033[H")
            sys.stdout.flush()
            
            SCHEMES = {
                "1": ("\033[92m", "\033[93m", "Желто-зеленый"),
                "2": ("\033[95m", "\033[94m", "Розово-синий"),
                "3": ("\033[96m", "\033[91m", "Голубо-красный"),
                "4": ("\033[97m", "\033[37m", "Черно-белый"),
                "5": ("\033[93m", "\033[31m", "Желто-оранжевый (Огонь)")
            }
            
            print("\n--- НАСТРОЙКА ЛАМПЫ ---")
            for k, v in SCHEMES.items(): print(f"{k} - {v[2]}")
            c_choice = input("\nЦвет (1-5, по умолчанию 1): ") or "1"
            C1, C2 = SCHEMES.get(c_choice, SCHEMES["1"])[:2]
            
            print("\n--- СКОРОСТЬ ---")
            print("1 - Релакс (очень медленно)")
            print("2 - Идеально (средне)")
            print("3 - Турбо (быстро)")
            s_choice = input("Выбор (1-3, по умолчанию 2): ") or "2"
            SLEEP = {"1": 0.3, "2": 0.15, "3": 0.07}.get(s_choice, 0.15)

            tty.setcbreak(sys.stdin.fileno())
            sys.stdout.write("\033[?25l\033[2J")
            
            t, RESET = 0, "\033[0m"
            running = True
            
            while running:
                WIDTH, HEIGHT = os.get_terminal_size()
                W, H = WIDTH - 2, HEIGHT - 2
                
                output = "\033[H┌" + "─" * W + "┐\n"
                
                for y in range(H):
                    line = "│"
                    for x in range(W):
                        res = 0
                        for i in range(1, 11):
                            px = W/2 + math.sin(t * 0.15 + i*1.5) * (W/2.5)
                            py = H/2 + math.cos(t * 0.3 * (i%3+1) + i) * (H/2.5)
                            dist_sq = (x - px)**2 + (y - py)**2
                            if dist_sq > 0:
                                res += 2.5 / math.sqrt(dist_sq)
                        
                        if res > 1.2:
                            color = C1 if res > 1.8 else C2
                            char = "oO0@"[int((res*2)%4)]
                            line += color + char + RESET
                        else:
                            line += " "
                    output += line + "│\n"
                
                output += "└" + "─" * W + "┘"
                sys.stdout.write(output)
                sys.stdout.flush()
                
                key = get_key()
                if key in ['q', 'Q', '\x1b']:
                    running = False
                    sys.stdout.write("\033[2J\033[H")
                    sys.stdout.flush()
                
                t += 0.1
                time.sleep(SLEEP)
            
            termios.tcsetattr(sys.stdin, termios.TCSADRAIN, old_settings)
            
    except KeyboardInterrupt:
        pass
    finally:
        termios.tcsetattr(sys.stdin, termios.TCSADRAIN, old_settings)
        sys.stdout.write("\033[?25h\033[2J\033[H")
        sys.stdout.flush()

if __name__ == "__main__":
    draw()
