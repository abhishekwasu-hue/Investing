from h import *
import statistics as st
BASE = [16,12,18,14,15,13,20,11,17,14,15,19,12,16,14]
PILOT = [9,8,11,10,7,12,9,8,10,9,13,8,9,10,9]
CORR = [1,0,2,1,0,1,0,0,1,0,2,0,1,0,0]
CRIT_CAUGHT = 1
VOL = 240
def stats():
    b = D(sum(BASE))/D(len(BASE)); p = D(sum(PILOT))/D(len(PILOT))
    saved = b - p
    hrs = saved*VOL/D(60)
    return dict(bmean=b,pmean=p,bmed=st.median(BASE),pmed=st.median(PILOT),bmin=min(BASE),bmax=max(BASE),pmin=min(PILOT),pmax=max(PILOT),
                saved=saved,pct=saved*100/b,hrs=hrs,corr=sum(CORR),corr100=D(sum(CORR))*100/D(len(CORR)))
if __name__=="__main__": print(stats())
