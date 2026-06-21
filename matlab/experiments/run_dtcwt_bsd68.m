clear;
clc;

cd('C:\Users\pc\Desktop\DWT-DTCWT-Image-Denoising-BSD68\matlab\experiments')
addpath(fullfile(pwd,'../src'));


% ===================================
% PATHS
% ===================================

original_dir = ...
'C:/Users/pc/Desktop/DWT-DTCWT-Image-Denoising-BSD68/data/original';

noisy_dir = ...
'C:/Users/pc/Desktop/DWT-DTCWT-Image-Denoising-BSD68/data/noisy';



files = dir(fullfile(noisy_dir,'*.png'));



% parameters

level = 2;

alpha = 0.5;



PSNR=[];
SSIM=[];



for i=1:length(files)


    fprintf('%d/%d  %s\n',...
        i,...
        length(files),...
        files(i).name);



    noisy = imread( ...
        fullfile(noisy_dir,files(i).name));


    original = imread( ...
        fullfile(original_dir,files(i).name));



    if size(noisy,3)==3
        noisy=rgb2gray(noisy);
    end


    if size(original,3)==3
        original=rgb2gray(original);
    end



    restored = dtcwt_denoise(...
        noisy,...
        level,...
        alpha);



    psnr_value = psnr(...
        restored,...
        original);



    ssim_value = ssim(...
        restored,...
        original);



    PSNR(end+1)=psnr_value;

    SSIM(end+1)=ssim_value;



end



fprintf('\n============================\n');

fprintf('DTCWT BSD68 Results\n');

fprintf('Average PSNR = %.3f\n',...
    mean(PSNR));


fprintf('Average SSIM = %.4f\n',...
    mean(SSIM));
