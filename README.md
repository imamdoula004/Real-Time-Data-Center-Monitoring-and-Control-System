# Data Center Power Control System Simulation

A Python-based simulation of a data center power control system that models key components, predicts issues, and optimizes power usage for lowest carbon footprint.

---

## Overview

This project simulates a data center with the following components:

- Utility Power Grid A & B  
- Building Transformer  
- AC Switchgear  
- UPS Rack  
- Power Distribution Rack (PDU)  
- IT Equipment Rack  
- Cooling Equipment  

The simulation includes:

- Random failures and degradations of components  
- Carbon footprint tracking per tick  
- Predictive optimization of power sources (Grid A/B, UPS, PDU) to minimize carbon emissions  
- AI-like diagnostic reporting after simulation ticks  

This system is intended as a **research and development tool** for understanding energy efficiency and carbon optimization in data centers.

---

## Features

- **Predictive AI diagnostics**: Identifies potential issues in components or IT equipment.  
- **Automatic power source optimization**: Chooses the most efficient and lowest-carbon power source available.  
- **Carbon footprint tracking**: Calculates carbon emissions based on power source and usage.  
- **Component simulation**: Models degradation, random failures, and power consumption of IT and cooling equipment.  
- **Controlled simulation ticks**: Run simulation in fixed tick intervals for testing or demonstration.

---

## Requirements

- Python 3.8+  
- No external libraries required for the base simulation  

---

## Usage

1. Clone the repository
2. Run the simulation:
   ```
   python main.py
   ```
   The simulation runs for 5 ticks per session and displays:

3. Component statuses
      - IT rack offline servers
      - Efficiency score
      - Current power source
      - Total carbon footprint
      - Predictive AI diagnostic report


## Future Enhancements

- Integration with real language models (GPT-3/GPT-4) for dynamic AI interaction
- Real-time monitoring and visualization dashboards
- Dynamic server load balancing for further carbon optimization
- Multi-session simulations with logging for historical analysis


## License

MIT License

---

## 📜 Proprietary Copyright & Commercial Rights Notice

> [!IMPORTANT]
> **Copyright © 2026 Imam Ud Doula (imamshadin004@gmail.com). All Rights Reserved.**
> 
> **CONFIDENTIAL & PROPRIETARY INTELLECTUAL PROPERTY.**
> 
> This software, its architecture, algorithms, and associated assets are the exclusive intellectual property of **Imam Ud Doula**.
> Unauthorized copying, replication, redistribution, or commercial deployment is strictly prohibited without prior written permission. Contact: `imamshadin004@gmail.com`.
