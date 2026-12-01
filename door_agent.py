class AutomaticDoorAgent:
    def __init__(self):
        self.door_state = "CLOSED"   # only used as part of the current percept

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
            return "OPEN"            # safety rule: never close on someone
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


# ---------- Simulation ----------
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