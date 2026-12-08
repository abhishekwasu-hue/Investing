"""Chapters 13 (ABC and slow stock) and 14 (counts)."""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from reg import *
# ---------------- Ch13 ABC -----------------
SK=[("LL-101","Soy candle, large",620,9.50),("LL-102","Soy candle, small",900,3.20),("LL-210","Cushion cover 45 cm",1215,6.80),
("LL-211","Cushion cover 60 cm",340,9.40),("LL-318","Ceramic jug",520,11.00),("LL-319","Ceramic mug",1480,2.90),
("LL-405","Tea towel set",2275,3.60),("LL-410","Oven glove",410,4.10),("LL-502","Picture frame A5",260,5.20),
("LL-503","Picture frame A4",190,7.80),("LL-610","Throw blanket",160,24.00),("LL-611","Wool rug small",34,58.00),
("LL-720","Gift tag pack",1100,0.45),("LL-721","Wrapping paper roll",560,1.30),("LL-805","Plant pot 15 cm",300,3.90),
("LL-806","Plant pot 25 cm",120,8.50),("LL-901","Wall clock",64,19.00),("LL-902","Door stop",75,3.30),
("LL-950","Storage basket",230,9.20),("LL-960","Hook rail",140,6.10)]
assert len(SK)==20
val=[(s[0],s[1],s[2],D(str(s[3])),D(s[2])*D(str(s[3]))) for s in SK]
val.sort(key=lambda x:-x[4]); total=sum(v[4] for v in val)
cum=D(0); rows=[]; cls={}
A_CUT=D(70); B_CUT=D(90)
for i,(sku,nm,u,c,v) in enumerate(val,1):
    before=cum; cum+=v; pct=cum/total*100
    # class from cumulative share BEFORE adding the item: an item that starts below the cutoff belongs to that class
    k="A" if before/total*100<A_CUT else ("B" if before/total*100<B_CUT else "C")
    cls[sku]=k
    rows.append((sku,nm,u,f(c,2),f(v,2),f(pct,1),k))
T["ch13_abc"]=table(["SKU","Item","Units a year","Unit cost","Annual value","Cumulative %","Class"],rows,["---","---","--:","--:","--:","--:","---"])
N["abc_total"]=f(total,2)
nA=sum(1 for k in cls.values() if k=="A"); nB=sum(1 for k in cls.values() if k=="B"); nC=20-nA-nB
sh=lambda k: sum(v[4] for v in val if cls[v[0]]==k)/total*100
T["ch13_sum"]=table(["Class","Items","Share of items","Share of annual cost value"],
  [(k,n,f(D(n)/20*100,0)+"%",f(sh(k),1)+"%") for k,n in (("A",nA),("B",nB),("C",nC))],["---","--:","--:","--:"])
N.update(nA=nA,nB=nB,nC=nC,shA=f(sh("A"),1),shB=f(sh("B"),1),shC=f(sh("C"),1))
# count schedule: A counted every 4 weeks (13 a year), B every 13 weeks (4 a year), C every 26 weeks (2 a year)
FREQ={"A":13,"B":4,"C":2}
counts=nA*FREQ["A"]+nB*FREQ["B"]+nC*FREQ["C"]; N["abc_counts"]=counts; N["flat_counts"]=20*4
N["abc_counts_wk"]=f(D(counts)/52,1)
T["ch13_sched"]=table(["Class","Counted how often (example)","Counts a year per item","Items","Item-counts a year"],
 [("A","Every 4 weeks",13,nA,nA*13),("B","Every 13 weeks",4,nB,nB*4),("C","Every 26 weeks",2,nC,nC*2),("**Total**","","",20,"**"+str(counts)+"**")],["---","---","--:","--:","--:"])
# slow stock: weeks of cover and capital tied
ST=[("LL-611","Wool rug small",34,22,58.00,9),("LL-901","Wall clock",64,31,19.00,14),("LL-806","Plant pot 25 cm",120,58,8.50,16),
    ("LL-319","Ceramic mug",1480,310,2.90,0),("LL-960","Hook rail",140,95,6.10,20)]
rows=[]; tied=D(0)
for sku,nm,ann,oh,c,last in ST:
    wk=D(ann)/52; cover=D(oh)/wk; val_=D(oh)*D(str(c)); tied+=val_
    rows.append((sku,nm,oh,f(wk,2),f(cover,1),f(val_,2)))
T["ch13_cover"]=table(["SKU","Item","On hand","Avg weekly sales (annual ÷ 52)","Weeks of cover","Stock at cost"],rows,["---","---","--:","--:","--:","--:"])
N["tied"]=f(tied,2)
cov=lambda ann,oh: D(oh)/(D(ann)/52)
assert r(cov(34,22),1)==D("33.6") and r(cov(1480,310),1)==D("10.9") and r(cov(140,95),1)==D("35.3")
N["rug_cover"]=f(cov(34,22),1); N["mug_cover"]=f(cov(1480,310),1)
print("ABC classes",nA,nB,nC,[f(sh(k),1) for k in "ABC"],"counts",counts,"tied",tied)
for v in val[:8]: print(v)

