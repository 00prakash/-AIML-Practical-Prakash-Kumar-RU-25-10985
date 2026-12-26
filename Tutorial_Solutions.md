# Unit 1 - Tutorial Solutions
**Name:** Prakash Kumar | **Roll No:** ERP:RU-25-10985
*Introduction to AI and Intelligent Agents*

---

## Tutorial 1 - Real-world AI applications: Narrow / General / Super AI

| # | Application | What it does | Type | Why |
|---|-------------|--------------|------|-----|
| 1 | Google Maps / Waze route planner | Finds the fastest route using live traffic | **Narrow AI (ANI)** | Excellent at one task (routing); cannot do anything else |
| 2 | Face unlock on a smartphone | Recognises the owner's face | **Narrow AI** | Single perception task |
| 3 | Netflix / YouTube recommendation engine | Predicts what you will want to watch | **Narrow AI** | Pattern-learning on viewing data only |

**General AI (AGI)** - a machine that can learn and perform *any* intellectual task a human can, transferring knowledge between domains. It does **not exist yet**; it remains a research goal.
**Super AI (ASI)** - an intelligence that surpasses the best human minds in every field. Purely hypothetical.

> Key point: every AI system deployed today (including chatbots, self-driving cars and chess engines) is **Narrow AI**.

---

## Tutorial 2 - PEAS description and agent type

### (a) Automated taxi driver
| PEAS | Description |
|------|-------------|
| **P**erformance measure | Safe, legal, fast and comfortable trip, minimum fuel/cost, maximum profit, passenger satisfaction |
| **E**nvironment | Roads, traffic, pedestrians, weather, passengers, traffic signals, other vehicles |
| **A**ctuators | Steering, accelerator, brake, gear, indicators, horn, display/speaker |
| **S**ensors | Cameras, LIDAR/radar, GPS, speedometer, odometer, accelerometer, engine sensors, microphone |

**Agent type: Utility-based agent.** Reaching the destination (goal) is not enough - it must trade off speed, safety, comfort and cost, so it maximises a *utility function*.

### (b) Medical diagnosis system
| PEAS | Description |
|------|-------------|
| **P**erformance measure | Correct diagnosis, patient health outcome, minimum cost of tests, patient safety |
| **E**nvironment | Patient, hospital, doctors, nurses, lab reports, medical history |
| **A**ctuators | Display of questions, tests ordered, diagnosis, treatment recommendations |
| **S**ensors | Keyboard entry of symptoms and answers, lab results, scans, patient records |

**Agent type: Goal-based / Utility-based (knowledge-based) agent.** It reasons over medical knowledge to reach the goal "correct diagnosis"; a utility measure is used to weigh risk and cost of tests.

### Agent types (quick revision)
Simple reflex -> Model-based reflex -> Goal-based -> Utility-based -> Learning agent.

---

## Tutorial 3 - Task environments and the 8-puzzle

### (a) Classification of 3 environments
| Environment | Observable | Deterministic / Stochastic | Static / Dynamic | Discrete / Continuous | Agents |
|-------------|-----------|----------------------------|------------------|-----------------------|--------|
| **Chess** (with clock) | Fully | Deterministic (strategic) | Semi-dynamic (clock) / static | Discrete | Multi |
| **Taxi driving** | Partially | Stochastic | Dynamic | Continuous | Multi |
| **Poker** | Partially (hidden cards) | Stochastic (shuffling) | Static | Discrete | Multi |

### (b) 8-puzzle state space
* **States**: every arrangement of tiles 1-8 and the blank (9!/2 = **181,440** reachable states).
* **Initial state**: any given arrangement.
* **Actions**: move the blank Up, Down, Left or Right.
* **Transition model**: swap the blank with the adjacent tile.
* **Goal test**: tiles in the goal order, e.g. `1 2 3 / 4 5 6 / 7 8 _`.
* **Path cost**: 1 per move.

State-space tree from the start state (blank in the centre):

```
                    1 2 3
                    4 _ 6          <- START
                    7 5 8
        ________________|________________________
        |          |            |                |
       Up        Down         Left            Right
     1 _ 3       1 2 3        1 2 3           1 2 3
     4 2 6       4 5 6        _ 4 6           4 6 _
     7 5 8       7 _ 8        7 5 8           7 5 8
                 / | \
              Left Right (Up = start, pruned)
```
Run `python T03_8puzzle_state_space.py` to print the tree to any depth.
