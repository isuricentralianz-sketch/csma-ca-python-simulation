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

4.2 Node Initialization

Each node is represented using a Python dictionary containing:

Node ID

Backoff counter

Contention window

Number of retries

Packet transmission status

This structure allows the simulation to maintain and update the individual state of each wireless node.

5. Algorithm and Flowchart

5.1 CSMA/CA Algorithm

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

```mermaid
flowchart TD
    A([Start]) --> B[Initialize simulation parameters]
    B --> C[Initialize wireless nodes]
    C --> D[Generate random backoff counters]
    D --> E{Any pending packets?}
    E -->|No| F[Display simulation statistics]
    F --> G([End])
    E -->|Yes| H{Transmission in progress?}
    H -->|Yes| I[Wait for transmission to finish]
    I --> E
    H -->|No| J[Identify nodes with zero backoff]
    J --> K{Number of ready nodes?}
    K -->|Zero| L[Decrease backoff counters]
    L --> E
    K -->|One| M[Start transmission]
    M --> N[Complete transmission and simulate ACK]
    N --> O[Mark packet as successful]
    O --> E
    K -->|Multiple| P[Register collision]
    P --> Q[Increase retry counters]
    Q --> R{Retry threshold exceeded?}
    R -->|Yes| S[Drop packet]
    R -->|No| T[Increase contention window]
    T --> U[Generate new random backoff]
    U --> E
    S --> E
```







