# Week 3 - Task 2: Predictive Maintenance & Vibration Signal Analysis

## 🎯 Task Overview
*   **Difficulty**: ⭐⭐⭐ Medium
*   **Estimated Time**: 20-30 minutes
*   **Skills**: Predictive Maintenance, Signal Processing, Root Mean Square (RMS) calculation, Machine Learning Anomaly Detection

Welcome to Task 2! Industrial conveyor motors at AeroCorp are equipped with accelerometers that measure high-frequency casing vibration. When a motor bearing begins to fail, its vibration signal increases in amplitude. We write scripts to analyze these vibration signals and calculate the **Root Mean Square (RMS)** acceleration. If the RMS exceeds a safety threshold, the system flags the motor for predictive maintenance before it breaks down.

However, our predictive maintenance dashboard is failing to flag motors that are literally smoking on the factory floor! 

Alex's note:
*"Hey! I wrote the vibration feature extraction function `predictive_maintenance.py` to calculate RMS. But for some reason, the calculated RMS values are extremely small, and the threshold classifier doesn't detect any anomalies. Please inspect my RMS formula. - Alex"*

---

## 📋 Engineering Background

For a discrete vibration signal $x = [x_1, x_2, \dots, x_N]$ representing acceleration measurements over time:

1.  **Root Mean Square (RMS)**:
    RMS is the statistical measure of the magnitude of a varying quantity. It is calculated by:
    $$RMS = \sqrt{\frac{1}{N} \sum_{i=1}^{N} x_i^2}$$
    *Note: You must square each signal value, calculate the mean of those squares, and then take the square root.*

2.  **Anomaly Detection Threshold**:
    *   If $RMS \ge 5.0 \text{ m/s}^2$, the motor is experiencing high vibration and must be flagged for maintenance (`True`).
    *   Otherwise, it is operating normally (`False`).

---

## 🐛 The Problems in the Code

In `predictive_maintenance.py`, the RMS formula is implemented as:
`rms = math.sqrt(sum(signal) / len(signal))`
This is mathematically incorrect:
*   It calculates the square root of the arithmetic mean of the signal (or average absolute value if absolute values are used), completely skipping the **squaring** step.
*   For alternating signals that cycle around zero (e.g. sine waves), the sum of the raw signal values is close to zero, leading to an artificially low RMS calculation.

---

## ✅ Acceptance Criteria
1.  **Correct the RMS calculation formula** in `calculate_rms()` to square each sample before averaging them.
2.  Verify the predictive maintenance script correctly flags high-vibration anomalies and passes the tests:
    ```bash
    python -m pytest weeks/week_3/task_2/
    ```
