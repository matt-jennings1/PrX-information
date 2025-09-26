import numpy as np
import os
from datetime import datetime
import subprocess
import sklearn
from sklearn import preprocessing
from sklearn.decomposition import _pca

def PRX_sim(PRX=0):

    out = np.empty((n, 80000))
    E = 0
    PR_dat = np.load(pwd+f'/PRX_samples/PRX_{PRX}.npy')
    np.savetxt(pwd+'/PrX.txt', PR_dat)
    del(PR_dat)

    for x in range(n):
        P = np.load(pwd+f'/params/sample_{x}/params_{x}.npy')
        np.savetxt(pwd+'/input.txt', P)
        subprocess.run('./HHPRXs')
        try:
            out[x, :] = np.loadtxt(pwd+'/HH.out')[0:80000]
        except:
            print(f'Warning: An error has occurred for PRX {PRX}, sample {x}')
            E += 1
            continue
        else:
            continue

    return out, E

def PRX_DR(data=None):

    pca = sklearn.decomposition.PCA(n_components=3)
    pca.fit(data)
    percent_var = np.round(pca.explained_variance_ratio_ * 100, decimals = 2)
    var = percent_var[0]
    for md in range(1,3):
        var += percent_var[md]
        continue
    #Transforms IKr curve to DR values and frees curves from memory
    DRout = pca.transform(data)
    del(data)

    return DRout, var

if __name__ == '__main__':

    start = int(input("Please enter sample to start at (starting from 0)\n")) #useful if you need to pause
    pwd = '.'
    n = 5000 #number of times sim is run per PRX, NOT total number of PRX
    n_PRX = 100 #number of PRX samples
    systime = datetime.now().strftime('%Y%m%d_%H:%M:%S -- ')

    if start == 0:
        with open(pwd+'/simulation_log.txt', 'w') as f:
            f.write(systime + f'Starting simulation of {n_PRX} samples of PRX, for {n} cell samples each.\n\n')
    else: 
        with open(pwd+'/simulation_log.txt', 'a') as f:
            f.write('\n'+systime + f'Resuming simulation...\n')

    cell_params = np.empty((n,9))

    for x in range(n):
        cell_params[x] = np.load(pwd+f'/params/params_{x}.npy')[:9]

    for c in range(start): #n_PRX):
        out, E = PRX_sim(c)
        DRout, var = PRX_DR(out)

        #Frees memory and builds output data structure for that PRX sample
        del(out)
        output = np.empty((n,18))
        output[:,:9] = cell_params
        output[:,9:15] = np.loadtxt(pwd+'/PRX_samples/PRparams.txt')[c]
        output[:,15:] = DRout
        np.save(pwd+f'/DR_results/PRX_{c}_results.npy', output)
        print(f"Finished processing PRX {c}")

        #Saves important information to the log
        systime = datetime.now().strftime('%H:%M:%S -- ')
        with open(pwd+'/simulation_log.txt', 'a') as f:
            f.write(systime + f'Finished PRX {c}. Number of errors: {E} Captured variance: {var:.1f}\n')
        continue
    print("Task completed successfully.")
