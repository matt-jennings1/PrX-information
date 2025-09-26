import numpy as np
import os
import subprocess


def main(PR=7, n=1000,tag=''):

#Desired length of solution-- always 80000 for PRX
    L = 80000

#Copies the parameter sets into local directory and solves them. Results moved back to
#appropriate sample directory.
    for x in range(n):
        params = np.load('./output/'+str(n)+str(tag)+'_params/params_'+str(x)+'.npy')
        np.savetxt('./input.txt', params)
        subprocess.run('./HHFullOut')
        temp = np.loadtxt('hh.out') 
        
        if len(temp) != L:
            print('Model failed to converge for sample #'+str(x))
            continue
        else:
            np.save('./output/'+str(n)+str(tag)+'_params/sample_'+str(x)+'/PR'+str(PR)+'_output_'+str(x)+'.npy', temp[:,5])
            print('Completed sample number: '+str(x))

    print('Successfully ran '+str(n)+' sets of parameters.')

if __name__ == '__main__':
    
    for x in range(1,8):
        main(PR=x, n=100, tag='_Alpha')
