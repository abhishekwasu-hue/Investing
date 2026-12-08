"""Chapters 11 (sales data) and 12 (reorder arithmetic)."""
import statistics, math
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from reg import *

# ---------------- Ch11: reading sales data -----------------
A = [22,25,21,24,23,26,22,24,25,23,27,24]          # steady item, 12 weeks (oldest first)
B = [14,16,13,15,17,15,14,16,31,30,15,16]          # promotion in weeks 9 and 10
Cc = [18,20,19,17,21,6,0,19,20,18,21,19]           # stock-out in weeks 6 and 7 (flagged)
assert len(A)==len(B)==len(Cc)==12
def avg(xs): return D(sum(xs))/D(len(xs))
N["a_avg4"]=f(avg(A[-4:]),2); assert avg(A[-4:])==D("24.75")
N["b_avg4_raw"]=f(avg(B[-4:]),2); assert avg(B[-4:])==D(23)
bn=[B[6],B[7],B[10],B[11]]; assert bn==[14,16,15,16]
N["b_avg4_adj"]=f(avg(bn),2); assert avg(bn)==D("15.25")
N["b_over"]=f(avg(B[-4:])-avg(bn),2); assert avg(B[-4:])-avg(bn)==D("7.75")
N["b_over_pct"]=f((avg(B[-4:])/avg(bn)-1)*100,0); assert r((avg(B[-4:])/avg(bn)-1)*100)==D(51)
# lead time 2 weeks -> ROP effect
N["b_ltd_raw"]=f(avg(B[-4:])*2,1); N["b_ltd_adj"]=f(avg(bn)*2,1)
assert avg(B[-4:])*2==46 and avg(bn)*2==D("30.5")
# stock-out item
cn=[x for i,x in enumerate(Cc) if i not in (5,6)]
N["c_avg_all"]=f(avg(Cc),2); N["c_avg_clean"]=f(avg(cn),2)
assert sum(Cc)==198 and r(avg(Cc),2)==D("16.50") and sum(cn)==192 and avg(cn)==D("19.2")
N["c_under"]=f(avg(cn)-avg(Cc),1); assert r(avg(cn)-avg(Cc),1)==D("2.7")
rows=[]
for i in range(12):
    flag = "promotion" if (i in (8,9)) else ""
    rows.append((i+1,A[i],B[i]+0,Cc[i]))
flagB={8:"promo",9:"promo"}; flagC={5:"out of stock",6:"out of stock"}
T["ch11_series"]=table(["Week","Item A","Item B","Item B note","Item C","Item C note"],
  [(i+1,A[i],B[i],flagB.get(i,""),Cc[i],flagC.get(i,"")) for i in range(12)],["---","--:","--:","---","--:","---"])
T["ch11_avgs"]=table(["Item","Plain 4-week average (weeks 9-12)","Adjusted average","What was adjusted"],
 [("A",f(avg(A[-4:]),2),f(avg(A[-4:]),2),"Nothing: no flagged weeks"),
  ("B",f(avg(B[-4:]),2),f(avg(bn),2),"Weeks 9 and 10 left out (promotion); weeks 7, 8, 11, 12 used"),
  ("C",f(avg(Cc[-4:]),2),f(avg(Cc[-4:]),2),"Weeks 9-12 are clean; the stock-out was in weeks 6-7, so use of weeks 5-8 would understate")],["---","--:","--:","---"])
assert avg(Cc[-4:])==D("19.5") and avg(Cc[4:8])==D("11.5")
N["c_5to8"]=f(avg(Cc[4:8]),2)
# median vs mean (item B, 12 weeks)
Bs=sorted(B); N["b_med"]=f(statistics.median(B),1); N["b_mean12"]=f(avg(B),2)
assert statistics.median(B)==15.5
assert r(avg(B),2)==D("17.67") and sum(B)==212
# Forecast error: forecast for week t = average of previous n weeks (n=4 vs n=8), weeks 9..12, actual B and A
def fc(series,t,n): return avg(series[t-n:t])        # t is 0-based index of the week being forecast
def err(series,n,weeks=range(8,12)):
    es=[D(series[t])-fc(series,t,n) for t in weeks]
    return es
