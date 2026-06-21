function restored = dtcwt_denoise(noisy, level, alpha)

% ==========================================
% DTCWT Denoising
% Complex Dual Tree DWT
% ==========================================


% Convert double
noisy = double(noisy);


% Forward DTCWT
DT = dddtree2( ...
    'cplxdt', ...
    noisy, ...
    level, ...
    'dtf3');



% Threshold coefficients

for j = 1:level

    coeff = DT.cfs{j};


    % magnitude of complex coefficients
    mag = sqrt( ...
        coeff(:,:,:,:,1).^2 + ...
        coeff(:,:,:,:,2).^2 );


    
    sigma = median(abs(mag(:)-median(mag(:)))) / 0.6745;

    threshold = alpha * sigma * sqrt(2*log(numel(mag)));


    coeff(:,:,:,:,1) = ...
        sign(coeff(:,:,:,:,1)) .* ...
        max(abs(coeff(:,:,:,:,1))-threshold,0);


    coeff(:,:,:,:,2) = ...
        sign(coeff(:,:,:,:,2)) .* ...
        max(abs(coeff(:,:,:,:,2))-threshold,0);


    DT.cfs{j}=coeff;

end



% Reconstruction

restored = idddtree2(DT);



% clipping

restored = uint8( ...
    max(min(restored,255),0) );

end