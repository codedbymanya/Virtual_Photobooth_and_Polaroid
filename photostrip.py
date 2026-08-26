import cv2
import numpy as np

def combine_images(image_paths, output_path):
    """Stack a list of images vertically on a white Polaroid-style canvas and write the result to output_path."""
    images = [cv2.imread(p) for p in image_paths]
 
    missing = [p for p, img in zip(image_paths, images) if img is None]
    if missing:
        raise FileNotFoundError(f"Could not read image(s): {missing}")

     # ---------- Layout ----------
    margin = 25
    gap = 15

    # Make all photos the same width
    photo_width = 250
    resized_images = []

    for img in images:
        height, width = img.shape[:2]

        new_height = int(height * photo_width / width)

        resized = cv2.resize(img, (photo_width, new_height))
        resized_images.append(resized)

    # Total height of the photostrip
    photos_height = sum(img.shape[0] for img in resized_images)
    total_height = photos_height + (2 * margin) + (gap * (len(images) - 1))

    total_width = photo_width + (2 * margin)

    # ---------- White background ----------
    strip = np.ones(
        (total_height, total_width, 3),
        dtype=np.uint8
    ) * 255

    # ---------- Place photos ----------
    y = margin

    for img in resized_images:
        h, w = img.shape[:2]

        strip[
            y:y + h,
            margin:margin + w
        ] = img

        y += h + gap
    cv2.imwrite(output_path, strip)

    #small = cv2.resize(strip, (300,900))
    #cv2.imshow("Photostrip", small)
    #cv2.waitKey(0)
    #cv2.destroyAllWindows()
    
    return output_path


 