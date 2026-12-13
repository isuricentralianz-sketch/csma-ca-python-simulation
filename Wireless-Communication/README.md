# CSMA/CA Wireless Network Simulation Using Python

## 1. Introduction

In wireless communication networks, multiple devices often share the same communication channel. When several devices attempt to transmit data simultaneously, their signals may interfere with each other, resulting in packet collisions and unsuccessful transmissions.

 Carrier Sense Multiple Access with Collision Avoidance (CSMA/CA) is a Medium Access Control (MAC) protocol designed to reduce the probability of such collisions.

Before transmitting, a wireless node senses the communication channel to determine whether it is available. If the channel is busy, the node waits. If the channel is idle, it uses a random backoff period before attempting transmission.

This project implements a simplified CSMA/CA simulation using Python. The simulation models multiple wireless nodes competing for access to a shared communication channel. It demonstrates channel access, random backoff, collision detection, retransmission, and Binary Exponential Backoff (BEB).

The main objective is to understand the behaviour of CSMA/CA and investigate how random backoff and contention window adjustment help coordinate transmissions in a shared wireless environment.

## 2. Objectives

### The main objectives of this project are:

To understand the fundamental operation of the CSMA/CA protocol.

To simulate multiple wireless nodes sharing a common communication channel.

To implement random backoff-based channel access.

To demonstrate collision detection when multiple nodes transmit simultaneously.

To implement Binary Exponential Backoff following transmission collisions.

To evaluate simulation performance using successful transmissions, collision events, and idle slots.

## 3. Background Theory: CSMA/CA

CSMA/CA is a channel access mechanism used in wireless communication networks.

It follows three main principles:

Carrier Sense: Before transmitting, a node checks whether the wireless channel is busy or idle.

Multiple Access: Multiple nodes share the same communication medium and compete for channel access.

Collision Avoidance: Nodes use random backoff periods to reduce the probability of simultaneous transmissions.

3.1 Random Backoff Mechanism

When the channel is available, a node waits for a randomly selected number of backoff slots before attempting transmission.

The random backoff counter is selected from:

[
Backoff = Random(0,CW-1)
]

where:

Backoff = randomly selected waiting slots.

CW = contention window size.

A Contention Window (CW) is a range of possible random backoff values from which a wireless node selects its waiting time before attempting to transmit.

3.2 Binary Exponential Backoff (BEB)

When a collision occurs, the contention window is increased to reduce the probability of repeated collisions.

The contention window update is:

[
CW_{new}=\min(2CW_{current},CW_{max})
]

After increasing the contention window, a new random backoff value is selected.



### Contention Window (CW) Growth

For example, with an initial contention window of 4 and a maximum value of 32:

| Collision Stage | Contention Window (CW) | Backoff Range |
|:----------------|----------------------:|:-------------:|
| Initial         | 4                     | 0–3           |
| After 1st collision | 8                  | 0–7           |
| After 2nd collision | 16                 | 0–15          |
| After 3rd collision | 32                 | 0–31          |


Increasing the contention window provides a wider range of waiting periods and helps reduce repeated simultaneous transmission attempts.



## 4. Simulation Environment and Parameters

The simulation was developed using Python and its built-in random library.


### 4.1 Simulation Parameters

The following parameters define the simulation environment:

   | Parameter       | Value         | Description |
|:---|---:|:---|
| Number of nodes     | 5            | Wireless nodes sharing the channel |
| Minimum contention window | 4      |  Initial contention window |
| Maximum contention window | 32     | Maximum allowed contention window |
| Maximum retries | 4                |   Configured retry threshold |
| Transmission duration | 3 slots    | Simulated transmission duration |

Each wireless node is initialized with one packet to transmit. The initial backoff counter is generated randomly.

### 4.2 Node Initialization

Each node is represented using a Python dictionary containing:

Node ID

Backoff counter

Contention window

Number of retries

Packet transmission status

This structure allows the simulation to maintain and update the individual state of each wireless node.

## 5. Algorithm and Flowchart

### 5.1 CSMA/CA Algorithm

The simulation follows these steps:

Initialize the simulation parameters.

Create five wireless nodes.

Assign each node a random initial backoff counter.

Check whether a transmission is currently in progress.

If the channel is busy, wait until the transmission period finishes.

If the channel is idle, identify nodes whose backoff counters have reached zero.

If no nodes are ready, decrease the backoff counters.

If only one node is ready, start its transmission.

