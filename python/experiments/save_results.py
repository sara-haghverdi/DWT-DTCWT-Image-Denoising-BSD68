import cv2
import os
import sys

sys.path.append(
    os.path.abspath("../src")
)

from filters import gaussian_denoise
from wavelet import wavelet_denoise


# ==========================
# PATHS
# ==========================

original_path = "C:/Users/pc/Desktop/DWT-DTCWT-Image-Denoising-BSD68/data/original/test001.png"

noisy_path = "C:/Users/pc/Desktop/DWT-DTCWT-Image-Denoising-BSD68/data/noisy/test001.png"


save_dir = "C:/Users/pc/Desktop/DWT-DTCWT-Image-Denoising-BSD68/Python/results/figures"



# ==========================
# READ IMAGE
# ==========================

original = cv2.imread(
    original_path,
    cv2.IMREAD_GRAYSCALE
)

noisy = cv2.imread(
    noisy_path,
    cv2.IMREAD_GRAYSCALE
)



# ==========================
# DENOISING
# ==========================

gaussian = gaussian_denoise(
    noisy,
    (5,5)
)


dwt = wavelet_denoise(
    noisy,
    "bior4.4",
    3
)



# ==========================
# SAVE
# ==========================

cv2.imwrite(
    os.path.join(save_dir, "original.png"),
    original
)

cv2.imwrite(
    os.path.join(save_dir, "noisy.png"),
    noisy
)

cv2.imwrite(
    os.path.join(save_dir, "gaussian.png"),
    gaussian
)

cv2.imwrite(
    os.path.join(save_dir, "dwt_bior4.4.png"),
    dwt
)


print("Images saved successfully!")
