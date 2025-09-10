from pathlib import Path
from OTHER.mcmc_2 import MCMC_ANALYSIS
import pandas as pd
import numpy as np
import sys
import os
import io

def combinePaths(*parts):
    return os.path.join(*parts)

## VARIABLES
workingMCMCDir = combinePaths('.', 'MCMC')
flagName = 'parallax0_05-ipd1-ebv0-correlation3'
pathToFlag = combinePaths(workingMCMCDir, f'FLAG-{flagName}.csv')
starPDFsPath = combinePaths('.', 'OTHER', 'PDFs.csv')
starDataPath = combinePaths('.', 'allData.csv')
ageGridPath = combinePaths('.', 'OTHER', 'ageGrid.csv')
mcmcOutputSuffix= flagName
mcmcWarmpuRuns = 500
mcmcRuns = 2500
mcmcOutputBins = 100
############


flagFileBinary = np.loadtxt(pathToFlag)
flags = np.array(flagFileBinary, dtype=bool)

starData = pd.read_csv(starDataPath)
starData = starData.drop_duplicates(subset='SPECID')


[samples, ll, [binCentres, PDF], mcmc] = MCMC_ANALYSIS(
    mask=flags,
    bins=mcmcOutputBins,
    counts=[mcmcWarmpuRuns, mcmcRuns],
    PDF_link=starPDFsPath
)
binMasses = samples['bin_mass'] #Shape: (mcmcRuns, mcmcOutputBins)
concat = np.c_[binMasses, ll]
np.savetxt(combinePaths(workingMCMCDir, f'BIN_MASSES-{mcmcOutputSuffix}.csv'), concat, delimiter=",")
np.savetxt(combinePaths(workingMCMCDir, f'BIN_CENTRES-{mcmcOutputSuffix}.csv'), binCentres, delimiter=",")

buf = io.StringIO()
sysOut = sys.stdout   
sys.stdout = buf
mcmc.print_summary()    
sys.stdout = sysOut  
mcmcSummary = buf.getvalue()
with open(combinePaths(workingMCMCDir, f'SUMMARY-{mcmcOutputSuffix}.txt'), "w") as f:
    f.write(mcmcSummary)


'''
EDGE DETECTION CALLING FUNCTION HERE
'''