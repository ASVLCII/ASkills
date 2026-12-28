"""Exact inverse for a single scale/translation axis and fixed-rate frame ranges."""
from fractions import Fraction as F
import sys,math
def axis(screen,scale,offset='0'):
    x,s,t=map(F,(screen,scale,offset))
    if not s:
        raise ValueError('Singular transform')
    return (x-t)/s
def frames(seconds,fps):
    duration,rate=map(F,(seconds,fps))
    if min(duration,rate)<=0:
        raise ValueError('Expected positive duration and rate')
    n=math.ceil(duration*rate)
    return dict(count=n,first=0,last=n-1)
if __name__=='__main__':
    print({'axis':axis,'frames':frames}[sys.argv[1]](*sys.argv[2:]))
