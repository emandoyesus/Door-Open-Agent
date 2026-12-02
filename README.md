# 🚪 Automatic Door Opener Agent

A **simple reflex agent** written in Python that controls an automatic door. The agent decides what to do using only its **current percept** and a set of **condition-action rules**. It keeps no memory of past percepts and no model of the world.

Built as an AI course assignment on intelligent agents and the **PEAS** framework (Performance measure, Environment, Actuators, Sensors).

---

## 📌 Table of Contents

- [How it works](#-how-it-works)
- [PEAS description](#-peas-description)
- [Percepts and actions](#-percepts-and-actions)
- [Condition-action rules](#-condition-action-rules)
- [Getting started](#-getting-started)
- [Example run](#-example-run)
- [Testing the rules](#-testing-the-rules)
- [Limitations](#-limitations)
- [Possible improvements](#-possible-improvements)
- [Author](#-author)

---

## ⚙️ How it works

```
Environment ──► Sensors ──► Current percept ──► Condition-action rules ──► Actuators ──► Environment
```

Every cycle the agent:

1. **Senses** the environment (is someone near? is the doorway blocked? is the door locked?)
2. **Matches** the percept against its condition-action rules
3. **Acts** by opening, closing, or leaving the door as it is

---

## 🧩 PEAS description

| PEAS | Description |
|---|---|
| **Performance measure** | Opens for every person who approaches; never closes on a person; stays closed when nobody is near; fast response; few false openings |
| **Environment** | The doorway area: people, objects, carts, animals, the door itself |
| **Actuators** | Door motor (open/close), door lock |
| **Sensors** | Motion/proximity sensor outside, presence sensor in the door path, lock status |

**Environment properties:** partially observable, stochastic, dynamic, continuous, single-agent.

---

## 👁️ Percepts and actions

| Percept | Meaning |
|---|---|
| `person_near` | A person is detected approaching the door |
| `path_blocked` | Someone or something is in the doorway |
| `locked` | The door is locked (for example at night) |
| `door_state` | Current state of the door: `OPEN` or `CLOSED` |

**Actions:** `OPEN`, `CLOSE`, `STAY`, `KEEP_LOCKED`

---

## 📜 Condition-action rules

Rules are checked **in priority order**, and the first match wins:

```
1. IF path_blocked                         THEN OPEN         (safety: never close or lock on someone)
2. IF locked                               THEN KEEP_LOCKED
3. IF person_near AND door is closed       THEN OPEN
4. IF person_near AND door is open         THEN STAY
5. IF no person AND door is open           THEN CLOSE
6. ELSE                                    THEN STAY
```

> ⚠️ **Rule priority matters.** An early version checked `locked` before `path_blocked`. Testing showed the door would try to lock while a person stood in the doorway. Moving the safety rule to the top fixed it.

---

## 🚀 Getting started

### Requirements

- Python 3.8 or newer
- No external libraries needed

### Run

```bash
git clone https://github.com/<your-username>/Door-Opener-Agent.git
cd Door-Opener-Agent
python3 door_agent.py
```

On Windows use `python door_agent.py` or `py door_agent.py`.

> 💡 If you use VS Code, run the file in the **terminal**. The Output panel is read-only, so it can't accept keyboard input.

### Source code (`door_agent.py`)

```python
class AutomaticDoorAgent:
    def __init__(self):
        self.door_state = "CLOSED"

    # SENSORS
    def sense(self, environment):
        return {
            "person_near": environment["person_near"],
            "path_blocked": environment["path_blocked"],
            "locked": environment["locked"],
            "door_state": self.door_state,
        }

    # CONDITION-ACTION RULES
    def rule_match(self, p):
        if p["path_blocked"]:
            return "OPEN"            # safety first: never close or lock on someone
        if p["locked"]:
            return "KEEP_LOCKED"
        if p["person_near"]:
            return "OPEN" if p["door_state"] == "CLOSED" else "STAY"
        if p["door_state"] == "OPEN":
            return "CLOSE"
        return "STAY"

    # ACTUATORS
    def act(self, action):
        if action == "OPEN":
            self.door_state = "OPEN"
        elif action == "CLOSE":
            self.door_state = "CLOSED"
        print(f"Action: {action:12} | Door is now {self.door_state}")

    def run(self, environment):
        percept = self.sense(environment)
        action = self.rule_match(percept)
        self.act(action)


if __name__ == "__main__":
    agent = AutomaticDoorAgent()

    while True:
        near = input("Person near the door? (y/n, q to quit): ").lower()
        if near == "q":
            break
        blocked = input("Person standing in the doorway? (y/n): ").lower()
        locked = input("Door locked? (y/n): ").lower()

        env = {
            "person_near": near == "y",
            "path_blocked": blocked == "y",
            "locked": locked == "y",
        }
        agent.run(env)
        print()
```

---

## 🖥️ Example run

```
Person near the door? (y/n, q to quit): y
Person standing in the doorway? (y/n): n
Door locked? (y/n): n
Action: OPEN         | Door is now OPEN

Person near the door? (y/n, q to quit): n
Person standing in the doorway? (y/n): n
Door locked? (y/n): n
Action: CLOSE        | Door is now CLOSED
```

---

## ✅ Testing the rules

| # | near / blocked / locked | Expected action |
|---|---|---|
| 1 | n / n / n (door closed) | `STAY` |
| 2 | y / n / n (door closed) | `OPEN` |
| 3 | y / n / n (door open) | `STAY` |
| 4 | n / n / n (door open) | `CLOSE` |
| 5 | y / n / y | `KEEP_LOCKED` |
| 6 | y / y / y | `OPEN` (safety rule wins) |

---

## ⚠️ Limitations

- Cannot tell a person from an animal or a blowing object, so it may open without need
- Cannot predict a person's direction, so it may open for someone just walking past
- No memory or learning, so it cannot adapt to busy or quiet hours
- Works only because the percept is enough to decide, which is the nature of simple reflex agents

---

## 🔮 Possible improvements

- Add a **timer** to keep the door open for a few seconds after the last detection (model-based agent)
- Add an inside sensor to handle people exiting
- Add a night / energy-saving mode
- Build a visual demo with Tkinter, Pygame, or an HTML/JS page
- Upgrade to a **utility-based** or **learning agent**

---

## 👤 Author

**Emandoyesus Tesfaye**
BSc Software Engineering, Mekelle University

---

## 📄 License

This project is for educational purposes. Add a license of your choice (for example MIT) if you plan to share it publicly.
