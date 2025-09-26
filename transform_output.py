import numpy as np
import scipy.optimize as opt
import scipy.stats as stat

def param_t(Pvec=None):

    P0 = np.mean(Pvec, axis=0)
    a = np.log((Pvec/P0))

    return a

def PC_t(PCs=None):
    
    def box_cox(lam, *args):
        pc = args[0]
        for pc in range(3):
            x = PCs[:,pc]
            #Ensures data is positive for inital transform
            if min(x) < 0:
                x += abs(min(x))+0.01
    
            if lam == 0:
                y = np.log(x)
            else:
                y = x**lam
    
            #Set mean to 0 and std to 1
            y = ((y - np.mean(y))/np.std(y))
            y -= np.mean(y)
        return y
    
    def box_cox_s(lam, *args):
        #Identical to box_cox() but returns statistical test to minimize lambda arg
        pc = args[0]
        x = PCs[:,int(pc)]
        #Ensures data is positive for inital transform
        if min(x) < 0:
            x += abs(min(x))+0.01
    
        if lam == 0:
            y = np.log(x)
        else:
            y = x**lam
    
        #Set mean to 0 and std to 1
        y = ((y - np.mean(y))/np.std(y))
        y -= np.mean(y)
        s, p = stat.normaltest(y)
        return s

    y = np.empty((10000,3))

    for PC in range(3):
        f_in = int(PC)
        res = opt.minimize(box_cox_s, 0.2, f_in)
        y[:,PC] = box_cox(res['x'], f_in)
        continue

    return y
   


