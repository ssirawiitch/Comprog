import numpy as np
def mult_table(nrows, ncols):
    a=nrows*ncols
    arr=np.arange(1,a+1)
    arr=arr.reshape((nrows,ncols))
    return arr

exec(input().strip()) 