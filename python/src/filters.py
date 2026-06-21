import cv2


def gaussian_denoise(img, kernel):

    return cv2.GaussianBlur(
        img,
        kernel,
        0
    )


def median_denoise(img):

    return cv2.medianBlur(
        img,
        5
    )
