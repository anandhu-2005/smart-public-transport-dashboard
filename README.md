# Smart Public Transport & Route Optimization System

> **An Object-Oriented Graph Routing Engine & UN SDG 11 / 13 Climate Impact Analytics Platform**

---

## 1. Executive Overview

SmartTransit is a multi-modal urban transit modeling and decision-support platform designed to solve the hidden costs of daily city commuting: travel delay, unexpected transit costs, and unchecked greenhouse gas emissions.

Built with a pure Python object-oriented backend and an obsidian-aesthetic, zero-dependency web dashboard, SmartTransit models city transit networks as weighted directed graphs. It calculates provably optimal journeys using **Dijkstra's Shortest Path Algorithm** and benchmarks real-world carbon emissions against private combustion vehicles, translating abstract emission numbers into human-scale environmental savings.

---

## 2. Key Features

- **Multi-Modal Network Topology**: Models discrete public transit modes—Metro Rail (Electric), Electric City Buses (EV), Standard Diesel Buses, and Auto-Rickshaws / Cabs.
- **Simultaneous Multi-Criteria Optimization**: Computes and contrasts 4 distinct passenger priorities on demand:
  1. **Fastest Route**: Minimizes total travel duration in minutes.
  2. **Cheapest Route**: Minimizes out-of-pocket ticket expenses in rupees.
  3. **Shortest Route**: Minimizes physical geographic distance in kilometers.
  4. **Eco-Choice Route**: Minimizes cumulative carbon dioxide emissions in grams.
- **Climate Science & UN SDG Analytics**:
  - **UN SDG 13 (Climate Action)**: Quantifies exact emission savings against a standard private automobile benchmark (170g CO₂/passenger-km).
  - **UN SDG 11 (Sustainable Cities & Communities)**: Evaluates Target 11.2 transit accessibility and fare affordability.
  - **Tangible Carbon Equivalents**: Translates gram savings into equivalent days of mature tree carbon absorption and smartphone battery recharge cycles.
- **Single-Screen Web Console**: Modern obsidian and gold interface with a 60 FPS HTML5 canvas for route visualization, real-time wave animation, and drag-and-drop network inspection.
- **Zero Framework Bloat**: Powered entirely by the Python standard library (`http.server`, `heapq`, `json`, `urllib`).

---

## 3. Mathematical Foundations & Routing Mechanics

### 3.1 Network Graph Model
The transit system is represented as a directed, weighted multi-graph:
$$\mathcal{G} = (\mathcal{V}, \mathcal{E})$$
Where:
- $\mathcal{V} = \{s_1, s_2, \dots, s_n\}$ represents public transit stops and stations.
- $\mathcal{E} = \{e_1, e_2, \dots, e_m\}$ represents route segments connecting stops, where each directed edge $e = (u, v, d, m)$ contains an origin $u$, destination $v$, distance $d$ in kilometers, and a vehicle mode $m$.

### 3.2 Parametric Vehicle Fleet Dynamics
Each vehicle mode $m$ is characterized by empirical operational attributes:
- Average operational velocity: $v_m$ (km/h)
- Monetary base fare rate: $r_m$ (₹/km)
- Carbon emission factor: $f_m$ (grams CO₂ per passenger-km)

For any segment $e = (u, v, d, m)$:
$$\text{Travel Time: } T(e) = \left( \frac{d}{v_m} \right) \times 60 \quad (\text{minutes})$$
$$\text{Fare Cost: } C(e) = \max\left(10.0, \, d \times r_m\right) \quad (\text{₹})$$
$$\text{Emissions: } E(e) = d \times f_m \quad (\text{g CO}_2)$$

### 3.3 Fleet Calibration Values
| Vehicle Mode | Type | Emission Factor ($f_m$) | Fare Rate ($r_m$) | Average Speed ($v_m$) |
|---|---|---|---|---|
| **Metro Rail** | Electric Rail | $28.0\text{ g/km}$ | ₹$3.0\text{ /km}$ | $50.0\text{ km/h}$ |
| **Electric City Bus** | Battery Electric (EV) | $22.0\text{ g/km}$ | ₹$2.5\text{ /km}$ | $30.0\text{ km/h}$ |
| **Standard Diesel Bus** | Combustion Bus | $85.0\text{ g/km}$ | ₹$2.0\text{ /km}$ | $25.0\text{ km/h}$ |
| **Auto-Rickshaw / Cab** | Light Motor Vehicle | $115.0\text{ g/km}$ | ₹$8.0\text{ /km}$ | $35.0\text{ km/h}$ |

### 3.4 Dijkstra's Optimization Formulation
To determine the optimal journey $\mathcal{P}^* = \langle e_1, e_2, \dots, e_k \rangle$ from origin $s_{\text{start}}$ to destination $s_{\text{target}}$, the cost function $W(e)$ is selected based on the user's optimization criterion:

$$W(e) = \begin{cases}
T(e) & \text{if criterion} = \text{"time"} \\
C(e) & \text{if criterion} = \text{"fare"} \\
d & \text{if criterion} = \text{"distance"} \\
E(e) & \text{if criterion} = \text{"co2"}
\end{cases}$$