If multiple nodes are ready simultaneously, register a collision.

Following a collision, increase the retry counter and contention window.

Generate new random backoff values for the affected nodes.

Drop packets when the configured retry threshold is exceeded.

Mark successful packets as transmitted after the simulated ACK.

Continue until all packets are processed.

Display the final simulation statistics.

The following flowchart illustrates the logical operation of the CSMA/CA simulation.

### 5.2 Flowchart

<img width="3030" height="2388" alt="mermaid-diagram" src="https://github.com/user-attachments/assets/bbd9f693-cd65-4202-898b-9f25f737f3b8" />

## 6. Python Code Implementation

The simulation is implemented in a Python script named csma_ca.py.

### 6.1 Importing the Required Library

import random

The random library is used to generate random backoff counters for wireless nodes.

### 6.2 Defining Simulation Parameters

NUM_NODES = 5
CW_MIN = 4
CW_MAX = 32
MAX_RETRIES = 4
TX_DURATION = 3

These variables define the simulation environment, including the number of nodes, contention window limits, retry threshold, and transmission duration.

### 6.3 Initializing Wireless Nodes

nodes = []

for i in range(NUM_NODES):
    nodes.append({
        "id": i + 1,
        "backoff": random.randint(0, CW_MIN - 1),
        "cw": CW_MIN,
        "retries": 0,
        "packet": True
    })

A list of wireless nodes is created. Each node is assigned a unique ID, random backoff counter, initial contention window, retry counter, and pending packet status.

### 6.4 Channel Access and Collision Detection

ready_nodes = [
    node for node in nodes
    if node["packet"] and node["backoff"] == 0
]

if len(ready_nodes) == 1:

    pending_nodes = ready_nodes
    pending_success = True
    active_transmission = TX_DURATION

elif len(ready_nodes) > 1:

    collisions += 1
    pending_nodes = ready_nodes
    pending_success = False
    active_transmission = TX_DURATION

The simulation identifies nodes that have completed their backoff periods.

If one node is ready, it starts transmission.

If multiple nodes are ready simultaneously, a collision is registered.

If no node is ready, the backoff counters are decreased during an idle slot.

### 6.5 Binary Exponential Backoff Implementation

node["cw"] = min(node["cw"] * 2, CW_MAX)

node["backoff"] = random.randint(
    0, node["cw"] - 1
)

Following a collision, the contention window is doubled, subject to the maximum contention window limit. A new random backoff counter is then generated.

### 6.6 Successful Transmission and ACK

if pending_success:
    node = pending_nodes[0]
    node["packet"] = False
    successful_transmissions += 1

When a transmission is completed successfully, the corresponding packet is marked as transmitted and the successful transmission counter is incremented.

The ACK in this implementation is simulated by the program rather than exchanged over an actual wireless link.

### 6.7 Performance Statistics

print("Successful transmissions:", successful_transmissions)
print("Collisions:", collisions)
print("Idle slots:", idle_slots)

At the end of the simulation, the program displays the total number of successful transmissions, collisions, and idle slots.

## 7. Simulation Execution and Results

The Python program was executed using Visual Studio Code.

The simulation was performed with five wireless nodes, each having one packet to transmit.

### 7.1 Observed Simulation Output

The following output was obtained during one execution:

Starting CSMA/CA simulation...

Slot 1: Node 2 starts transmission
Slot 4: Node 2 received ACK. SUCCESS
Slot 7: Node 5 starts transmission
Slot 10: Node 5 received ACK. SUCCESS
Slot 12: Collision between nodes [1, 3, 4]
Slot 15: COLLISION
Slot 17: Collision between nodes [3, 4]
Slot 20: COLLISION
Slot 22: Node 1 starts transmission
Slot 25: Node 1 received ACK. SUCCESS
Slot 31: Node 4 starts transmission
Slot 34: Node 4 received ACK. SUCCESS
Slot 42: Node 3 starts transmission
Slot 45: Node 3 received ACK. SUCCESS

----- SIMULATION RESULTS -----
Successful transmissions: 5
Collisions: 2
Idle slots: 17

### 7.2 Analysis of Observed Events

Event 1: Successful transmission by Node 2

At Slot 1, Node 2 obtained access to the channel and started transmitting. The transmission completed after the configured transmission duration, and the simulation registered a successful ACK at Slot 4.

Event 2: Successful transmission by Node 5

