"""Maximum whole words within a constant-rate narration budget."""
from fractions import Fraction as F
import sys
def budget(seconds,pause,wpm):
    duration,silence,rate=map(F,(seconds,pause,wpm))
    if not 0<=silence<=duration or rate<=0:
        raise ValueError('Invalid pause, duration or rate')
    return (duration-silence)*rate//60
if __name__=='__main__':
    print(budget(*sys.argv[1:]))