# ---------------- Ch14 counts -----------------
CT=[("LL-101","Soy candle, large",118,118,118,9.50),("LL-210","Cushion cover 45 cm",76,73,73,6.80),("LL-318","Ceramic jug",44,44,44,11.00),
("LL-405","Tea towel set",210,205,205,3.60),("LL-502","Picture frame A5",38,40,40,5.20),("LL-610","Throw blanket",22,19,19,24.00),
("LL-611","Wool rug small",6,6,6,58.00),("LL-720","Gift tag pack",240,252,252,0.45),("LL-805","Plant pot 15 cm",57,57,57,3.90),
("LL-901","Wall clock",9,8,8,19.00),("LL-950","Storage basket",31,31,31,9.20),("LL-960","Hook rail",26,24,24,6.10)]
THR=D(15); rows=[]; tv=D(0); ga=D(0); stock=D(0); exact=0
for sku,nm,sysq,c1_,c2_,cost in CT:
    cost=D(str(cost)); var=c2_-sysq; val_=var*cost; tv+=val_; ga+=abs(val_); stock+=sysq*cost; exact+= (var==0)
    rows.append((sku,nm,sysq,c1_,c2_,var,f(cost,2),f(val_,2),"YES" if abs(val_)>THR else "no"))
T["ch14_sheet"]=table(["SKU","Item","System","Count 1","Count 2 (used)","Variance","Unit cost","Value of variance","Above 15?"],rows,["---","---","--:","--:","--:","--:","--:","--:","---"])
N.update(c_net=f(tv,2),c_gross=f(ga,2),c_stock=f(stock,2),c_exact=exact,c_pct=f(ga/stock*100,2),c_netpct=f(tv/stock*100,2),c_acc=f(D(exact)/12*100,1))
flag=[x for x in rows if x[-1]=="YES"]; N["c_flag"]=len(flag)
# hand-checkable: 
assert (-3)*D("6.80")==D("-20.40")
print("count",tv,ga,stock,exact,len(flag),[x[0] for x in flag])
# six-month trend
TR=[("Month 1",1240,38.60),("Month 2",1275,31.20),("Month 3",1310,24.90),("Month 4",1290,26.10),("Month 5",1330,17.60),("Month 6",1355,14.45)]
rows=[]; rate=[]
for m,sv,gv in TR:
    p=D(str(gv))/D(sv)*100; rate.append(p); rows.append((m,f(sv,2) if False else f(D(sv),2),f(D(str(gv)),2),f(p,2)+"%"))
T["ch14_trend"]=table(["Month","Stock at cost (counted items)","Gross variance value","Gross variance as % of stock"],rows,["---","--:","--:","--:"])
N["tr_first"]=f(rate[0],2); N["tr_last"]=f(rate[-1],2)
# cause summary
CAUSE=[("Counting error",5,31.20),("Unrecorded sale",4,44.70),("Supplier shortage",2,52.00),("Damage not written off",3,29.40),("Return not recorded",2,18.60),("Unknown",3,38.00)]
tot_n=sum(c[1] for c in CAUSE); tot_v=sum(D(str(c[2])) for c in CAUSE)
T["ch14_cause"]=table(["Cause code","Variances","Value","Share of value"],
 [(c[0],c[1],f(D(str(c[2])),2),f(D(str(c[2]))/tot_v*100,1)+"%") for c in CAUSE]+[("**Total**","**"+str(tot_n)+"**","**"+f(tot_v,2)+"**","**100.0%**")],["---","--:","--:","--:"])
N.update(ca_n=tot_n,ca_v=f(tot_v,2)); 
print("cause",tot_n,tot_v,[f(D(str(c[2]))/tot_v*100,1) for c in CAUSE]); print("trend",[f(x,2) for x in rate])
# pinned checks (hand-verified subsets above)
assert (nA,nB,nC)==(8,6,6) and counts==140 and tied==D("3836.5")
assert (tv,ga,stock,exact)==(D("-125.80"),D("157.40"),D("4896.50"),5) and [x[0] for x in flag]==["LL-210","LL-405","LL-610","LL-901"]
assert tot_n==19 and tot_v==D("213.90")
assert N["shA"]=="74.7" and N["shB"]=="17.3" and N["shC"]=="8.0"
assert N["tr_first"]=="3.11" and N["tr_last"]=="1.07" and N["c_pct"]=="3.21" and N["c_acc"]=="41.7"
assert sum(v[4] for v in val)==total
print("c2 ok")
