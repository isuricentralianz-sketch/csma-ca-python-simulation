
import random

# CSMA/CA simulation parameters
NUM_NODES = 5
CW_MIN = 4
CW_MAX = 32
MAX_RETRIES = 4
TX_DURATION = 3

# Initialize wireless nodes
nodes = []

for i in range(NUM_NODES):
    nodes.append({
        "id": i + 1,
        "backoff": random.randint(0, CW_MIN - 1),
        "cw": CW_MIN,
        "retries": 0,
        "packet": True
    })

time_slot = 0
collisions = 0
successful_transmissions = 0
idle_slots = 0

active_transmission = 0
pending_nodes = []
pending_success = False

print("Starting CSMA/CA simulation...\n")

while any(node["packet"] for node in nodes):

    time_slot += 1

    # Channel is busy
    if active_transmission > 0:
        active_transmission -= 1

        if active_transmission == 0:

            if pending_success:
                node = pending_nodes[0]
                node["packet"] = False
                successful_transmissions += 1
                print(f"Slot {time_slot}: Node {node['id']} received ACK. SUCCESS")

            else:
                print(f"Slot {time_slot}: COLLISION")

                for node in pending_nodes:
                    node["retries"] += 1

                    if node["retries"] > MAX_RETRIES:
                        node["packet"] = False
                        print(f"Node {node['id']} dropped its packet.")
                    else:
                        node["cw"] = min(node["cw"] * 2, CW_MAX)
                        node["backoff"] = random.randint(0, node["cw"] - 1)

            pending_nodes = []

        continue

    # Check which nodes are ready to transmit
    ready_nodes = [
        node for node in nodes
        if node["packet"] and node["backoff"] == 0
    ]

    if len(ready_nodes) == 1:

        pending_nodes = ready_nodes
        pending_success = True
        active_transmission = TX_DURATION

        print(f"Slot {time_slot}: Node {ready_nodes[0]['id']} starts transmission")

    elif len(ready_nodes) > 1:

        collisions += 1
        pending_nodes = ready_nodes
        pending_success = False
        active_transmission = TX_DURATION

        ids = [node["id"] for node in ready_nodes]
        print(f"Slot {time_slot}: Collision between nodes {ids}")

    else:

        # Decrease backoff counters
        for node in nodes:
            if node["packet"] and node["backoff"] > 0:
                node["backoff"] -= 1

        idle_slots += 1

# Display results
print("\n----- SIMULATION RESULTS -----")
print("Successful transmissions:", successful_transmissions)
print("Collisions:", collisions)
print("Idle slots:", idle_slots)
