import tkinter as tk
from tkinter import messagebox, simpledialog
import time
import copy
import random
import os

LEADERBOARD_FILE = "leaderboard.txt"

class AegisSudoku:
    def __init__(self, root):
        self.root = root
        self.root.title("A.E.G.I.S. // Quantum Matrix")
        self.root.geometry("850x720") # Widened to cleanly accommodate the leaderboard panel
        self.root.configure(bg="#0B0F19") 
        self.root.resizable(False, False)

        # Game state variables
        self.player_name = "UNKNOWN_OPERATIVE"
        self.current_level = None
        self.solution_grid = [] 
        self.initial_grid = []  
        self.current_grid = []  
        self.cells = {}         
        self.start_time = None
        self.timer_running = False
        
        # Hint restriction tracking
        self.hints_used = 0
        self.max_hints = 0 

        # Build UI frames
        self.home_frame = tk.Frame(self.root, bg="#0B0F19")
        self.game_frame = tk.Frame(self.root, bg="#0B0F19")

        self.show_home_page()

    # --- LEADERBOARD LOGIC ENGINE ---
    def load_leaderboard(self):
        scores = []
        if os.path.exists(LEADERBOARD_FILE):
            with open(LEADERBOARD_FILE, "r") as f:
                for line in f:
                    parts = line.strip().split(",")
                    if len(parts) == 3:
                        name, level, seconds = parts
                        scores.append((name, level, int(seconds)))
        # Sort lowest time first
        scores.sort(key=lambda x: x[2])
        return scores

    def save_score(self, name, level, seconds):
        with open(LEADERBOARD_FILE, "a") as f:
            f.write(f"{name},{level},{seconds}\n")

    # --- DYNAMIC MATRIX GENERATION ALGORITHM ---
    def generate_matrix(self, level):
        base = 3
        side = base * base

        def pattern(r, c): return (base * (r % base) + r // base + c) % side
        def shuffle(s): return random.sample(s, len(s))

        r_base = range(base)
        rows = [g * base + r for g in shuffle(r_base) for r in shuffle(r_base)]
        cols = [g * base + c for g in shuffle(r_base) for c in shuffle(r_base)]
        nums = shuffle(range(1, side + 1))

        self.solution_grid = [[nums[pattern(r, c)] for c in cols] for r in rows]
        
        empties = 35 if level == "EASY" else (46 if level == "MEDIUM" else 54)
        
        self.initial_grid = copy.deepcopy(self.solution_grid)
        squares = side * side
        for sample in random.sample(range(squares), empties):
            self.initial_grid[sample // side][sample % side] = 0

        self.current_grid = copy.deepcopy(self.initial_grid)

    def show_home_page(self):
        self.game_frame.pack_forget()
        self.timer_running = False
        self.home_frame.pack(fill="both", expand=True)

        for widget in self.home_frame.winfo_children():
            widget.destroy()

        # Split screen for Home: Left side for Levels, Right side for Leaderboard
        left_panel = tk.Frame(self.home_frame, bg="#0B0F19", width=450)
        left_panel.pack(side="left", fill="both", expand=True, padx=20)

        right_panel = tk.Frame(self.home_frame, bg="#111726", width=350, bd=1, relief="solid")
        right_panel.pack(side="right", fill="both", padx=20, pady=40)

        # --- LEFT PANEL: MAIN CONTROLS ---
        title_label = tk.Label(left_panel, text="A.E.G.I.S.", font=("Courier New", 42, "bold"), fg="#00E5FF", bg="#0B0F19")
        title_label.pack(pady=(40, 5))

        subtitle_label = tk.Label(
            left_panel, 
            text="[ ADVANCED ENIGMA GRID & INTELLIGENCE SYSTEM ]\n— tactical sudoku core —", 
            font=("Courier New", 9, "italic"), fg="#708299", bg="#0B0F19"
        )
        subtitle_label.pack(pady=(0, 40))

        selection_label = tk.Label(left_panel, text="SELECT SYSTEM DIFFICULTY LEVEL:", font=("Courier New", 11, "bold"), fg="#FFFFFF", bg="#0B0F19")
        selection_label.pack(pady=10)

        levels = [("INITIATE (EASY)", "EASY", "#00FF66"), 
                  ("OPERATIVE (MEDIUM)", "MEDIUM", "#FFB300"), 
                  ("OVERLORD (HARD)", "HARD", "#FF3366")]

        for text, lvl_key, color in levels:
            btn = tk.Button(
                left_panel, text=text, font=("Courier New", 12, "bold"),
                fg=color, bg="#161F33", activebackground=color, activeforeground="#0B0F19",
                bd=1, relief="flat", width=25, pady=10, cursor="hand2",
                command=lambda l=lvl_key: self.authenticate_and_start(l)
            )
            btn.pack(pady=12)
            
        footer = tk.Label(left_panel, text="SYSTEM STATUS: ONLINE", font=("Courier New", 9), fg="#39FF14", bg="#0B0F19")
        footer.pack(side="bottom", pady=20)

        # --- RIGHT PANEL: MATRIX LEADERBOARD ---
        lb_title = tk.Label(right_panel, text="[ CENTRAL LEADERBOARD ]", font=("Courier New", 14, "bold"), fg="#00E5FF", bg="#111726")
        lb_title.pack(pady=15)

        # Table headers
        header_frame = tk.Frame(right_panel, bg="#1A233A")
        header_frame.pack(fill="x", padx=10, pady=5)
        
        tk.Label(header_frame, text="OPERATIVE", font=("Courier New", 9, "bold"), fg="#FFFFFF", bg="#1A233A", width=14, anchor="w").grid(row=0, column=0, padx=5)
        tk.Label(header_frame, text="CORE", font=("Courier New", 9, "bold"), fg="#FFFFFF", bg="#1A233A", width=8, anchor="w").grid(row=0, column=1, padx=5)
        tk.Label(header_frame, text="TIME", font=("Courier New", 9, "bold"), fg="#FFFFFF", bg="#1A233A", width=8, anchor="w").grid(row=0, column=2, padx=5)

        scores = self.load_leaderboard()
        
        # Display up to top 10 scores
        for i, (name, lvl, secs) in enumerate(scores[:10]):
            mins, r_secs = divmod(secs, 60)
            time_str = f"{mins:02d}:{r_secs:02d}"
            
            row_bg = "#111726" if i % 2 == 0 else "#161E30"
            row_frame = tk.Frame(right_panel, bg=row_bg)
            row_frame.pack(fill="x", padx=10)
            
            # Highlight top 3 spots with colors
            txt_color = "#FFD700" if i == 0 else ("#C0C0C0" if i == 1 else ("#CD7F32" if i == 2 else "#708299"))
            
            tk.Label(row_frame, text=f"{i+1}. {name[:11]}", font=("Courier New", 9), fg=txt_color, bg=row_bg, width=14, anchor="w").grid(row=0, column=0, padx=5, pady=2)
            tk.Label(row_frame, text=lvl, font=("Courier New", 9), fg=txt_color, bg=row_bg, width=8, anchor="w").grid(row=0, column=1, padx=5)
            tk.Label(row_frame, text=time_str, font=("Courier New", 9), fg=txt_color, bg=row_bg, width=8, anchor="w").grid(row=0, column=2, padx=5)

        if not scores:
            tk.Label(right_panel, text="NO SECURE RECORDS FOUND.", font=("Courier New", 9, "italic"), fg="#708299", bg="#111726").pack(pady=30)

    def authenticate_and_start(self, level):
        # Open simple text prompt modal box for naming input
        name = simpledialog.askstring("AEGIS AUTHENTICATION", "ENTER OPERATIVE CODENAME:", parent=self.root)
        if name is None:
            return # User pressed cancel
        
        self.player_name = name.strip().upper() if name.strip() != "" else "ANONYMOUS"
        
        # Configure Hint Rulesets
        self.hints_used = 0
        if level == "EASY":
            self.max_hints = float('inf') # Unlimited
        elif level == "MEDIUM":
            self.max_hints = 10
        elif level == "HARD":
            self.max_hints = 4
            
        self.start_game(level)

    def start_game(self, level):
        self.home_frame.pack_forget()
        
        # Shrink layout back gracefully to board viewport constraints while playing
        self.root.geometry("550x720") 
        self.game_frame.pack(fill="both", expand=True)

        self.current_level = level
        self.generate_matrix(level)

        for widget in self.game_frame.winfo_children():
            widget.destroy()

        # Top Control Bar
        top_bar = tk.Frame(self.game_frame, bg="#0B0F19")
        top_bar.pack(fill="x", pady=15, padx=25)

        lvl_indicator = tk.Label(top_bar, text=f"MODE: {level}", font=("Courier New", 10, "bold"), fg="#00E5FF", bg="#0B0F19")
        lvl_indicator.pack(side="left")

        self.timer_label = tk.Label(top_bar, text="ELAPSED: 00:00", font=("Courier New", 10, "bold"), fg="#FFB300", bg="#0B0F19")
        self.timer_label.pack(side="left", padx=20)

        exit_btn = tk.Button(
            top_bar, text="[ ◁ RETURN TO HOME ]", font=("Courier New", 9, "bold"), 
            fg="#FF3366", bg="#161F33", activebackground="#FF3366", activeforeground="#FFFFFF", 
            bd=1, relief="flat", cursor="hand2", command=self.exit_to_home
        )
        exit_btn.pack(side="right")

        # Start Clock
        self.start_time = time.time()
        self.timer_running = True
        self.update_timer()

        # Grid Core Box
        grid_container = tk.Frame(self.game_frame, bg="#00E5FF", bd=2)
        grid_container.pack(pady=10)

        self.cells = {}
        
        for r in range(9):
            for c in range(9):
                sub_r, sub_c = r // 3, c // 3
                bg_color = "#121B2D" if (sub_r + sub_c) % 2 == 0 else "#1A263F"

                cell_frame = tk.Frame(grid_container, bg=bg_color, bd=0)
                padx_val = (1 if c % 3 != 0 else (3 if c != 0 else 0))
                pady_val = (1 if r % 3 != 0 else (3 if r != 0 else 0))
                cell_frame.grid(row=r, column=c, padx=(padx_val, 0), pady=(pady_val, 0), sticky="nsew")

                val = self.initial_grid[r][c]
                
                if val != 0:
                    lbl = tk.Label(cell_frame, text=str(val), font=("Courier New", 16, "bold"), fg="#FFFFFF", bg=bg_color, width=3, height=1)
                    lbl.pack(padx=3, pady=3)
                else:
                    vcmd = (self.root.register(self.validate_input), '%P', r, c)
                    entry = tk.Entry(
                        cell_frame, font=("Courier New", 16, "bold"), fg="#00E5FF", bg=bg_color, 
                        insertbackground="#00E5FF", bd=0, width=3, justify="center",
                        validate="key", validatecommand=vcmd
                    )
                    entry.pack(padx=3, pady=3)
                    self.cells[(r, c)] = entry

        # Bottom Action Control Panel (Row 1)
        control_panel = tk.Frame(self.game_frame, bg="#0B0F19")
        control_panel.pack(fill="x", pady=(15, 5))

        # Dynamic text configuration for HINTS limit counter
        hint_text = "💡 HINT (UNLIMITED)" if level == "EASY" else f"💡 HINT ({self.max_hints} LEFT)"
        self.hint_btn = tk.Button(control_panel, text=hint_text, font=("Courier New", 9, "bold"), fg="#FFB300", bg="#161F33", activebackground="#FFB300", activeforeground="#0B0F19", bd=1, relief="flat", padx=10, pady=5, command=self.provide_hint)
        self.hint_btn.pack(side="left", padx=25)

        verify_btn = tk.Button(control_panel, text="[ INJECT & VERIFY ]", font=("Courier New", 10, "bold"), fg="#00FF66", bg="#161F33", activebackground="#00FF66", activeforeground="#0B0F19", bd=1, relief="flat", padx=15, pady=5, command=self.verify_solution)
        verify_btn.pack(side="right", padx=25)

        # AI Roasting / Helper status prompt underneath grid
        if level == "EASY":
            roast_lbl = tk.Label(self.game_frame, text="* AI STATUS: HINTS SET TO UNLIMITED (DUMB PLAYER MODE ACTIVATED) *", font=("Courier New", 8, "italic"), fg="#708299", bg="#0B0F19")
            roast_lbl.pack(pady=2)

        # AI Autonomous Core Control Panel (Row 2)
        ai_panel = tk.Frame(self.game_frame, bg="#0B0F19")
        ai_panel.pack(fill="x", pady=5)

        auto_btn = tk.Button(
            ai_panel, 
            text="⚙🤖 EXECUTE AUTO-SOLVE MATRIX (FORFEITS RUN) 🤖⚙", 
            font=("Courier New", 9, "bold"), 
            fg="#00E5FF", 
            bg="#1E293B", 
            activebackground="#00E5FF", 
            activeforeground="#0B0F19", 
            bd=1, 
            relief="groove", 
            pady=6,
            command=self.execute_auto_solve
        )
        auto_btn.pack(fill="x", padx=25)

    def exit_to_home(self):
        self.root.geometry("850x720") # Restore layout dimensions for wide home dashboard panels
        self.show_home_page()

    def validate_input(self, P, r, c):
        if P == "":
            self.current_grid[int(r)][int(c)] = 0
            return True
        if len(P) == 1 and P in "123456789":
            self.current_grid[int(r)][int(c)] = int(P)
            return True
        return False

    def update_timer(self):
        if self.timer_running:
            elapsed = int(time.time() - self.start_time)
            mins, secs = divmod(elapsed, 60)
            self.timer_label.config(text=f"ELAPSED: {mins:02d}:{secs:02d}")
            self.root.after(1000, self.update_timer)

    def provide_hint(self):
        if self.hints_used >= self.max_hints:
            messagebox.showerror("HINT CAP REACHED", "FIREWALL BLOCKED.\nYou have completely spent all matrix data hints for this core level.")
            return

        empty_cells = [(r, c) for (r, c), entry in self.cells.items() if entry.get() == ""]
        if not empty_cells:
            messagebox.showinfo("CORE STATUS", "Data Matrix complete. Run 'INJECT & VERIFY' to test layout integrity.")
            return

        self.hints_used += 1
        
        # Update text count dynamically unless it's unlimited easy mode
        if self.current_level != "EASY":
            remaining = self.max_hints - self.hints_used
            self.hint_btn.config(text=f"💡 HINT ({remaining} LEFT)")
            if remaining == 0:
                self.hint_btn.config(fg="#555555", state="disabled")

        r, c = random.choice(empty_cells)
        correct_digit = self.solution_grid[r][c]
        
        target_entry = self.cells[(r, c)]
        target_entry.delete(0, tk.END)
        target_entry.insert(0, str(correct_digit))
        self.current_grid[r][c] = correct_digit
        target_entry.config(fg="#FFB300")

    def execute_auto_solve(self):
        confirm = messagebox.askyesno("AUTO-SOLVER ENGAGED", "Relinquish control to AI Overlord? (WARNING: Your score will NOT be saved to the leaderboard!)")
        if not confirm:
            return

        self.timer_running = False 
        self.player_name = "FORFEITED_AI_RUN" # Disqualify user from record writing
        
        for (r, c), entry in self.cells.items():
            correct_digit = self.solution_grid[r][c]
            entry.delete(0, tk.END)
            entry.insert(0, str(correct_digit))
            self.current_grid[r][c] = correct_digit
            entry.config(fg="#FF3366") 
            
        messagebox.showinfo("MATRIX FORCED", "SYSTEM OVERRIDE COMPLETE.\nThe AI has solved the layout. Run verification to close window.")

    def verify_solution(self):
        if self.current_grid == self.solution_grid:
            elapsed = int(time.time() - self.start_time)
            mins, secs = divmod(elapsed, 60)
            self.timer_running = False
            
            # Record placement checking
            if self.player_name != "FORFEITED_AI_RUN":
                self.save_score(self.player_name, self.current_level, elapsed)
                msg = f"ACCESS GRANTED, OPERATIVE {self.player_name}.\nGrid successfully decrypted in {mins:02d}:{secs:02d}!\nRecord uploaded to database."
            else:
                msg = f"MATRIX STABILIZED via AI override.\nTotal process duration: {mins:02d}:{secs:02d}.\n(Score disqualified from Leaderboard)"
                
            messagebox.showinfo("MATRIX CLEARED", msg)
            self.exit_to_home()
        else:
            messagebox.showerror("MATRIX FAILURE", "INTEGRITY COMPROMISED.\nSystem core identifies conflicting vector variables. Adjust your parameters.")

if __name__ == "__main__":
    root = tk.Tk()
    app = AegisSudoku(root)
    root.mainloop()