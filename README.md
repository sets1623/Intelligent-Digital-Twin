# 🚀 Intelligent Digital Twin for Root Cause Analysis and Performance Degradation Detection in an Electric Vehicle Powertrain

---

## 📌 Project Overview

This project presents a **physics-based intelligent digital twin** of an Electric Vehicle (EV) powertrain.

The system models:

- Battery dynamics  
- Motor dynamics  
- Vehicle longitudinal behavior  

It incorporates:

- Performance degradation modeling  
- Controlled fault injection  
- Automatic Root Cause Analysis (RCA)  
- Digital twin–based anomaly detection  

The entire system is implemented in **pure Python (no MATLAB)**.

---

## 🗂️ Project Structure
       ev twin/
│
├── core/
│ ├── battery.py
│ ├── motor.py
│ └── vehicle.py
│
├── degradation/
│
├── faults/
│
├── diagnostics/
│
├── twin/
│
├── simulation/
│ └── run_simulation.py
│
├── README.md
└── .gitignore


---

## 🚀 Key Features

- ✅ Physics-based EV powertrain modeling  
- ✅ Battery aging and degradation modeling  
- ✅ Controlled fault injection system  
- ✅ Automatic Root Cause Analysis (RCA)  
- ✅ Digital twin comparison (healthy vs degraded system)  
- ✅ Automatic anomaly detection and alert generation  
- ✅ Fully implemented in Python  

---

## 🛠️ Technologies Used

- Python 3  
- NumPy  
- Matplotlib  

---

## ▶️ How to Run

Make sure Python is installed, then run:

```bash
python simulation/run_simulation.py

📊 Outputs

The simulation generates:

Battery voltage vs time

Motor torque vs time

Vehicle speed vs time

Battery resistance evolution

Fault injection alerts

Root cause analysis report

Digital twin anomaly detection alerts
