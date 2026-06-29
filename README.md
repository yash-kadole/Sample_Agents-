#  PPC Agent – Intelligent Production Planning & Control

## 📌 Overview

The **PPC (Production Planning & Control) Agent** is an AI-powered scheduling and production optimization system designed for smart manufacturing environments. It generates optimized production schedules by considering manufacturing constraints such as machine availability, operation precedence, processing times, and resource utilization.

This repository is part of a larger **Manufacturing Multi-Agent System**, which consists of:

*  PPC Agent (Scheduling & Planning)
*  Quality Inspection Agent (Computer Vision)
*  Predictive Maintenance Agent
*  Master Orchestrator Agent

The PPC Agent is designed as a modular service that communicates via APIs and returns structured JSON responses for integration with databases, dashboards, and other AI agents.

---

# 🚀 Features

* Flexible Job Shop Scheduling (FJSP)
* Constraint-Based Optimization
* Machine Allocation
* Operation Sequencing
* Makespan Minimization
* JSON-Based Response Generation
* Modular Agent Architecture
* FastAPI Integration Ready
* PostgreSQL Integration Ready
* Future Support for Dynamic Rescheduling

---

# 🏗️ System Architecture

```text
                 ERP / MES / Asprova
                        │
                        ▼
              Manufacturing Orders
                        │
                        ▼
              Data Parsing Module
                        │
                        ▼
             Constraint Builder
                        │
                        ▼
        OR-Tools CP-SAT Optimization
                        │
                        ▼
             Optimized Schedule
                        │
                        ▼
              JSON Response
                        │
                        ▼
                  FastAPI
                        │
                        ▼
                 PostgreSQL
                        │
                        ▼
                  Frontend Dashboard
```

---

# 🔄 Scheduling Workflow

```text
Manufacturing Data
        │
        ▼
Data Parser
        │
        ▼
Job & Machine Objects
        │
        ▼
Constraint Builder
        │
        ▼
CP-SAT Solver
        │
        ▼
Best Schedule
        │
        ▼
Response Builder
        │
        ▼
JSON Output
```

---

# 📂 Project Structure

```text
PPC-Agent/
│
├── scheduling_agent.py
├── parser.py
├── optimizer.py
├── response_builder.py
├── utils.py
├── test_schedule.py
├── requirements.txt
├── README.md
│
├── datasets/
│
├── notebooks/
│
└── outputs/
```

---

# 🛠️ Technologies Used

| Technology        | Purpose                       |
| ----------------- | ----------------------------- |
| Python            | Core Development              |
| OR-Tools (CP-SAT) | Scheduling Optimization       |
| NumPy             | Numerical Operations          |
| Pandas            | Data Processing               |
| JSON              | Data Exchange                 |
| FastAPI           | REST API (Future Integration) |
| PostgreSQL        | Database (Future Integration) |

---

# 📥 Input

The scheduling agent accepts manufacturing jobs in JSON format.

```json
{
  "jobs": [
    {
      "id": 1,
      "operations": [
        {
          "machine": 2,
          "processing_time": 8
        }
      ]
    }
  ]
}
```

---

# 📤 Output

```json
{
  "status": "success",
  "makespan": 127,
  "machine_utilization": {
    "Machine_1": 92.5
  },
  "schedule": [
    {
      "job_id": 1,
      "operation": 1,
      "machine": 2,
      "start": 0,
      "end": 8
    }
  ]
}
```

---

# 🎯 Optimization Objectives

The scheduler is designed to:

* Minimize total makespan
* Reduce machine idle time
* Respect job precedence constraints
* Avoid machine conflicts
* Improve machine utilization
* Generate feasible production schedules

---

# 📈 Current Status

## ✅ Implemented

* Flexible Job Shop Scheduling
* OR-Tools CP-SAT Optimization
* JSON Schedule Generation
* Modular Scheduling Agent

## 🚧 In Progress

* FastAPI Integration
* PostgreSQL Storage
* Live Schedule Updates
* Manufacturing Dashboard

## 🔮 Planned

* AI-Based Demand Forecasting
* Dynamic Rescheduling
* Reinforcement Learning
* Asprova Integration
* Digital Twin Simulation
* Multi-Agent Coordination
* Quality Agent Integration
* Predictive Maintenance Integration

---

# ▶️ Getting Started

## Clone the Repository

```bash
git clone https://github.com/your-username/PPC-Agent.git
cd PPC-Agent
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

## Run the Scheduler

```bash
python test_schedule.py
```

---

# 🔮 Future Architecture

```text
ERP / Asprova
      │
      ▼
Master Orchestrator
      │
 ┌────┼────┐
 ▼    ▼    ▼
PPC Quality Predictive
Agent Agent Maintenance
      │
      ▼
PostgreSQL Database
      │
      ▼
Frontend Dashboard
```

---

# 📚 Research Foundation

This project is based on the following concepts:

* Flexible Job Shop Scheduling Problem (FJSP)
* Constraint Programming (CP)
* OR-Tools CP-SAT Solver
* Manufacturing Resource Optimization
* Intelligent Production Planning

---

# 🎯 Repository Goals

This repository demonstrates:

* Intelligent Production Planning
* AI-Based Scheduling
* Constraint Optimization
* Manufacturing Automation
* Enterprise-Ready Agent Architecture

---

# 🤝 Contributing

Contributions are welcome!

If you'd like to improve the scheduler, optimize algorithms, or add new manufacturing features, feel free to fork the repository and submit a pull request.

---

# 📄 License

This project is licensed under the **MIT License**.

---

# 👨‍💻 Author

**Yash Kadole**

Final Year Engineering Student
AI | Manufacturing Intelligence | Multi-Agent Systems | Production Planning & Control
