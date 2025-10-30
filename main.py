"""
Turn-Based RPG Game with Design Patterns
Main entry point and game loop with GUI
"""
import tkinter as tk
from tkinter import ttk, messagebox
import logging
from datetime import datetime
from game_states import MenuState, GameStateContext
from logger_config import setup_logger

class Game:
    """Singleton Game Manager"""
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(Game, cls).__new__(cls)
            cls._instance._initialized = False
        return cls._instance
    
    def __init__(self):
        if self._initialized:
            return
        
        self.logger = setup_logger()
        self.state_context = GameStateContext()
        self.running = False
        self.paused = False
        self.player_name = "Hero"  # Default name
        self._initialized = True
        self.logger.info("Game instance created")
    
    def set_player_name(self, name):
        """Set the player's name"""
        self.player_name = name
        self.logger.info(f"Player name set to: {name}")
    
    def toggle_pause(self):
        """Toggle pause state"""
        self.paused = not self.paused
        state = "PAUSED" if self.paused else "RESUMED"
        self.logger.info(f"Game {state}")
        return self.paused
    
    def start(self):
        """Start the game loop"""
        self.running = True
        self.logger.info("Game started")
    
    def quit(self):
        """Quit the game"""
        self.running = False
        self.logger.info("Game quit")


class GameGUI:
    """Main Game GUI using Tkinter"""
    
    def __init__(self):
        self.game = Game()
        self.root = tk.Tk()
        self.root.title("Turn-Based RPG - Design Patterns Project")
        self.root.geometry("900x700")
        self.root.resizable(False, False)
        
        # Configure style
        self.style = ttk.Style()
        self.style.theme_use('clam')
        
        # Game state
        self.current_screen = None
        
        # Show name entry screen first
        self.show_name_entry_screen()
        
    def clear_screen(self):
        """Clear all widgets from the window"""
        for widget in self.root.winfo_children():
            widget.destroy()
    
    def show_name_entry_screen(self):
        """Name entry screen"""
        self.clear_screen()
        
        # Main frame
        main_frame = tk.Frame(self.root, bg="#2c3e50")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Title
        title = tk.Label(
            main_frame,
            text="🎮 TURN-BASED RPG 🎮",
            font=("Arial", 36, "bold"),
            bg="#2c3e50",
            fg="#ecf0f1"
        )
        title.pack(pady=50)
        
        subtitle = tk.Label(
            main_frame,
            text="Design Patterns Project",
            font=("Arial", 16),
            bg="#2c3e50",
            fg="#bdc3c7"
        )
        subtitle.pack(pady=10)
        
        # Name entry section
        name_frame = tk.Frame(main_frame, bg="#2c3e50")
        name_frame.pack(pady=50)
        
        name_label = tk.Label(
            name_frame,
            text="Enter Your Hero's Name:",
            font=("Arial", 18),
            bg="#2c3e50",
            fg="#ecf0f1"
        )
        name_label.pack(pady=20)
        
        # Entry field
        self.name_entry = tk.Entry(
            name_frame,
            font=("Arial", 16),
            width=20,
            justify="center"
        )
        self.name_entry.pack(pady=10)
        self.name_entry.insert(0, "Hero")
        self.name_entry.focus()
        
        # Start button
        start_btn = tk.Button(
            name_frame,
            text="START GAME",
            font=("Arial", 16, "bold"),
            bg="#27ae60",
            fg="white",
            padx=30,
            pady=15,
            command=self.start_game_from_name_entry,
            cursor="hand2"
        )
        start_btn.pack(pady=30)
        
        # Bind Enter key
        self.name_entry.bind("<Return>", lambda e: self.start_game_from_name_entry())
        
    def start_game_from_name_entry(self):
        """Process name and start game"""
        name = self.name_entry.get().strip()
        
        if not name:
            messagebox.showwarning("Invalid Name", "Please enter a name!")
            return
        
        if len(name) > 20:
            messagebox.showwarning("Name Too Long", "Name must be 20 characters or less!")
            return
        
        self.game.set_player_name(name)
        self.show_main_menu()
    
    def show_main_menu(self):
        """Main menu screen"""
        self.clear_screen()
        self.game.state_context.set_state(MenuState())
        
        # Main frame
        main_frame = tk.Frame(self.root, bg="#34495e")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Title
        title = tk.Label(
            main_frame,
            text=f"⚔️ Welcome, {self.game.player_name}! ⚔️",
            font=("Arial", 28, "bold"),
            bg="#34495e",
            fg="#ecf0f1"
        )
        title.pack(pady=50)
        
        # Buttons frame
        btn_frame = tk.Frame(main_frame, bg="#34495e")
        btn_frame.pack(pady=30)
        
        # Start Battle button
        battle_btn = tk.Button(
            btn_frame,
            text="⚔️ START BATTLE",
            font=("Arial", 18, "bold"),
            bg="#e74c3c",
            fg="white",
            padx=40,
            pady=20,
            command=self.start_battle,
            cursor="hand2"
        )
        battle_btn.pack(pady=15)
        
        # Instructions button
        help_btn = tk.Button(
            btn_frame,
            text="📖 HOW TO PLAY",
            font=("Arial", 16),
            bg="#3498db",
            fg="white",
            padx=40,
            pady=15,
            command=self.show_instructions,
            cursor="hand2"
        )
        help_btn.pack(pady=15)
        
        # Change name button
        name_btn = tk.Button(
            btn_frame,
            text="✏️ CHANGE NAME",
            font=("Arial", 16),
            bg="#9b59b6",
            fg="white",
            padx=40,
            pady=15,
            command=self.show_name_entry_screen,
            cursor="hand2"
        )
        name_btn.pack(pady=15)
        
        # Quit button
        quit_btn = tk.Button(
            btn_frame,
            text="❌ QUIT",
            font=("Arial", 16),
            bg="#7f8c8d",
            fg="white",
            padx=40,
            pady=15,
            command=self.quit_game,
            cursor="hand2"
        )
        quit_btn.pack(pady=15)
    
    def show_instructions(self):
        """Show game instructions"""
        instructions = """
🎮 HOW TO PLAY 🎮

BATTLE ACTIONS:
⚔️ Attack - Deal damage to enemy
💥 Power Attack - 1.5x damage
🛡️ Defend - Boost defense temporarily
💚 Potion - Restore HP (limited)
🏃 Flee - Try to escape (50% chance)

STATUS EFFECTS:
⚔️ Attack Boost - Increased damage
🛡️ Defense Boost - Reduced damage taken
☠️ Poisoned - Damage over time
💚 Regeneration - Healing over time

ENEMIES:
🟢 Slime - Weak, random behavior
👺 Goblin - Balanced, tactical
💪 Orc - Strong, aggressive
🐉 Dragon - Boss, very powerful

GOAL:
Defeat enemies to win!
Manage your HP and potions wisely!
        """
        messagebox.showinfo("How to Play", instructions)
    
    def start_battle(self):
        """Start a new battle"""
        from battle_gui import BattleGUI
        self.clear_screen()
        battle_gui = BattleGUI(self.root, self.game, self)
    
    def quit_game(self):
        """Quit the game"""
        if messagebox.askyesno("Quit Game", "Are you sure you want to quit?"):
            self.game.quit()
            self.root.destroy()
    
    def run(self):
        """Start the GUI main loop"""
        self.game.start()
        self.root.protocol("WM_DELETE_WINDOW", self.quit_game)
        self.root.mainloop()


if __name__ == "__main__":
    gui = GameGUI()
    gui.run()