# Choose Your Own Adventure — STARSHIP RUN
# 5 scenes. Two options each time. Any input not "1" or "2" ends the game.
# Uses: variables, input(), print(), for loops, conditionals, boolean operators
# Extra credit: defines and calls two functions (one with parameters)


# ----- variables + prompts (lists hold scene text) -----
BRIDGE = [
    "SCENE 1 — BRIDGE:\nAlarms scream across the command deck of the Eclipse. "
    "You jolt awake in your command chair as sparks leap from shattered consoles. "
    "The navigation core is offline, and the ship drifts toward a nearby ion storm.",
    "What do you do?\n1 - Grab the toolbox and leave the bridge\n2 - Try to repair the sparking console\n"
]

CORRIDOR = [
    "SCENE 2 — CORRIDOR:\nEmergency lights strobe red through the smoke-filled hallways. "
    "Your comms crackle with fragments of messages from the crew deck. "
    "To the left, the corridor is caved in; to the right, power readings look stable.",
    "Choose:\n1 - Go left\n2 - Go right\n"
]

ENGINEERING = [
    "SCENE 3 — ENGINEERING:\nThe reactor chamber hums dangerously. "
    "Coolant sprays from a ruptured pipe, and you spot a maintenance hatch leading into the service tunnels.",
    "What now?\n1 - Open the maintenance hatch\n2 - Check the reactor housing\n"
]

TUNNELS = [
    "SCENE 4 — SERVICE TUNNELS:\nYou crawl through flickering metal ducts. "
    "The vibrations of the failing reactor echo all around. Two routes split ahead.",
    "Pick a route:\n1 - Take the higher duct\n2 - Take the lower duct\n"
]

PODS = [
    "SCENE 5 — ESCAPE POD BAY:\nYou reach the evacuation deck. Two pods remain—"
    "one hums with life support online, the other sits dark and silent. "
    "The ship shudders as the ion storm engulfs it.",
    "Final choice:\n1 - Enter the humming pod\n2 - Inspect the silent pod\n"
]

# ----- helper functions (extra credit) -----
def print_scene(scene_title, scene_prompt):
    """Shows each scene's text and prompt (function with parameters)."""
    print(scene_title)
    return input(scene_prompt).strip()

def game_over(reason):
    """Ends the game with a message (simple defined + called function)."""
    print(reason)
    print("Game over.")
    quit()

# ----- main game flow -----
def main():
    print("""WELCOME TO STARSHIP RUN
You are Captain Nova of the exploration vessel *Eclipse*. 
A routine survey mission turned into a disaster when a stray ion storm crippled your ship. 
The crew has evacuated, leaving you to fight through failing systems and escape before the reactor overloads.
Make careful choices to reach safety. Type 1 or 2 each time.\n""")

    # scene 1 (1 continues)
    c1 = print_scene(BRIDGE[0], BRIDGE[1])
    if c1 == "1":
        print("You grab the toolbox and bolt into the corridor, smoke trailing behind.")
    elif c1 == "2":
        game_over("The console flashes white—then explodes in your face.")
    else:
        game_over("You freeze as fire rolls across the bridge.")

    # simple pacing loop (for loop requirement)
    print("\nYou sprint down the hall...")
    for step in ["Step", "Step", "Step"]:
        print(step)

    # scene 2 (2 continues)
    c2 = print_scene(CORRIDOR[0], CORRIDOR[1])
    if c2 == "2":
        print("You take the powered route on the right toward Engineering.")
    elif c2 == "1":
        game_over("The collapsed corridor caves in behind you.")
    else:
        game_over("You stumble into a dead section of the ship.")

    # scene 3 (1 continues)
    c3 = print_scene(ENGINEERING[0], ENGINEERING[1])
    if c3 == "1":
        print("You drop through the hatch into the narrow tunnels below.")
    elif c3 == "2":
        game_over("The reactor surges to critical while you stand too close.")
    else:
        game_over("You hesitate and the chamber detonates.")

    # scene 4 (2 continues)
    c4 = print_scene(TUNNELS[0], TUNNELS[1])
    if c4 == "2":
        print("You crawl through the lower duct toward a dim light ahead.")
    elif c4 == "1":
        game_over("The upper duct collapses as pressure builds.")
    else:
        game_over("You lose your bearings in the maze of tunnels.")

    # scene 5 (2 wins — variation)
    c5 = print_scene(PODS[0], PODS[1])
    if c5 == "2":
        diagnostics_ok = True
        hatch_sealed = True
        if diagnostics_ok and hatch_sealed:
            print("Diagnostics green. Hatch locked and sealed tight.")
        print("\nLaunching sequence:")
        for n in range(3, 0, -1):  # second for loop (countdown)
            print(n)
        print("Ignition! The pod launches just as the Eclipse is consumed by the storm. You survive!")
    elif c5 == "1":
        game_over("A hidden short sparks in the humming pod’s wiring, frying the controls.")
    else:
        game_over("You hesitate too long as the ship is torn apart.")

# ----- task + function call -----
if __name__ == "__main__":
    main()
