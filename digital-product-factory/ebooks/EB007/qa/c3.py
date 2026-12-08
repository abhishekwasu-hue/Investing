"""Chapters 15 (suppliers) and 16 (pricing and markdown)."""
import sys, pathlib, statistics; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from reg import *
# ---------------- Ch15 suppliers -----------------
SUP={
 "Northfield Ceramics (quoted 14 days)":dict(q=14,late=[0,0,1,0,0,2,0,0,0,1],ordd=[120,60,96,48,120,72,60,96,48,120],rec=[120,60,96,48,114,72,60,96,48,120],dmg=[0,0,2,0,0,0,0,1,0,0]),
 "Brightwave Textiles (quoted 10 days)":dict(q=10,late=[0,3,0,5,0,0,4,0,2,0],ordd=[200,150,200,100,200,150,200,100,150,200],rec=[200,150,180,100,200,150,200,90,150,200],dmg=[0,0,0,0,3,0,0,0,0,0]),
 "Cornerstone Candles (quoted 7 days)":dict(q=7,late=[2,4,6,3,5,2,7,4,3,5],ordd=[80]*10,rec=[80,80,72,80,80,64,80,80,80,80],dmg=[0,0,0,4,0,0,0,0,0,0]),
}
rows=[]; SM={}
for nm,s in SUP.items():
    n=10; ot=sum(1 for x in s["late"] if x==0); full=sum(1 for o,rc,dm in zip(s["ordd"],s["rec"],s["dmg"]) if rc==o and dm==0)
    otif=sum(1 for l,o,rc,dm in zip(s["late"],s["ordd"],s["rec"],s["dmg"]) if l==0 and rc==o and dm==0)
    fill=D(sum(s["rec"])-sum(s["dmg"]))/D(sum(s["ordd"]))*100
    act=[s["q"]+l for l in s["late"]]; mean=D(sum(act))/n; sd=D(str(statistics.stdev(act)))
    SM[nm]=dict(ot=ot,full=full,otif=otif,fill=fill,mean=mean,sd=sd,maxl=max(s["late"]))
    rows.append((nm,f"{ot} of 10",f"{full} of 10",f"{otif} of 10",f(fill,1)+"%",f(mean,1),f(sd,2),max(s["late"])))
T["ch15_score"]=table(["Supplier","On time","In full and undamaged","On time and in full","Usable units ÷ ordered","Mean actual lead time (days)","Std dev of lead time","Latest (days)"],rows,["---","--:","--:","--:","--:","--:","--:","--:"])
ks=list(SUP); a,b,c=[SM[k] for k in ks]
N.update(a_fill=f(a["fill"],1),b_fill=f(b["fill"],1),c_fill=f(c["fill"],1),a_mean=f(a["mean"],1),b_mean=f(b["mean"],1),c_mean=f(c["mean"],1))
assert (a["ot"],a["full"],a["otif"])==(7,7,5) and (b["ot"],b["full"],b["otif"])==(6,7,3) and (c["ot"],c["full"],c["otif"])==(0,7,0)
assert N["a_fill"]=="98.9" and N["b_fill"]=="98.0" and N["c_fill"]=="96.5"
assert (N["a_mean"],N["b_mean"],N["c_mean"])==("14.4","11.4","11.1")
_x=({k:(v["ot"],v["full"],v["otif"],f(v["fill"],1),f(v["mean"],1),f(v["sd"],2)) for k,v in SM.items()})
# buffer for lateness: extra days of demand to cover the latest delivery seen
dd=D("3.4")   # an invented item selling 3.4 units a day
rows=[(nm.split(" (")[0],SM[nm]["maxl"],f(dd*SM[nm]["maxl"],1)) for nm in ks]
T["ch15_late"]=table(["Supplier","Latest delivery (days late)","Extra units to cover it at 3.4 units a day"],rows,["---","--:","--:"])
assert [dd*SM[k]["maxl"] for k in ks]==[D("6.8"),D("17.0"),D("23.8")]
# receiving discrepancy and credit
ordq,recq,dm,cost=96,90,2,D("6.80")
short=ordq-recq; credit=D(short)*cost; dmg_c=D(dm)*cost
T["ch15_credit"]=table(["Line","Ordered","Delivered","Damaged","Short","Unit cost","Credit to request"],
 [("LL-210 Cushion cover 45 cm",ordq,recq,dm,short,f(cost,2),f(credit,2)),("Damaged units (separate line)","","",dm,"",f(cost,2),f(dmg_c,2)),("**Total credit to request**","","","","","","**"+f(credit+dmg_c,2)+"**")],["---","--:","--:","--:","--:","--:","--:"])
assert short==6 and credit==D("40.80") and dmg_c==D("13.60") and credit+dmg_c==D("54.40")
N["credit_total"]=f(credit+dmg_c,2); N["credit_short"]=f(credit,2)
# ---------------- Ch16 pricing -----------------
cost=D(10)
rows=[]
for mk in (20,30,40,50,75,100):
    p=cost*(1+D(mk)/100); mg=(p-cost)/p*100; rows.append((f"{mk}%",f(p,2),f(p-cost,2),f(mg,1)+"%"))
