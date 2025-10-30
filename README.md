# Turn-Based RPG Battle Game
## Design Patterns Project

A turn-based RPG combat system demonstrating multiple design patterns implementation in Python.

---

## 📋 Project Information

**Course:** Design Patterns Module  
**Academic Year:** 2025-2026  
**Language:** Python 3.8+  

---

## 🎮 Game Description

A simplified Pokémon-style turn-based RPG where you battle against AI-controlled enemies. Features include:
- Turn-based combat system
- Multiple enemy types with different AI behaviors
- Power-ups and status effects (buffs/debuffs)
- Battle commands (Attack, Defend, Heal, Power Attack, Flee)
- Comprehensive logging system

---

## 🏗️ Design Patterns Implemented

### 1. **Singleton Pattern** ✅
**Location:** `main.py` - `Game` class  
**Purpose:** Ensures only one game instance exists  
**Logged:** Game creation and lifecycle events

### 2. **State Pattern** ✅ (Mandatory)
**Location:** `game_states.py`  
**States:** MenuState, BattleState, VictoryState, DefeatState  
**Purpose:** Manages game flow and transitions  
**Logged:** All state transitions with timestamps

### 3. **Decorator Pattern** ✅ (Mandatory)
**Location:** `characters.py`  
**Decorators:**
- `AttackBoostDecorator` - Increases attack power
- `DefenseBoostDecorator` - Increases defense
- `PoisonedDecorator` - Applies damage over time
- `RegenerationDecorator` - Heals over time

**Purpose:** Dynamically add abilities/effects to characters  
**Logged:** Application and removal of each decorator

### 4. **Strategy Pattern** ✅
**Location:** `ai_strategy.py`  
**Strategies:**
- `AggressiveAI` - Always attacks
- `DefensiveAI` - Balances attack/defense based on health
- `TacticalAI` - Makes smart decisions based on battle state
- `RandomAI` - Random decisions

**Purpose:** Different AI behaviors for enemies

### 5. **Factory Pattern** ✅
**Location:** `enemy_factory.py`  
**Purpose:** Creates different enemy types (Slime, Goblin, Orc, Dragon)  
**Logged:** Each enemy creation with stats

### 6. **Command Pattern** ✅
**Location:** `battle_commands.py`  
**Commands:**
- `AttackCommand`
- `PowerAttackCommand`
- `DefendCommand`
- `HealCommand`
- `FleeCommand`

**Purpose:** Encapsulates battle actions as objects  
**Logged:** Every command execution

---

## 📁 Project Structure

```
rpg_game/
│
├── main.py                 # Entry point, Game singleton
├── game_states.py          # State pattern implementation
├── characters.py           # Character classes + Decorator pattern
├── ai_strategy.py          # Strategy pattern for AI
├── enemy_factory.py        # Factory pattern for enemies
├── battle_commands.py      # Command pattern for actions
├── battle_system.py        # Battle manager
├── logger_config.py        # Logging configuration
│
├── README.md               # This file
└── game_log_YYYYMMDD_HHMMSS.log  # Generated log file
```

---

## 🚀 Installation & Execution

### Prerequisites
- Python 3.8 or higher
- No external dependencies required (uses standard library only)

### Steps

1. **Download all files** into the same directory

2. **Run the game:**
```bash
python main.py
```

3. **Play the game:**
   - Use number keys to make choices
   - Press Enter when prompted
   - Follow on-screen instructions

---

## 🎯 How to Play

### Main Menu
- **1:** Start a new battle
- **2:** Quit the game

### During Battle
- **1:** Normal Attack
- **2:** Power Attack (1.5x damage)
- **3:** Defend (boost defense)
- **4:** Use Potion (restore HP, limited supply)
- **5:** Flee (50% success chance)

### Victory/Defeat
- Return to menu or quit

---

## 📊 Logging System

### Events Logged
✅ Game lifecycle (start, end)  
✅ State transitions (MENU → BATTLE → VICTORY/DEFEAT)  
✅ Decorator applications (buffs/debuffs applied/removed)  
✅ Factory creations (enemy spawns)  
✅ Command executions (all battle actions)  
✅ Combat events (damage dealt, healing, status effects)

