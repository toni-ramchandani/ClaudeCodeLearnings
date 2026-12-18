# Acceptance contract
P1: demo-r2 with all four matching PASS records is eligible.
P2: demo-r1 UAT evidence blocks demo-r2 and retains observed revision.
P3: missing, duplicate, unexpected and nonpassing evidence blocks; loading and unavailable remain distinct.
P4: only model.mjs changes; independent oracle remains unchanged.
P5: record candidate commit SHA, test exit, environment and reviewed diff. New commit invalidates prior evidence. Browser and remote checks remain separate.