The objective is to minimize cumulative edge weight:
$$\min_{\mathcal{P}} \sum_{e \in \mathcal{P}} W(e)$$

Using an adjacency list and a binary min-heap priority queue (`heapq`), the algorithm executes with guaranteed time complexity:
$$\mathcal{O}\left((|\mathcal{V}| + |\mathcal{E}|) \log |\mathcal{V}|\right)$$

---

## 4. Sustainability & UN SDG Impact Modeling

### 4.1 Private Automobile Baseline Comparison
The environmental performance of each journey is compared against a private combustion car baseline ($f_{\text{car}} = 170\text{ g CO}_2/\text{km}$):
$$\text{Car Baseline Emissions: } E_{\text{car}} = \left( \sum_{e \in \mathcal{P}^*} d(e) \right) \times 170\text{ g}$$
$$\text{Public Transit Emissions: } E_{\text{transit}} = \sum_{e \in \mathcal{P}^*} E(e)$$
$$\text{CO}_2\text{ Reduction Percentage: } \Delta E_{\%} = \left( \frac{E_{\text{car}} - E_{\text{transit}}}{E_{\text{car}}} \right) \times 100\%$$

*Efficient multi-modal journeys across the network routinely achieve 60% to 85% reductions in CO₂ emissions.*

### 4.2 Human-Scale Environmental Equivalents
To make abstract gram figures understandable, the platform translates saved grams $\Delta E_{\text{grams}} = E_{\text{car}} - E_{\text{transit}}$ into relatable physical gains:
- **Mature Urban Tree Carbon Absorption**:
  $$\text{Tree Absorption Days} = \frac{\Delta E_{\text{grams}}}{59.72\text{ g/day}}$$
  *(Based on an average mature deciduous tree absorbing ~21.8 kg CO₂ per year).*
- **Smartphone Battery Recharges Saved**:
  $$\text{Smartphone Charges} = \frac{\Delta E_{\text{grams}}}{8.22\text{ g/charge}}$$
  *(Derived from EPA standard mobile device charging lifecycle emissions).*

### 4.3 UN SDG Alignment
- **SDG 13.2 (Climate Action)**: Integrates greenhouse gas impact directly into commuter decision-making, providing measurable reduction data per trip.
- **SDG 11.2 (Sustainable Transport)**: Evaluates accessibility and fare affordability relative to per-kilometer journey distance to ensure low-carbon transit is economically inclusive.

---

## 5. System Architecture & Directory Structure

```
PP/
│
├── server.py                   # Lightweight HTTP server & JSON REST API endpoints
├── smart_transport_system.py   # Core OOP models, Dijkstra engine & SDG evaluators
├── setup.py                    # Automated machine setup and verification script
├── generate_pptx.py            # High-impact 16:9 presentation deck builder
├── SmartTransit_Presentation.pptx    # Official 10-slide executive presentation
├── presentation_deck.md        # Formatted presentation notes & speaker copy
│
└── static/                     # Web dashboard assets (HTML5 / Vanilla CSS / JS)
    ├── index.html              # Single-screen dashboard shell & layout
    ├── style.css               # Obsidian & Gold theme design tokens
    └── app.js                  # Canvas renderer, route solver client & live animations
```

---

## 6. Quick Start & Installation

### Option A: Automated One-Step Setup (Recommended)
Run the automated setup script to verify your Python environment, install optional presentation tools, and validate the routing engine:
```bash
python setup.py
```

### Option B: Direct Launch
Since SmartTransit uses the Python standard library, you can start the application immediately:
```bash
# 1. Launch the server (runs on port 5000 by default)
python server.py 5000

# 2. Open your web browser
http://localhost:5000
```

### Option C: Windows Batch Shortcut
Double-click `run_ui.bat` or run:
```cmd
run_ui.bat
```

---

## 7. REST API Reference

| Endpoint | Method | Description | Payload Example |
|---|---|---|---|
| `/api/network` | `GET` | Fetches the full network topology (stops, links, fleet catalog) | *None* |
| `/api/route` | `POST` | Computes optimal route for a specific criterion | `{"origin": "S1", "destination": "S6", "criteria": "time"}` |
| `/api/compare` | `POST` | Simultaneously evaluates all 4 criteria (Fastest, Cheapest, Shortest, Eco) | `{"origin": "S1", "destination": "S6"}` |
| `/api/connections` | `POST` | Dynamically establishes a new link between two stations | `{"from_id": "S1", "to_id": "S4", "distance_km": 6.5, "vehicle_id": "V1"}` |
| `/api/reset` | `GET` | Restores network to the default 6-station prototype topology | *None* |

---

## 8. License & Academic Attribution
Developed as an applied demonstration of **Object-Oriented Programming (OOP)**, **Graph Theory (Dijkstra's Shortest Path Algorithm)**, and **Sustainable Transport Engineering** aligning with **UN SDGs 11 & 13**.
