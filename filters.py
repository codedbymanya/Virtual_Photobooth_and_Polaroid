import cv2
import numpy as np

def apply_sepia(frame):
    """
    Apply sepia tone effect to an image.
    """
    
    sepia_matrix = np.array(
        [
         [0.272, 0.534, 0.131],
         [0.349, 0.686, 0.168],
         [0.393, 0.769, 0.189]
        ],
        dtype = np.float32
    )

    """sepia_filter = cv2.normalize(
        sepia_filter,
        None,
        0,
        255,
        cv2.NORM_MINMAX
    )"""
    sepia = cv2.transform(frame, sepia_matrix)
    sepia = np.clip(sepia, 0, 255)

    return sepia.astype(np.uint8)
    # return sepia_filter.astype("uint8")

def apply_filter(frame, filter_mode="normal"):
    """Return a filtered copy of frame. Always returns a 3-channel BGR image
    so downstream code (RGB conversion, PIL, etc.) doesn't need to care
    which filter was applied."""

    if filter_mode == "gray":
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        return cv2.cvtColor(gray, cv2.COLOR_GRAY2BGR)

    elif filter_mode == "sepia":
        return apply_sepia(frame)

    return frame


