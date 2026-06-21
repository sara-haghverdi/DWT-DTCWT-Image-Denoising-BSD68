import numpy as np
import pywt

def wavelet_denoise(img, wavelet, level):

    coeffs = pywt.wavedec2(
        img,
        wavelet,
        level=level
    )

    cA = coeffs[0]

    details = coeffs[1:]


    # Noise estimation from finest scale

    cH, cV, cD = details[-1]

    sigma = (
        np.median(np.abs(cD)) /
        0.6745
    )


    threshold = (
        sigma *
        np.sqrt(
            2 * np.log(img.size)
        )
    )


    new_details = []


    for detail in details:

        cH, cV, cD = detail


        cH = pywt.threshold(
            cH,
            threshold,
            mode="soft"
        )

        cV = pywt.threshold(
            cV,
            threshold,
            mode="soft"
        )

        cD = pywt.threshold(
            cD,
            threshold,
            mode="soft"
        )


        new_details.append(
            (cH, cV, cD)
        )


    restored = pywt.waverec2(
        [cA] + new_details,
        wavelet
    )


    restored = np.clip(
        restored,
        0,
        255
    )


    return restored.astype(
        np.uint8
    )

