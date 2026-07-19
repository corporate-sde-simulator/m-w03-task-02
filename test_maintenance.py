import pytest
from weeks.week_3.task_2.predictive_maintenance import calculate_rms, classify_motor_bearing_health

def test_stable_motor_vibration():
    # Low-amplitude vibration: signal alternating around 1.0 m/s^2
    signal = [1.0, -1.0, 1.0, -1.0, 1.0, -1.0]
    
    rms = calculate_rms(signal)
    # Expected RMS = sqrt( (1^2 + (-1)^2 ... ) / 6 ) = sqrt(6/6) = 1.0 m/s^2
    assert rms == pytest.approx(1.0, abs=0.01)
    
    # Under threshold (5.0) -> should be False (healthy)
    assert not classify_motor_bearing_health(signal, threshold=5.0)

def test_failing_motor_vibration_breach():
    # Severe high-amplitude sinusoidal vibration: peak around 7.071 m/s^2
    # Samples: [7.071, -7.071, 7.071, -7.071, 7.071, -7.071]
    # Squares: [50.0, 50.0, 50.0, 50.0, 50.0, 50.0]
    # Mean of squares = 50.0
    # Expected RMS = sqrt(50.0) = 7.071 m/s^2
    signal = [7.071, -7.071, 7.071, -7.071, 7.071, -7.071]
    
    rms = calculate_rms(signal)
    assert rms == pytest.approx(7.071, abs=0.01)
    
    # Over threshold (5.0) -> should be True (needs maintenance)
    assert classify_motor_bearing_health(signal, threshold=5.0)