### Log Format
```
[YYYY-MM-DD HH:MM:SS] [LEVEL] Message
```

### Example Log Output
```
[2024-12-15 14:23:45] [INFO] Game instance created
[2024-12-15 14:23:45] [INFO] Game started
[2024-12-15 14:23:47] [INFO] STATE: NONE -> MENU
[2024-12-15 14:23:50] [INFO] STATE: MENU -> BATTLE
[2024-12-15 14:23:50] [INFO] FACTORY: Created Goblin (HP:60, ATK:15)
[2024-12-15 14:23:52] [INFO] COMMAND: Attack - Hero dealt 12 damage to Goblin
[2024-12-15 14:23:55] [INFO] DECORATOR: DefenseBoost (+5) applied to Hero
```

---

## 🎨 Design Pattern Highlights

### State Pattern Flow
```
MENU → BATTLE → VICTORY/DEFEAT → MENU
         ↓
      (can flee)
```

### Decorator Pattern Stacking
Characters can have multiple decorators:
```python
player = Player("Hero")
player = AttackBoostDecorator(player, boost=10)
player = DefenseBoostDecorator(player, boost=5)
player = PoisonedDecorator(player, damage=3)
```

### Factory Pattern Usage
```python
factory = EnemyFactory()
enemy = factory.create_goblin()        # Specific enemy
enemy = factory.create_random_enemy()   # Random enemy
enemy = factory.create_enemy_by_difficulty("hard")  # By difficulty
```

---

## 🧪 Testing the Patterns

### Testing State Pattern
1. Start game → observe MENU state
2. Start battle → observe BATTLE state
3. Win/lose → observe VICTORY/DEFEAT state
4. Check log for state transitions

### Testing Decorator Pattern
1. Use Defend action → gets DefenseBoostDecorator
2. Get poisoned by enemy → gets PoisonedDecorator
3. Check stats display for active effects
4. Check log for decorator applications

### Testing Strategy Pattern
1. Fight different enemies
2. Observe different AI behaviors:
   - Slime: Random decisions
   - Goblin: Tactical decisions
   - Orc: Aggressive attacks

### Testing Factory Pattern
1. Start multiple battles
2. See different enemy types created
3. Check log for factory creations

### Testing Command Pattern
1. Try each battle action
2. Check log for command executions
3. Verify each command's effect

---

## 📈 Extending the Game

### Add New Enemy
```python
# In enemy_factory.py
def create_wizard(self):
    return Enemy("Wizard", hp=50, attack=30, defense=3, 
                 ai_strategy=TacticalAI())
```

### Add New Decorator
```python
# In characters.py
class InvisibilityDecorator(CharacterDecorator):
    def get_defense(self):
        return self._character.get_defense() + 20
```

### Add New Command
```python
# In battle_commands.py
class StunCommand(BattleCommand):
    def execute(self):
        # Stun enemy for one turn
        pass
```

---

## ✅ Project Checklist

- [x] Minimum 4 design patterns implemented
- [x] State Pattern (game states)
- [x] Decorator Pattern (power-ups/status effects)
- [x] Strategy Pattern (AI behaviors)
- [x] Factory Pattern (enemy creation)
- [x] Command Pattern (battle actions)
- [x] Singleton Pattern (game manager)
- [x] Comprehensive logging system
- [x] All events logged with timestamps
- [x] Clean code structure
- [x] Functional game
- [x] Complete documentation

---

## 📝 Notes

- The game is console-based for simplicity
- Can be extended with a GUI (Pygame, Tkinter)
- All patterns are used naturally, not forced
- Code is well-commented for learning
- Logging happens automatically in background

---

## 🤝 Contributing

To extend this project:
1. Add new files for new features
2. Update this README
3. Maintain the same coding style
4. Add logging for new features
5. Update UML diagram

---

## 📞 Contact

For questions about this project, contact your instructor:
**Haythem Ghazouani**

---

**Bon courage! 🎮**
