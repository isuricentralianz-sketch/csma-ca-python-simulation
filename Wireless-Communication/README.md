# CSMA/CA Wireless Network Simulation Using Python

## 1. Introduction

### In wireless communication networks, multiple devices often share the same communication channel. When several devices attempt to transmit data simultaneously, their signals may interfere with each other, resulting in packet collisions and unsuccessful transmissions.

### Carrier Sense Multiple Access with Collision Avoidance (CSMA/CA) is a Medium Access Control (MAC) protocol designed to reduce the probability of such collisions.

### Before transmitting, a wireless node senses the communication channel to determine whether it is available. If the channel is busy, the node waits. If the channel is idle, it uses a random backoff period before attempting transmission.

### This project implements a simplified CSMA/CA simulation using Python. The simulation models multiple wireless nodes competing for access to a shared communication channel. It demonstrates channel access, random backoff, collision detection, retransmission, and Binary Exponential Backoff (BEB).

### The main objective is to understand the behaviour of CSMA/CA and investigate how random backoff and contention window adjustment help coordinate transmissions in a shared wireless environment.

## 2. Objectives

### The main objectives of this project are:

To understand the fundamental operation of the CSMA/CA protocol.

To simulate multiple wireless nodes sharing a common communication channel.

To implement random backoff-based channel access.

To demonstrate collision detection when multiple nodes transmit simultaneously.

To implement Binary Exponential Backoff following transmission collisions.

To evaluate simulation performance using successful transmissions, collision events, and idle slots.

3. Background Theory: CSMA/CA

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