At Slot 7, Node 5 accessed the channel and started transmission. The simulated ACK was received at Slot 10, indicating successful completion.

Event 3: First collision involving three nodes

At Slot 12, Nodes 1, 3, and 4 attempted to access the channel simultaneously. Since multiple nodes attempted transmission at the same time, a collision was detected.

The simulation increased the contention windows and generated new random backoff counters for the affected nodes.

Event 4: Second collision involving two nodes

At Slot 17, Nodes 3 and 4 attempted transmission simultaneously, resulting in another collision. Their contention windows were increased again, and new backoff periods were assigned.

Event 5: Successful retransmissions

Following the backoff process, Node 1 successfully transmitted at Slot 22, Node 4 at Slot 31, and Node 3 at Slot 42.

Eventually, all five nodes completed their packet transmissions successfully.

The collision completion messages at Slots 15 and 20 indicate the end of the corresponding simulated collision periods. They do not represent additional collision events.


## 7. Simulation Execution and Results

The Python program was executed using Visual Studio Code.

The simulation was performed with five wireless nodes, each having one packet to transmit.

### 7.1 Observed Simulation Output

The following output was obtained during one execution:


<img width="249" height="278" alt="image" src="https://github.com/user-attachments/assets/00d0b389-2550-4cb8-a746-714a6d798262" />


Starting CSMA/CA simulation...

Slot 1: Node 2 starts transmission
Slot 4: Node 2 received ACK. SUCCESS
Slot 7: Node 5 starts transmission
Slot 10: Node 5 received ACK. SUCCESS
Slot 12: Collision between nodes [1, 3, 4]
Slot 15: COLLISION
Slot 17: Collision between nodes [3, 4]
Slot 20: COLLISION
Slot 22: Node 1 starts transmission
Slot 25: Node 1 received ACK. SUCCESS
Slot 31: Node 4 starts transmission
Slot 34: Node 4 received ACK. SUCCESS
Slot 42: Node 3 starts transmission
Slot 45: Node 3 received ACK. SUCCESS

----- SIMULATION RESULTS -----
Successful transmissions: 5
Collisions: 2
Idle slots: 17

### 7.2 Analysis of Observed Events

Event 1: Successful transmission by Node 2

At Slot 1, Node 2 obtained access to the channel and started transmitting. The transmission completed after the configured transmission duration, and the simulation registered a successful ACK at Slot 4.

Event 2: Successful transmission by Node 5

At Slot 7, Node 5 accessed the channel and started transmission. The simulated ACK was received at Slot 10, indicating successful completion.

Event 3: First collision involving three nodes

At Slot 12, Nodes 1, 3, and 4 attempted to access the channel simultaneously. Since multiple nodes attempted transmission at the same time, a collision was detected.

The simulation increased the contention windows and generated new random backoff counters for the affected nodes.

Event 4: Second collision involving two nodes

At Slot 17, Nodes 3 and 4 attempted transmission simultaneously, resulting in another collision. Their contention windows were increased again, and new backoff periods were assigned.

Event 5: Successful retransmissions

Following the backoff process, Node 1 successfully transmitted at Slot 22, Node 4 at Slot 31, and Node 3 at Slot 42.

Eventually, all five nodes completed their packet transmissions successfully.

The collision completion messages at Slots 15 and 20 indicate the end of the corresponding simulated collision periods. They do not represent additional collision events.

8. Performance Analysis


### 8.1 Summary of Simulation Results

The following table summarizes the results obtained from one simulation execution.

| Performance Metric        | Result |
|---------------------------|-------:|
| Number of wireless nodes  | 5      |
| Total generated packets   | 5      |
| Successful transmissions  | 5      |
| Collision events          | 2      |
| Idle slots                | 17     |
| Packet delivery ratio     | 100%   |

## 9 Discussion

The simulation demonstrates the basic operation of CSMA/CA in a shared wireless communication environment.

The results illustrate that random backoff can help coordinate channel access among multiple nodes. When collisions occur, increasing the contention window provides a wider range of waiting periods and reduces the likelihood of repeated collisions.

All five packets were successfully transmitted in the observed execution, resulting in a packet delivery ratio of 100%.

However, the simulation also introduces idle slots due to random waiting periods. This highlights a fundamental trade-off in contention-based channel access: reducing collision probability may increase channel waiting time.

The results represent only one simulation execution. Since backoff counters are randomly generated, different executions may produce different collision counts, idle slots, and transmission sequences

   








