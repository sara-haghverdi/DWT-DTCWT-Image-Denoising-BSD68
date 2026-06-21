import os
import cv2
import numpy as np

from skimage.metrics import peak_signal_noise_ratio
from skimage.metrics import structural_similarity


def evaluate_method(original_dir, noisy_dir, method_name, denoise_function):

    psnr_values = []
    ssim_values = []

    files = sorted(os.listdir(original_dir))


    for file in files:

        original_path = os.path.join(
            original_dir,
            file
        )

        noisy_path = os.path.join(
            noisy_dir,
            file
        )


        original = cv2.imread(
            original_path,
            cv2.IMREAD_GRAYSCALE
        )

        noisy = cv2.imread(
            noisy_path,
            cv2.IMREAD_GRAYSCALE
        )


        if original is None or noisy is None:
            continue


        restored = denoise_function(
            noisy
        )


        psnr = peak_signal_noise_ratio(
            original,
            restored,
            data_range=255
        )


        ssim = structural_similarity(
            original,
            restored,
            data_range=255
        )


        psnr_values.append(psnr)
        ssim_values.append(ssim)



    print(
        f"{method_name:15s}"
        f" PSNR={np.mean(psnr_values):.3f}"
        f" SSIM={np.mean(ssim_values):.4f}"
    )