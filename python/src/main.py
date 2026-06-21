from filters import gaussian_denoise, median_denoise
from wavelet import wavelet_denoise
from evaluation import evaluate_method


# ==============================
# PATHS
# ==============================

original_dir = "C:/Users/pc/Desktop/DWT-DTCWT-Image-Denoising-BSD68/data/original"

noisy_dir = "C:/Users/pc/Desktop/DWT-DTCWT-Image-Denoising-BSD68/data/noisy"



# ==============================
# GAUSSIAN
# ==============================

evaluate_method(
    original_dir,
    noisy_dir,
    "Gaussian(5,5)",
    lambda img: gaussian_denoise(
        img,
        (5,5)
    )
)



# ==============================
# MEDIAN
# ==============================

evaluate_method(
    original_dir,
    noisy_dir,
    "Median",
    median_denoise
)



# ==============================
# DWT
# ==============================

evaluate_method(
    original_dir,
    noisy_dir,
    "bior4.4 L3",
    lambda img: wavelet_denoise(
        img,
        "bior4.4",
        3
    )
)