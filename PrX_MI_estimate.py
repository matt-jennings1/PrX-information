import numpy as np
import classicalEstimators as ee
import transform_output as t_out

def MI(PRX=0, n=5000):

    #Loads data and transforms params (except GKr) and PCs
    data = np.load(pwd+f'/DR_aNN_results/PRX_{PRX}_full.npy')
    data = np.delete(data, slice(9,15), 1) #PRX params not needed here
    data[:,:8] = t_out.param_t(data[:,:8])
    data[:,9:] = t_out.PC_t(data[:,9:])
    DR = data[:,9:]

    #First 9 columns are the parameters, final three are the model output (DR)
    P1 = np.reshape(data[:,0], (-1, 1))
    mi_P1 = ee.MutualInformationKSG(P1, data[:,9:], k=5)

    P2 = np.reshape(data[:,1], (-1, 1))
    mi_P2 = ee.MutualInformationKSG(P2, data[:,9:], k=5)

    P3 = np.reshape(data[:,2], (-1, 1))
    mi_P3 = ee.MutualInformationKSG(P3, data[:,9:], k=5)

    P4 = np.reshape(data[:,3], (-1, 1))
    mi_P4 = ee.MutualInformationKSG(P4, data[:,9:], k=5)

    P5 = np.reshape(data[:,4], (-1, 1))
    mi_P5 = ee.MutualInformationKSG(P5, data[:,9:], k=5)
    
    P6 = np.reshape(data[:,5], (-1, 1))
    mi_P6 = ee.MutualInformationKSG(P6, data[:,9:], k=5)
    
    P7 = np.reshape(data[:,6], (-1, 1))
    mi_P7 = ee.MutualInformationKSG(P7, data[:,9:], k=5)
    
    P8 = np.reshape(data[:,7], (-1, 1))
    mi_P8 = ee.MutualInformationKSG(P8, data[:,9:], k=5)
    
    GKr = np.reshape(data[:,8], (-1, 1))
    mi_GKr = ee.MutualInformationKSG(GKr, data[:,9:], k=5)

    MIs = np.hstack((mi_P1, mi_P2, mi_P3, mi_P4, mi_P5, mi_P6, mi_P7, mi_P8, mi_GKr))
    
    return MIs

if __name__ == '__main__':
    pwd = '.'
    c = 100 #number of PrXs
    MIs = np.empty((c,9))
    for x in range(c):
        MIs[x] = MI(x, n=10000)
        print(f"Completed MI estimation for PRX {x}")
        continue
    np.savetxt(pwd+f'/information_output/PRX_{c}_MIs.txt', MIs)

