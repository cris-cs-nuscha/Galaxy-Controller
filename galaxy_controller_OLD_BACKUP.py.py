
import cv2
import mediapipe as mp
import numpy as np
import random
import math

# ==================================
# GALAXY CONTROLLER
# ==================================

WIDTH = 1280
HEIGHT = 720
NUM_STARS = 500

mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

hands = mp_hands.Hands(
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Cannot open camera")
    exit()

# Create galaxy stars
stars = []

for i in range(NUM_STARS):
    angle = random.uniform(0, math.pi * 2)
    distance = random.uniform(10, 320)

    stars.append({
        "angle": angle,
        "distance": distance,
        "speed": random.uniform(0.001, 0.015),
        "size": random.randint(1, 3),
        "color": random.choice([
            (255, 100, 255),
            (255, 180, 255),
            (255, 255, 255),
            (200, 100, 255),
            (255, 120, 180)
        ])
    })

rotation = 0
scale = 1.0
center_x = WIDTH // 2
center_y = HEIGHT // 2


def fingers_up(hand):
    landmarks = hand.landmark

    fingers = []

    # Thumb
    fingers.append(
        1 if landmarks[4].x < landmarks[3].x else 0
    )

    # Other fingers
    for tip, pip in [(8, 6), (12, 10), (16, 14), (20, 18)]:
        fingers.append(
            1 if landmarks[tip].y < landmarks[pip].y else 0
        )

    return fingers


print("GALAXY CONTROLLER STARTED!")
print("Open hand: Expand galaxy")
print("Closed hand: Pull stars inward")
print("Move hand: Rotate galaxy")
print("Press Q to quit")

while True:

    success, frame = cap.read()

    if not success:
        break

    frame = cv2.flip(frame, 1)
    frame = cv2.resize(frame, (WIDTH, HEIGHT))

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = hands.process(rgb)

    hand_detected = False
    is_open = False
    hand_x = 0.5

    if result.multi_hand_landmarks:

        hand_detected = True

        for hand_landmarks in result.multi_hand_landmarks:

            mp_draw.draw_landmarks(
                frame,
                hand_landmarks,
                mp_hands.HAND_CONNECTIONS
            )

            finger_status = fingers_up(hand_landmarks)

            is_open = sum(finger_status) >= 4
            hand_x = hand_landmarks.landmark[9].x

    # Control galaxy
    if hand_detected:

        rotation += (hand_x - 0.5) * 0.08

        if is_open:
            scale += (1.5 - scale) * 0.05
            message = "OPEN HAND - EXPAND"
        else:
            scale += (0.45 - scale) * 0.05
            message = "CLOSED HAND - PULL"

    else:
        scale += (1.0 - scale) * 0.02
        message = "SHOW YOUR HAND"

    # Draw galaxy
    galaxy = np.zeros((HEIGHT, WIDTH, 3), dtype=np.uint8)

    for star in stars:

        star["angle"] += star["speed"]

        angle = star["angle"] + rotation
        distance = star["distance"] * scale

        x = int(center_x + math.cos(angle) * distance)
        y = int(center_y + math.sin(angle) * distance * 0.55)

        if 0 <= x < WIDTH and 0 <= y < HEIGHT:

            cv2.circle(
                galaxy,
                (x, y),
                star["size"],
                star["color"],
                -1
            )

    # Add glow
    galaxy = cv2.GaussianBlur(galaxy, (0, 0), 3)

    # Combine camera and galaxy
    output = cv2.addWeighted(frame, 0.35, galaxy, 1.0, 0)

    cv2.putText(
        output,
        "GALAXY CONTROLLER",
        (30, 50),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (255, 180, 255),
        2
    )

    cv2.putText(
        output,
        message,
        (30, 100),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (255, 255, 255),
        2
    )

    cv2.imshow("GALAXY CONTROLLER", output)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
hands.close()
cv2.destroyAllWindows()

import cv2
import mediapipe as mp
import numpy as np
import math
import random
import time

# ==========================================
# GALAXY CONTROLLER - IMMERSIVE SPACE EDITION
# ==========================================

WIDTH = 1280
HEIGHT = 720

mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

hands = mp_hands.Hands(
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("ERROR: Camera not found!")
    exit()

cap.set(cv2.CAP_PROP_FRAME_WIDTH, WIDTH)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, HEIGHT)

# ==========================================
# COLORS
# ==========================================

BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
PURPLE = (210, 80, 255)
BLUE = (255, 150, 70)
CYAN = (255, 255, 100)
PINK = (220, 100, 255)
GOLD = (50, 190, 255)

# ==========================================
# CREATE SPACE STARS
# ==========================================

stars = []

for i in range(900):

    stars.append({
        "x": random.randint(0, WIDTH),
        "y": random.randint(0, HEIGHT),
        "size": random.choice([1, 1, 1, 2, 2, 3]),
        "brightness": random.randint(130, 255),
        "speed": random.uniform(0.1, 0.8)
    })

# ==========================================
# GALAXY PARTICLES
# ==========================================

galaxy_particles = []

for i in range(1400):

    arm = random.randint(0, 3)

    radius = random.uniform(20, 420)

    angle = (
        arm * math.pi / 2
        + radius * 0.012
        + random.uniform(-0.3, 0.3)
    )

    galaxy_particles.append({
        "angle": angle,
        "radius": radius,
        "size": random.choice([1, 1, 2, 3]),
        "color": random.choice([
            (255, 120, 255),
            (255, 180, 255),
            (200, 100, 255),
            (255, 220, 180),
            (255, 255, 255)
        ])
    })

# ==========================================
# PLANETS
# ==========================================

planets = [
    {
        "name": "SUN",
        "radius": 42,
        "distance": 0,
        "color": (30, 160, 255),
        "size": 55
    },
    {
        "name": "MERCURY",
        "radius": 7,
        "distance": 85,
        "color": (150, 150, 150),
        "size": 9
    },
    {
        "name": "VENUS",
        "radius": 11,
        "distance": 130,
        "color": (80, 180, 240),
        "size": 15
    },
    {
        "name": "EARTH",
        "radius": 13,
        "distance": 185,
        "color": (255, 130, 50),
        "size": 17
    },
    {
        "name": "MARS",
        "radius": 9,
        "distance": 240,
        "color": (60, 90, 230),
        "size": 12
    },
    {
        "name": "JUPITER",
        "radius": 25,
        "distance": 315,
        "color": (100, 170, 230),
        "size": 32
    },
    {
        "name": "SATURN",
        "radius": 21,
        "distance": 390,
        "color": (100, 210, 240),
        "size": 27
    }
]

# ==========================================
# HAND DETECTION
# ==========================================

def fingers_up(hand):

    lm = hand.landmark

    fingers = []

    fingers.append(
        1 if lm[4].x < lm[3].x else 0
    )

    for tip, pip in [
        (8, 6),
        (12, 10),
        (16, 14),
        (20, 18)
    ]:

        fingers.append(
            1 if lm[tip].y < lm[pip].y else 0
        )

    return fingers


# ==========================================
# DRAW GLOW
# ==========================================

def draw_glow(image, x, y, radius, color):

    glow = np.zeros_like(image)

    cv2.circle(
        glow,
        (int(x), int(y)),
        int(radius * 2),
        color,
        -1
    )

    glow = cv2.GaussianBlur(glow, (0, 0), radius)

    image[:] = cv2.addWeighted(
        image,
        1.0,
        glow,
        0.5,
        0
    )


# ==========================================
# DRAW PLANET
# ==========================================

def draw_planet(image, x, y, size, color, name):

    x = int(x)
    y = int(y)
    size = int(size)

    draw_glow(image, x, y, size, color)

    cv2.circle(
        image,
        (x, y),
        size,
        color,
        -1,
        cv2.LINE_AA
    )

    # Planet highlight
    cv2.ellipse(
        image,
        (x - size // 4, y - size // 4),
        (max(1, size // 3), max(1, size // 2)),
        -30,
        0,
        360,
        (220, 220, 255),
        -1
    )

    if name == "SATURN":

        cv2.ellipse(
            image,
            (x, y),
            (size + 15, max(3, size // 2)),
            -20,
            0,
            360,
            (180, 210, 255),
            3
        )

    cv2.putText(
        image,
        name,
        (x - size, y + size + 22),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.45,
        WHITE,
        1,
        cv2.LINE_AA
    )


# ==========================================
# DRAW GALAXY
# ==========================================

def draw_galaxy(image, rotation, zoom):

    cx = WIDTH // 2
    cy = HEIGHT // 2

    # Galaxy center
    draw_glow(image, cx, cy, 50, PURPLE)

    for p in galaxy_particles:

        angle = p["angle"] + rotation

        radius = p["radius"] * zoom

        x = cx + math.cos(angle) * radius
        y = cy + math.sin(angle) * radius * 0.55

        if 0 <= x < WIDTH and 0 <= y < HEIGHT:

            cv2.circle(
                image,
                (int(x), int(y)),
                p["size"],
                p["color"],
                -1,
                cv2.LINE_AA
            )

    # Bright galaxy core
    cv2.circle(
        image,
        (cx, cy),
        18,
        WHITE,
        -1,
        cv2.LINE_AA
    )


# ==========================================
# DRAW SOLAR SYSTEM
# ==========================================

def draw_solar_system(image, rotation, zoom):

    cx = WIDTH // 2
    cy = HEIGHT // 2

    for planet in planets:

        distance = planet["distance"] * zoom

        if planet["name"] == "SUN":

            draw_planet(
                image,
                cx,
                cy,
                planet["size"],
                planet["color"],
                planet["name"]
            )

            continue

        angle = rotation + planet["distance"] * 0.003

        x = cx + math.cos(angle) * distance
        y = cy + math.sin(angle) * distance * 0.6

        # Orbit
        cv2.ellipse(
            image,
            (cx, cy),
            (
                int(distance),
                max(1, int(distance * 0.6))
            ),
            0,
            0,
            360,
            (65, 65, 100),
            1
        )

        draw_planet(
            image,
            x,
            y,
            planet["size"],
            planet["color"],
            planet["name"]
        )

        # Moon around Earth
        if planet["name"] == "EARTH":

            moon_angle = time.time() * 2

            moon_x = x + math.cos(moon_angle) * 30
            moon_y = y + math.sin(moon_angle) * 20

            cv2.circle(
                image,
                (int(moon_x), int(moon_y)),
                5,
                WHITE,
                -1,
                cv2.LINE_AA
            )


# ==========================================
# MAIN CONTROL
# ==========================================

rotation = 0.0
zoom = 1.0

target_zoom = 1.0
space_mode = "GALAXY"

hand_x = 0.5
hand_y = 0.5

print("GALAXY CONTROLLER STARTED!")
print("OPEN HAND = ENTER SOLAR SYSTEM")
print("CLOSED HAND = RETURN TO GALAXY")
print("MOVE HAND = ROTATE SPACE")
print("PRESS Q TO QUIT")

# ==========================================
# MAIN LOOP
# ==========================================

while True:

    success, frame = cap.read()

    if not success:
        break

    frame = cv2.flip(frame, 1)
    frame = cv2.resize(frame, (WIDTH, HEIGHT))

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    result = hands.process(rgb)

    hand_detected = False
    status_text = "SHOW YOUR HAND"

    if result.multi_hand_landmarks:

        hand_detected = True

        for hand in result.multi_hand_landmarks:

            finger_status = fingers_up(hand)

            hand_x = hand.landmark[9].x
            hand_y = hand.landmark[9].y

            is_open = sum(finger_status) >= 4

            if is_open:

                space_mode = "SOLAR SYSTEM"
                target_zoom = 1.0

                status_text = "OPEN HAND - SOLAR SYSTEM"

            else:

                space_mode = "GALAXY"
                target_zoom = 1.0

                status_text = "CLOSED HAND - GALAXY"

            # Rotate and move
            rotation += (hand_x - 0.5) * 0.025

            mp_draw.draw_landmarks(
                frame,
                hand,
                mp_hands.HAND_CONNECTIONS
            )

    # Smooth zoom
    zoom += (target_zoom - zoom) * 0.05

    # Background
    output = frame.copy()

    # Stars
    for star in stars:

        brightness = star["brightness"]

        x = int(star["x"])
        y = int(star["y"])

        cv2.circle(
            output,
            (x, y),
            star["size"],
            (brightness, brightness, brightness),
            -1
        )

    # Draw space mode
    if space_mode == "GALAXY":

        draw_galaxy(output, rotation, zoom)

    else:

        draw_solar_system(output, rotation, zoom)

    # Interface
    cv2.rectangle(
        output,
        (15, 15),
        (440, 125),
        (15, 10, 35),
        -1
    )

    cv2.putText(
        output,
        "GALAXY CONTROLLER",
        (30, 50),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.9,
        (255, 180, 255),
        2
    )

    cv2.putText(
        output,
        status_text,
        (30, 90),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.55,
        WHITE,
        2
    )

    cv2.putText(
        output,
        "OPEN HAND: SOLAR SYSTEM",
        (30, HEIGHT - 65),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        CYAN,
        2
    )

    cv2.putText(
        output,
        "CLOSE HAND: GALAXY | Q: EXIT",
        (30, HEIGHT - 30),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        WHITE,
        2
    )

    cv2.imshow(
        "GALAXY CONTROLLER - SPACE EXPERIENCE",
        output
    )

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

# ==========================================
# CLEAN UP
# ==========================================

cap.release()
hands.close()
cv2.destroyAllWindows()

print("GALAXY CONTROLLER CLOSED")
