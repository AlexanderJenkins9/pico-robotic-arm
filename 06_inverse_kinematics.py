import math

# Example arm link lengths in centimeters (need to measure the aluminum brackets when they ship)
L1 = 10.5 # Shoulder-to-elbow length (cm)
L2 = 14.5 # Elbow-to-claw length (cm)

def inverse_kinematics(x,y):
    # 1. Distance from shoulder (0,0) to target (x,y)
    r = math.sqrt(x**2 + y**2)
    
    # 2. Reachability safety check
    if r > (L1 + L2) or r < abs(L1 - L2):
        print(f"Target ({x}, {y}) cm is OUT OF REACH! Max reach is {L1 + L2} cm.")
        return None

    # 3. Law of Cosines for Elbow Angle (theta2)
    cos_theta2 = (x**2 + y**2 - L1**2 - L2**2) / (2 * L1 * L2)
    
    # Clamp between -1 and 1 to avoid floating-point rounding errors in math.acos
    cos_theta2 = max(-1.0, min(1.0, cos_theta2))
    theta2_rad = math.acos(cos_theta2)
    
    # 4. Shoulder Angle (theta1) for an "elbow-up" posture
    k1 = L1 + L2 * math.cos(theta2_rad)
    k2 = L2 * math.sin(theta2_rad)
    theta1_rad = math.atan2(y, x) + math.atan2(k2, k1)
    
    # Convert radians to degrees for the MG996R servos
    shoulder_deg = round(math.degrees(theta1_rad), 1)
    elbow_deg = round(math.degrees(theta2_rad), 1)
    
    return shoulder_deg, elbow_deg

while True:
    raw = input("Enter target 'x, y' in cm (e.g., 15, 10):")
    try:
        x_str, y_str = raw.split(",")
        result = inverse_kinematics(float(x_str), float(y_str))
        if result:
            shoulder, elbow = result
            print(f"--> Set Shoulder Servo = {shoulder}°, Elbow Bend = {elbow}°\n")
    except ValueError:
        print("Format error: type two numbers seperated by a comma, like 15, 10")
                    
