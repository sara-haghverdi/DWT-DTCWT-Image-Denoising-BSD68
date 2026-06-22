# Image Denoising using DWT and DTCWT on BSD68

## Overview

This project investigates image denoising methods using wavelet-based approaches on the BSD68 dataset.

Implemented methods:

- Gaussian Filtering
- Median Filtering
- Discrete Wavelet Transform (DWT)
- Complex Dual Tree Wavelet Transform (DTCWT)


## Dataset

Experiments are performed on the BSD68 image dataset with noisy images.


## Results

| Method | PSNR | SSIM |
|---|---|---|
| Gaussian Filter | 26.470 | 0.7050 |
| Median Filter | 25.732 | 0.6612 |
| DWT bior4.4 Level 3 | 25.774 | 0.6889 |
| DTCWT | 26.281 | 0.6881 |


## Visual Results

### Original Image

![Original](MATLAB/results/figures/original.png)


### Noisy Image

![Noisy](MATLAB/results/figures/noisy.png)


### DTCWT Output

![DTCWT](MATLAB/results/figures/dtcwt_output.png)


## Requirements

### Python

- Python
- OpenCV
- PyWavelets
- NumPy
- scikit-image


### MATLAB

MATLAB R2016b with Wavelet Toolbox


## Author

Denoising research project