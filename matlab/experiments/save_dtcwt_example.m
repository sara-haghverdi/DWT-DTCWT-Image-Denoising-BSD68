clear;
clc;


addpath('../src');



% ============================
% PATHS
% ============================

original_path = ...
'C:/Users/pc/Desktop/DWT-DTCWT-Image-Denoising-BSD68/data/original/test001.png';


noisy_path = ...
'C:/Users/pc/Desktop/DWT-DTCWT-Image-Denoising-BSD68/data/noisy/test001.png';


save_path = ...
'../results/figures';



% ============================
% READ IMAGES
% ============================

original = imread(original_path);

noisy = imread(noisy_path);



if size(original,3)==3
    original = rgb2gray(original);
end


if size(noisy,3)==3
    noisy = rgb2gray(noisy);
end



% ============================
% DTCWT
% ============================

level = 2;

alpha = 0.5;


restored = dtcwt_denoise( ...
    noisy,...
    level,...
    alpha);



% ============================
% SAVE
% ============================


imwrite(original,...
    fullfile(save_path,...
    'original.png'));


imwrite(noisy,...
    fullfile(save_path,...
    'noisy.png'));


imwrite(restored,...
    fullfile(save_path,...
    'dtcwt_output.png'));



% ?????

figure;

subplot(1,3,1)
imshow(original)
title('Original')


subplot(1,3,2)
imshow(noisy)
title('Noisy')


subplot(1,3,3)
imshow(restored)
title('DTCWT')


disp('Images saved successfully')