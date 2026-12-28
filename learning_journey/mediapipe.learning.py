"""Media pipe is a frameowrk that helps computers understand human movements"""

"""Mediapipe detect 21 landmarks on each hand
0. Wrist
1. thumb_CMC
2. THUMB_MCP
3. THUMB_IP
4. THUMB_TIP
5. INDEX_FINGER_MCP
6. INDEX_FINGER_PIP
7. INDEX_FINGER_DIP
8. INDEX_FINGER_TIP
9. MIDDLE_FINGER_MCP
10. MIDDLE_FINGER_PIP
11. MIDDLE_FINGER_DIP
12. MIDDLE_FINGER_TIP
13. RING_FINGER_MCP
14. RING_FINGER_PIP
15. RING_FINGER_DIP
16. RING_FINGER_TIP
17. PINKY_MCP
18. PINKY_PIP
19. PINKY_DIP
20. PINKY_TIP """

"""Mideapipe landmark IDs
0. WRIST
4. THUMB TIP
8. INDEX FINGER TIP
12. MIDDLE FINGER TIP
16. RING FINGER TIP
20. PINKY TIP  """

"""practical task"""

import cv2
import mediapipe as mp

# Initialize Mediapipe

# mp_hands detects the hand
# mp_draw draws the detected hand
mp_hands = mp.solutions.hands 
mp_draw = mp.solutions.drawing_untils

# creating the hand detector
"""max_num_hands this tells mediapipe to detect maximum of one hand
min_detection_confidence this set the minimun detection confidence to 70%
min_tracking_confidence this controls the minimun confidence required for tracking an already detected hand."""
hands = mp_hands.Hands(
    max_num_hands = 1,
    min_detection_confidence = 0.7,
    min_tracking_confidence = 0.7
)