T["ch16_markup"]=table(["Markup on cost","Price (cost 10.00)","Margin per unit","Margin as % of price"],rows,["--:","--:","--:","--:"])
assert r(cost*D("1.5"),2)==D("15.00") and r((D(5)/D(15))*100,1)==D("33.3") and r(D(10)/D(20)*100,1)==D("50.0")
rows=[]
for m in (30,40,50,60):
    p=cost/(1-D(m)/100); rows.append((f"{m}%",f(p,2),f((p-cost)/cost*100,1)+"%"))
T["ch16_margin"]=table(["Target margin on price","Price needed (cost 10.00)","Equivalent markup on cost"],rows,["--:","--:","--:"])
assert r(cost/D("0.6"),2)==D("16.67") and r((cost/D("0.6")-cost)/cost*100,1)==D("66.7") and r(cost/D("0.5"),2)==D("20.00")
# tax-inclusive price (invented tax rate 10%)
rate=D("0.10"); shelf=D("24.20"); net=shelf/(1+rate); tax=shelf-net; cst=D("13.00")
assert net==D("22.00") and tax==D("2.20")
mg_net=(net-cst)/net*100; mg_wrong=(shelf-cst)/shelf*100
T["ch16_tax"]=table(["Step","Working","Result"],
 [("Shelf price (includes the invented 10% tax)","given","24.20"),("Price before tax","24.20 ÷ 1.10","22.00"),("Tax inside the price","24.20 − 22.00","2.20"),
  ("Cost","given","13.00"),("Margin on the price before tax","(22.00 − 13.00) ÷ 22.00",f(mg_net,1)+"%"),("Wrong: margin on the tax-inclusive price","(24.20 − 13.00) ÷ 24.20",f(mg_wrong,1)+"%")],["---","---","--:"])
assert r(mg_net,1)==D("40.9") and r(mg_wrong,1)==D("46.3")
N.update(mg_net=f(mg_net,1),mg_wrong=f(mg_wrong,1))
# price points
cst=D("6.10"); target=cst*2; opts=[D("11.99"),D("12.20"),D("12.50"),D("12.99")]
rows=[(f(p,2),f(p-cst,2),f((p-cst)/p*100,1)+"%") for p in opts]
T["ch16_points"]=table(["Candidate shelf price (cost 6.10)","Margin per unit","Margin as % of price"],rows,["--:","--:","--:"])
assert r((D("11.99")-cst)/D("11.99")*100,1)==D("49.1") and r((D("12.99")-cst)/D("12.99")*100,1)==D("53.0")
# markdown ladder vs single cut
cost=D(12); price=D(29); units=60
ladder=[(20,14),(35,18),(50,16)]
rows=[]; rev=D(0); sold=0
for pc,u in ladder:
    p=price*(1-D(pc)/100); rev+=p*u; sold+=u; rows.append((f"Week {len(rows)+1}",f"{pc}% off",f(p,2),u,f(p*u,2),f((p-cost)*u,2)))
left=units-sold; lm=rev-cost*sold
rows.append(("**Ladder total**","","",f"**{sold}**","**"+f(rev,2)+"**","**"+f(lm,2)+"**"))
T["ch16_ladder"]=table(["Week","Price step","Price","Units sold","Revenue","Margin"],rows,["---","---","--:","--:","--:","--:"])
assert sold==48 and left==12 and r(rev,2)==D("896.10") and r(lm,2)==D("320.10")
p40=price*D("0.6"); s40=38; rev40=p40*s40; m40=rev40-cost*s40
assert p40==D("17.40") and r(rev40,2)==D("661.20") and r(m40,2)==D("205.20")
T["ch16_compare"]=table(["Plan","Units sold","Revenue","Margin on sold units","Units left","Cost of units left"],
 [("Ladder: 20%, 35%, 50% off",sold,f(rev,2),f(lm,2),left,f(cost*left,2)),("One cut: 40% off for the same 3 weeks",s40,f(rev40,2),f(m40,2),units-s40,f(cost*(units-s40),2))],["---","--:","--:","--:","--:","--:"])
assert cost*left==144 and cost*(units-s40)==264
N.update(lad_rev=f(rev,2),lad_m=f(lm,2),one_rev=f(rev40,2),one_m=f(m40,2),left_lad=left,left_one=units-s40,lcost=f(cost*left,0),ocost=f(cost*(units-s40),0))
# promotion volume needed to keep margin money
cost=D(12); price=D(29); um=price-cost; rows=[]
for cut in (10,15,20,25,30):
    p=price*(1-D(cut)/100); m=p-cost; need=um/m; rows.append((f"{cut}%",f(p,2),f(m,2),f((need-1)*100,1)+"%"))
T["ch16_vol"]=table(["Price cut","New price","New margin per unit","Extra units needed to keep the same margin money"],rows,["--:","--:","--:","--:"])
assert um==17 and r(price*D("0.8"),2)==D("23.20") and r(D(17)/D("11.20"),4)==D("1.5179") and r((D(17)/D("11.20")-1)*100,1)==D("51.8")
N["need20"]=f((um/(price*D("0.8")-cost)-1)*100,1); 
cuts={c:(um/(price*(1-D(c)/100)-cost)-1)*100 for c in (10,15,20,25,30)}
N["need30"]=f(cuts[30],1); print({c:f(v,1) for c,v in cuts.items()})
# stop rule applied
wk=[("Week 1",14),("Week 2",9),("Week 3",5)]
print("c3 ok")
