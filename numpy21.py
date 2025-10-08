import numpy as np
def sum_2_rows( M ):
    return M[::2,:]+M[1::2,:]
def sum_left_right( M ):
    a=M.shape[0]
    return M[:,:a//2]+M[:,a//2:]
def sum_upper_lower( M ):
    a=M.shape[0]
    return M[:a//2,:]+M[a//2:,:]
def sum_4_quadrants( M ):
    a=M.shape[0]
    return M[:a//2,:a//2]+M[a//2:,:a//2]+M[:a//2,a//2:]+M[a//2:,a//2:]
def sum_4_cells( M ):
    return M[::2,::2]+M[::2,1::2]+M[1::2,::2]+M[1::2,1::2]
def count_leap_years( years ):
    years=years-543
    a=years[(years%400==0) | ((years%4==0)&(years%100!=0))]
    return len(a)

exec(input().strip())