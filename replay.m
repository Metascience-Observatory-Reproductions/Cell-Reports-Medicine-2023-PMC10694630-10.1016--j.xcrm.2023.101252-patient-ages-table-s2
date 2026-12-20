% Regenerate the Age column of Table S2 (Chen et al., Cell Reports Medicine 2023).
% Runs in MATLAB and in GNU Octave.
%
% MATLAB's default generator (a fresh session, or rng('default')) is the Mersenne Twister seeded
% with 5489. Octave has no rng('default'), so the same state is loaded from
% mt19937_seed5489_state.txt (624 state words plus the position word); the first two draws are
% then 0.8147 and 0.9058, MATLAB's well-known first values.

if exist('OCTAVE_VERSION', 'builtin')
  rand('state', load('mt19937_seed5489_state.txt'));
else
  rng('default');
end
earlier = rand(44, 1);              % draws 1-44: not found in the paper
age = round(30 + 30*rand(44, 1));   % Table S2 "Age", Patients 1-44 (draws 45-88)

fid = fopen('table_s2.csv');
fgetl(fid);                         % header
pub = zeros(44, 1);
for i = 1:44
  parts = strsplit(fgetl(fid), ',');
  pub(i) = str2double(parts{3});    % column "Age"
end
fclose(fid);

fprintf('first draws: %.4f %.4f\n', earlier(1), earlier(2));
for i = 1:44
  fprintf('Patient %2d  published %2d  generated %2d\n', i, pub(i), age(i));
end
n = nnz(pub == age);
fprintf('%d of 44 published ages (Table S2) reproduced in MATLAB/Octave.\n', n);
if n ~= 44
  exit(1);
end
