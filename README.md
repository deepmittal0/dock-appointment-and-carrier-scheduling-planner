# Dock Appointment and Carrier Scheduling Planner

![Project illustration](assets/project-illustration.jpg)

Detect overlapping carrier appointments and propose conflict-free forward shifts on the assigned dock.

## Problem and solution
Dock conflicts cause delays. Appointments are represented as half-open intervals in minutes since midnight. A deterministic greedy scheduler preserves duration and avoids double-booking.

```mermaid
flowchart LR
 A[Bookings] --> B[Interval validation]
 B --> C[Overlap calculation]
 C --> D[Greedy rescheduling]
 D --> E[CSV report]
```

## Quick start
```bash
python dock_scheduler.py
python -m unittest discover -s tests
```

Output: `reports/rescheduled.csv`. Python 3.11+; standard library only.

## Limitations
Synthetic bookings only. The scheduler does not optimize carrier preferences, dock operating hours or travel constraints. Gantt chart export is a future enhancement.
