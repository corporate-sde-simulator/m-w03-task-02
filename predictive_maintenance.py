"""
Vibration Signal Processing & Predictive Maintenance Module
Designed for AeroCorp Industrial Motor Bearing Monitoring

BUG ALERT: The RMS calculation fails to square individual signal samples, 
causing the predictive maintenance checks to miss severe motor vibrations.
"""

import math

def calculate_rms(signal):
    """
    Calculates the Root Mean Square (RMS) of a vibration signal.

    Parameters:
    signal (list of float): Acceleration samples (m/s^2).

    Returns:
    float: Calculated RMS value.
    """
    n = len(signal)
    if n == 0:
        return 0.0

    # 🐛 BUG: Missing squaring of individual samples.
    # Current code takes the square root of the average absolute value.
    # Correct formula: RMS = sqrt( sum(x^2) / n )
    abs_average = sum(abs(x) for x in signal) / n
    rms = math.sqrt(abs_average)
    
    return rms


def classify_motor_bearing_health(signal, threshold=5.0):
    """
    Analyzes motor vibration and decides if a service alarm should be triggered.

    Parameters:
    signal (list of float): Acceleration sensor data over time.
    threshold (float): Safe RMS limit in m/s^2 (default 5.0).

    Returns:
    bool: True if an anomaly is detected (needs service), False if normal.
    """
    rms = calculate_rms(signal)
    return rms >= threshold
