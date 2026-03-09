# Epidemic Spread Simulation using Cellular Automata

## Overview

This project simulates the spread of an epidemic across a population grid using a **cellular automata model**. Each cell represents an individual that can transition between different states such as healthy, infected, recovered, or deceased.

The simulation includes **intervention strategies** such as vaccination, quarantine, and doctors, allowing comparison of epidemic outcomes under different conditions.

The system visualises the epidemic in real-time using **Python Turtle graphics** and tracks key metrics including infection rate, recovery rate, and fatalities over time using **Matplotlib**.

---

## Demo

![Simulation Demo](outputs/simulation_demo.gif)

---

## Simulation States

Each grid cell can exist in one of the following states:

| State | Meaning |
|------|------|
| H | Healthy |
| D | Diseased |
| R | Recovered |
| V | Vaccinated |
| X | Fatality |
| Q | Quarantined |
| DR | Doctor |

---

## Intervention Strategies

The simulation supports multiple intervention approaches:

### No Intervention
Baseline epidemic spread with no protective measures.

### Vaccination
A percentage of the population is vaccinated and immune to infection.

### Quarantine
Newly infected individuals may be quarantined, preventing them from spreading the disease to neighbours.

### Doctors
Doctor cells can heal neighbouring infected cells with a certain probability and then enter a cooldown period.

---

## Simulation Outputs

The model tracks several epidemic metrics during the simulation:

- Infection rate over time
- Recovery rate
- Fatality rate
- Peak infection level

Example output dashboard:

![Simulation Dashboard](outputs/dashboard.png)

---

## Technologies Used

- Python
- Turtle Graphics
- Matplotlib
- Cellular Automata modelling

---

## How to Run

### Clone the repository

git clone https://github.com/benjmoh/epidemic-cellular-automata-simulation.git

cd epidemic-cellular-automata-simulation


### Install dependencies

pip install -r requirements.txt


### Run the simulation

python epidemic_simulation.py


When prompted, select an intervention strategy:

N/A -> No intervention
V -> Vaccination
Q -> Quarantine
DR -> Doctors


---

## Future Improvements

Potential future improvements include:

- running batch simulations to compare intervention effectiveness
- exporting simulation results to CSV
- adding reproducible random seeds
- refactoring the simulation into modular classes
- visualising multiple intervention strategies side-by-side

---

## Author

Benjamin Mohaci