rowsE=[]
e4=err(A,4); e8=err(A,8)
mad4=sum(abs(e) for e in e4)/4; mad8=sum(abs(e) for e in e8)/4
bias4=sum(e4)/4; bias8=sum(e8)/4
T["ch11_fc"]=table(["Week","Actual","4-week forecast","Error (actual minus forecast)","8-week forecast","Error"],
  [(t+1,A[t],f(fc(A,t,4),2),f(D(A[t])-fc(A,t,4),2),f(fc(A,t,8),2),f(D(A[t])-fc(A,t,8),2)) for t in range(8,12)]+
  [("**Mean absolute error**","",""," **"+f(mad4,3)+"**","","**"+f(mad8,3)+"**"),
   ("**Bias (mean error)**","","","**"+f(bias4,3)+"**","","**"+f(bias8,3)+"**")],["---","--:","--:","--:","--:","--:"])
N["mad4"]=f(mad4,3); N["mad8"]=f(mad8,3); N["bias4"]=f(bias4,3); N["bias8"]=f(bias8,3)
# seasonality: 12 months, item D, two-year index approach simplified to one year
M=[40,38,42,45,50,48,44,46,55,70,95,120]; tot=sum(M); mean=D(tot)/12
idx=[D(m)/mean for m in M]; assert tot==693
mn=["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]
T["ch11_season"]=table(["Month","Units","Index (month ÷ monthly average)"],[(mn[i],M[i],f(idx[i],2)) for i in range(12)],["---","--:","--:"])
N["m_mean"]=f(mean,2); N["m_tot"]=f(tot); assert r(mean,2)==D("57.75")
N["idx_dec"]=f(idx[11],2); N["idx_feb"]=f(idx[1],2); assert r(idx[11],2)==D("2.08") and r(idx[1],2)==D("0.66")
# naive 'use last 4 months average' in Nov to plan Dec stock
last4=avg(M[7:11]); N["last4"]=f(last4,2); assert last4==D("66.5")
N["dec_gap"]=f(M[11]-last4,1); assert M[11]-last4==D("53.5")
N["dec_pct"]=f((D(M[11])/last4-1)*100,0); assert r((D(M[11])/last4-1)*100)==D(80)

# ---------------- Ch12: reorder arithmetic -----------------
S1=[22,25,21,24,23,26,22,24]; S2=[9,14,6,11,8,13,10,9]; S3=[41,38,45,52,40,47,44,43]
def sd(xs): return D(str(statistics.stdev(xs)))
Z95=D(str(round(statistics.NormalDist().inv_cdf(0.95),2))); assert Z95==D("1.64") or Z95==D("1.65")
Z=D("1.65")   # book uses 1.65, stated by the reference as about 1.65 at 95%
assert abs(D(str(statistics.NormalDist().inv_cdf(0.95)))-Z)<D("0.01")
items=[("LL-210 Cushion cover",S1,2,1),("LL-318 Ceramic jug",S2,3,2),("LL-405 Tea towel set",S3,1,1)]
rowsX=[]; CALC={}
for nm,S,L,cyc in items:
    av=avg(S); ltd=av*L; pk=D(max(S)); s_peak=(pk-av)*L; s=sd(S); s_z=Z*s*D(L).sqrt()
    CALC[nm]=dict(av=av,ltd=ltd,pk=pk,s_peak=s_peak,s=s,s_z=s_z,L=L,cyc=cyc)
    rowsX.append((nm.split()[0],f(av,2),L,f(pk),f(s_peak,1),f(s,2),f(s_z,1)))
T["ch12_ss"]=table(["Item","Average","Lead time","Highest","Peak buffer","Std dev","z buffer"],rowsX,["---","--:","--:","--:","--:","--:","--:"])
c1=CALC["LL-210 Cushion cover"]; c2=CALC["LL-318 Ceramic jug"]; c3=CALC["LL-405 Tea towel set"]
assert c1["av"]==D("23.375") and c1["pk"]==26 and r(c1["s_peak"],1)==D("5.3")
assert r(c1["s"],2)==D("1.69") ; assert r(c1["s_z"],1)==D("3.9")
assert c2["av"]==D("10") and r(c2["s"],2)==D("2.62") and r(c2["s_z"],1)==D("7.5") and r(c2["s_peak"],1)==D("12.0")
assert c3["av"]==D("43.75") and r(c3["s"],2)==D("4.40") and r(c3["s_z"],1)==D("7.3")
N["z1"]=f(c1["s_z"],1); N["z2"]=f(c2["s_z"],1); N["z3"]=f(c3["s_z"],1)
N["sd1"]=f(c1["s"],2); N["sd2"]=f(c2["s"],2); N["sd3"]=f(c3["s"],2)
# Reorder points with the owner's chosen buffer (peak-week buffer rounded up)
rows=[]; DECIDE={}
for nm,S,L,cyc in items:
    c=CALC[nm]; ss=ceil(c["s_peak"]) ; rop=c["ltd"]+ss; tgt=rop+c["av"]*cyc
    DECIDE[nm]=dict(ss=ss,rop=rop,tgt=tgt)
    rows.append((nm.split()[0],f(c["ltd"],2),ss,f(rop,2),cyc,f(c["av"]*cyc,2),f(tgt,2)))
T["ch12_rop"]=table(["Item","Lead-time units","Safety stock","Reorder point","Cycle (wks)","Cycle units","Order-up-to"],rows,["---","--:","--:","--:","--:","--:","--:"])
d1=DECIDE["LL-210 Cushion cover"]; d2=DECIDE["LL-318 Ceramic jug"]; d3=DECIDE["LL-405 Tea towel set"]
assert (d1["ss"],d2["ss"],d3["ss"])==(6,12,9); assert d1["rop"]==D("52.75") and d2["rop"]==D(42) and d3["rop"]==D("52.75")
assert d1["tgt"]==D("76.125") and d2["tgt"]==D(62) and d3["tgt"]==D("96.5")
# order quantities with positions, MOQ and pack size
def qty(pos,rop,tgt): return ceil(tgt-pos) if pos<=rop and tgt>pos else 0
def packed(q,moq,pack):
    if q==0: return 0
    q=max(q,moq); return int(math.ceil(q/pack))*pack
pos={"LL-210 Cushion cover":(40,10),"LL-318 Ceramic jug":(30,0),"LL-405 Tea towel set":(60,0)}
MOQ={"LL-210 Cushion cover":(24,12),"LL-318 Ceramic jug":(12,6),"LL-405 Tea towel set":(48,12)}
rows=[]; Q={}
for nm,*_ in items:
    oh,oo=pos[nm]; p=oh+oo; d=DECIDE[nm]; q=qty(p,d["rop"],d["tgt"]); pq=packed(q,*MOQ[nm]); Q[nm]=(p,q,pq)
    rows.append((nm.split()[0],f"{oh} + {oo}",p,f(d["rop"],2),q,f"{MOQ[nm][0]} / {MOQ[nm][1]}",pq))
T["ch12_qty"]=table(["Item","On hand + on order","Position","Reorder point","To reach level","Minimum / pack","Order"],rows,["---","--:","--:","--:","--:","--:","--:"])
assert Q["LL-210 Cushion cover"][:2]==(50,27) and Q["LL-210 Cushion cover"][2]==36
assert Q["LL-318 Ceramic jug"]==(30,32,36) ; assert Q["LL-405 Tea towel set"]==(60,0,0)
N["q1"]=Q["LL-210 Cushion cover"][1]; N["pq1"]=Q["LL-210 Cushion cover"][2]; N["q2"]=Q["LL-318 Ceramic jug"][1]; N["pq2"]=Q["LL-318 Ceramic jug"][2]
# lead-time sensitivity (item 1)
rows=[]
for L in (1,2,3,4):
    c=c1; rop=c["av"]*L+d1["ss"]; rows.append((L,f(c["av"]*L,2),d1["ss"],f(rop,2)))
T["ch12_lt"]=table(["Lead time (weeks)","Lead-time demand","Safety stock held","Reorder point"],rows,["--:","--:","--:","--:"])
assert c1["av"]*3+6==D("76.125") and c1["av"]*4+6==D("99.5") and c1["av"]*1+6==D("29.375")
# EOQ example
Dm=1248; K=D(18); h=D("3.20"); eoq=(2*D(Dm)*K/h).sqrt(); assert r(eoq,1)==D("118.5")
N["eoq"]=f(eoq,1); N["eoq_orders"]=f(D(Dm)/eoq,1); assert r(D(Dm)/eoq,1)==D("10.5")
tc=lambda q: D(Dm)/D(q)*K+D(q)/2*h
N["tc118"]=f(tc(eoq),2); N["tc50"]=f(tc(50),2); N["tc300"]=f(tc(300),2)
assert r(tc(eoq),2)==D("379.17") and r(tc(50),2)==D("529.28") and r(tc(300),2)==D("554.88")
N["lt3"]=f(c1["av"]*3+6,3); assert N["lt3"]=="76.125"
assert c1["ltd"]==D("46.75") and d1["tgt"]-50==D("26.125") and ceil(d1["tgt"]-50)==27
T["ch12_data"]=table(["Item","Weekly sales, oldest first"],[(nm,", ".join(map(str,S))) for nm,S,_,_ in items],["---","---"])

N["tc96"]=f(tc(96),2); N["tc96p"]=f((tc(96)/tc(eoq)-1)*100,1)
assert r(tc(96),2)==D("387.60") and N["tc96p"]=="2.2", (tc(96),N["tc96p"])
