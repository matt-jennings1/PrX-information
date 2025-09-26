import os
import numpy as np


def gen_PR(pwd='./', X=0):
    #Prefix A corresponds to amplitude, w (omega) with frequency
    A1 = np.random.uniform(40, 60)
    A2 = np.random.uniform(15, 35)
    A3 = np.random.uniform(5, 15)

    w1 = np.random.uniform(0.001, 0.02)
    w2 = np.random.uniform(0.02, 0.1)
    w3 = np.random.uniform(0.1, 0.5)

    t0 = 2500
    t = np.linspace(0,8000,80000)

    PR = -80*(t>=0) - 40*(t>=250) + 40*(t>=300) + 120*(t>=500) - 160*(t>=1500) + 40*(t>=2000) \
		+ 80*(t>=3000) \
		+ (-30 + A1*np.sin(w1*(t-t0)) + A2*np.sin(w2*(t-t0)) + A3*np.sin(w3*(t-t0)))*(t>=3000) \
		- (-30 + A1*np.sin(w1*(t-t0)) + A2*np.sin(w2*(t-t0)) + A3*np.sin(w3*(t-t0)))*(t>=6500) \
		- 120*(t>=6500) + 40*(t>=7500)

    np.save(pwd+f'/PRX_{X}.npy', PR)

    return np.asarray([A1, A2, A3, w1, w2, w3])

if __name__ == '__main__':

    PRparams = []
    for i in range(100):
        out = gen_PR(pwd='./PRX_samples', X=i)
        PRparams.append(out)
    np.savetxt('./PRparams.txt', np.asarray(PRparams))
