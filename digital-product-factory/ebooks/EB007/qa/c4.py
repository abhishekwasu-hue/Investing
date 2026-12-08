"""Chapters 17 (product data lab and barcodes), 18 (returns and channels), 19 (routines and measures)."""
import sys, pathlib, random; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from reg import *
# ---------------- Ch17 GTIN check digit -----------------
def check_digit(stem):
    """GS1 method as published by GS1 UK: sum alternate digits from the right (the last digit of the stem is the first alternate digit), x3, add the rest, round up to the next multiple of 10."""
    ds=[int(c) for c in stem][::-1]
    s=sum(ds[0::2])*3+sum(ds[1::2])
    return (10-s%10)%10
def valid(code): return check_digit(code[:-1])==int(code[-1])
assert check_digit("501234567000")==3 and valid("5012345670003")          # GS1 UK worked example: 12*3=36, +21 = 57, check digit 3
stems=["501234567000","840123400101","840123400118","840123400125","840123400132","840123400149"]
rows=[]; cds={}
for s in stems:
    ds=[int(c) for c in s][::-1]; a=sum(ds[0::2]); b=sum(ds[1::2]); tot=a*3+b; cd=check_digit(s); cds[s]=cd
    rows.append((s,a,a*3,b,tot,cd,s+str(cd)))
T["ch17_gtin"]=table(["12-digit start","Sum of alternate digits from the right","× 3","Sum of the others","Total","Check digit","Full 13-digit code"],rows,["---","--:","--:","--:","--:","--:","---"])
# scan log: some wrong
def full(st): return st+str(check_digit(st))
v=[full(x) for x in stems]
blind=full("840123400150")                      # contains adjacent digits 5 and 0
blind_sw=blind[:10]+blind[11]+blind[10]+blind[12:]
assert blind[10:12]=="50" and blind_sw[10:12]=="05"
t2=v[2][:5]+v[2][6]+v[2][5]+v[2][7:]            # swap adjacent digits 2 and 3 of the 3rd code... asserted below
assert v[2][5:7]=="34" and t2[5:7]=="43"
err=v[4][:11]+str((int(v[4][11])+1)%10)+v[4][12]   # change one digit
scans=[v[0],v[1],t2,v[3],err,blind,blind_sw]
res=[(c,"valid" if valid(c) else "INVALID") for c in scans]
WHAT=["Original code (the GS1 UK worked example)","Original","Two adjacent digits (3 and 4) swapped","Original","One digit changed (last data digit up by 1)","Original","Adjacent digits 5 and 0 swapped"]
T["ch17_scan"]=table(["Code as typed","What happened to it","Result of the check"],[(c,w,v) for (c,v),w in zip(res,WHAT)],["---","---","---"])
N["scan_bad"]=sum(1 for _,v in res if v=="INVALID"); N["scan_n"]=len(scans)
assert [v for _,v in res]==["valid","valid","INVALID","valid","INVALID","valid","valid"]
# transposition property by brute force
random.seed(7); undet=0; tot=0; single_undet=0
for _ in range(20000):
    st="".join(random.choice("0123456789") for _ in range(12)); code=st+str(check_digit(st))
    assert valid(code)
    i=random.randrange(13)
    # single-digit substitution
    d=random.choice([x for x in "0123456789" if x!=code[i]]); bad=code[:i]+d+code[i+1:]
    if valid(bad): single_undet+=1
    j=random.randrange(12)  # adjacent transposition of positions j, j+1
    if code[j]!=code[j+1]:
        sw=code[:j]+code[j+1]+code[j]+code[j+2:]; tot+=1
        if valid(sw): 
            undet+=1; assert abs(int(code[j])-int(code[j+1]))==5
assert single_undet==0 and undet>0 and tot>0
# exhaustive: which digit differences escape
esc=sorted({abs(a-b) for a in range(10) for b in range(10) if a!=b and (2*(a-b))%10==0}); assert esc==[5]
N["single_n"]=f(20000); N["trans_n"]=f(tot); N["trans_undet"]=f(undet)
# messy product extract
RAW=[("ll-210 ","Cushion cover 45 cm","Sage",   "45 cm","6.80","14.50","active"),
("LL-210","Cushion Cover 45cm","Sage","45 cm","6.80","14.50","active"),
("LL-211","Cushion cover 60 cm","Sage Green","60 cm","9.40","19.00","active"),
("LL-318","Ceramic jug","Cream","1 L","11.00","10.50","active"),
("LL-319","Ceramic mug","Cream","","2.90","6.50","active"),
("LL-405","Tea towel set","Navy","3 pack","3.60","£9.00","active"),
("LL-410","Oven glove","Navy","one size","4.10","9.50","active"),
("LL-502","Picture frame A5","Black","A5","5.20","11.00","discontinued"),
("LL-503","Picture frame A4","Blk","A4","7.80","15.00","active"),
("LL-610","Throw blanket","Grey","130x170 cm","24.00","","active"),
("LL-611","Wool rug  small","Natural","small","58.00","119.00","active"),
("LL-720","Gift tag pack","Kraft","12 pack","0.45","1.20","seasonal"),
("LL-805","Plant pot 15 cm","Terracotta","15 cm","3.90","8.90","active"),
("LL-901","Wall clock","Oak","30 cm","19.00","44.00","active")]
COLOURS={"Sage","Cream","Navy","Black","Grey","Natural","Kraft","Terracotta","Oak"}
issues=[]
seen={}
for i,(sku,nm,col,sz,cost,pr,st) in enumerate(RAW,1):
    key=sku.strip().upper()
    if sku!=sku.strip() or sku!=sku.upper(): issues.append((i,"SKU","Spaces or lower case around the code","Trim and use capitals"))
    if key in seen: issues.append((i,"SKU",f"Same code as row {seen[key]} after trimming and capitals","Decide which row is the real product; never merge on a guess"))
    else: seen[key]=i
    if col not in COLOURS or col=="Blk": issues.append((i,"Colour",f"\"{col}\" is not on the fixed colour list","Map to the list value"))
    if not sz: issues.append((i,"Size","Missing","Ask the supplier or check the item"))
    if not pr: issues.append((i,"Price","Missing","Look up the approved price"))
    elif not pr.replace(".","").isdigit(): issues.append((i,"Price",f"\"{pr}\" contains a symbol","Store the number only; the currency is a setting"))
    elif D(pr)<D(cost): issues.append((i,"Price",f"Price {pr} is below cost {cost}","Check both numbers; a price below cost needs the owner's written decision"))
    if "  " in nm: issues.append((i,"Name","Double space","Remove the extra space"))
    if "45cm" in nm: issues.append((i,"Name","Size written without a space (45cm)","Follow the pattern: 45 cm"))
    if "Cushion Cover" in nm: issues.append((i,"Name","Capital C in Cover differs from the naming pattern","Follow the pattern"))
T["ch17_issues"]=table(["Row","Field","Problem found","Suggested next step (a person decides)"],issues,["--:","---","---","---"])
N["iss_n"]=len(issues); N["iss_rows"]=len({i[0] for i in issues})
by={}
for i in issues: by[i[1]]=by.get(i[1],0)+1
N["iss_by"]=", ".join(f"{k} {v}" for k,v in sorted(by.items()))
assert len(issues)==11 and by=={"SKU":2,"Name":3,"Colour":2,"Price":3,"Size":1}
# ---------------- Ch18 returns and channels -----------------
orders=600
RS=[("Wrong size or fit",14),("Changed mind",11),("Faulty",7),("Damaged on arrival",6),("Not as described",5),("Arrived too late",2)]
n_ret=sum(c for _,c in RS); assert n_ret==45
T["ch18_reasons"]=table(["Reason recorded","Returns","Share of returns","Per 100 orders"],
  [(a,c,f(D(c)/n_ret*100,1)+"%",f(D(c)/orders*100,2)) for a,c in RS]+[("**Total**","**45**","**100.0%**","**"+f(D(n_ret)/orders*100,2)+"**")],["---","--:","--:","--:"])
assert f(D(n_ret)/orders*100,2)=="7.50" and f(D(14)/n_ret*100,1)=="31.1" and f(D(14)/orders*100,2)=="2.33"
N.update(ret_rate=f(D(n_ret)/orders*100,1),orders=orders,n_ret=n_ret)
# preventable with a better product page (wrong size + not as described)
prev=14+5; N["prev_n"]=prev; N["prev_pct"]=f(D(prev)/n_ret*100,1); assert N["prev_pct"]=="42.2"
GR=[("Resaleable as new",28,D("18.00"),D("1.00")),("Resaleable with a mark (sold at 70% of price)",9,D("18.00"),D("0.70")),("Repair first (not counted as stock)",4,D("18.00"),D("0")),("Dispose",4,D("18.00"),D("0"))]
tot=0; rec=D(0); rows=[]
for nm,n,pr,fac in GR:
    v=n*pr*fac; tot+=n; rec+=v; rows.append((nm,n,f(pr,2),f(fac*100,0)+"%",f(v,2)))
rows.append(("**Total**","**"+str(tot)+"**","","","**"+f(rec,2)+"**"))
T["ch18_grade"]=table(["Grade","Units","Selling price","Resale value kept","Value of units that can be sold"],rows,["---","--:","--:","--:","--:"])
assert tot==45 and rec==D("617.40") and 45*D("18.00")-rec==D("192.60")
N.update(g_rec=f(rec,2),g_loss=f(45*D("18.00")-rec,2),g_full=f(45*D("18"),2))
# channel buffers
BU=[("LL-210 Cushion cover",11,3,1),("LL-318 Ceramic jug",5,2,1),("LL-720 Gift tag pack",30,8,2),("LL-611 Wool rug",1,0,1)]
rows=[]
for nm,oh,peak_other,gap in BU:
    buf=peak_other*gap; avail=max(oh-buf,0); rows.append((nm,oh,peak_other,gap,buf,avail))
T["ch18_buffer"]=table(["Item","On hand in the single source","Peak daily sales through other channels","Days between updates to the marketplace","Buffer (peak sales × days)","Quantity shown on the marketplace"],rows,["---","--:","--:","--:","--:","--:"])
assert [x[4] for x in rows]==[3,2,16,0] and [x[5] for x in rows]==[8,3,14,1]
# oversell walk-through
T["ch18_oversell"]=table(["Time","Event","Source stock","Marketplace shows"],
 [("09:00","Update sent","3","3"),("11:30","Two sold at the till (recorded in the source at once)","1","3 (update not yet sent)"),("12:10","Two sold on the marketplace","1 − 2 = −1","1 after the next update"),("Result","One order cannot be filled: held, and the owner decides","−1","")],["---","---","--:","---"])
assert 3-2-2==-1
# ---------------- Ch19 weekly measures -----------------
KP=[("Stock-outs on A-class items",[5,4,3,2],"count","lower"),("Oversell incidents",[3,2,2,0],"count","lower"),("Price mismatches found by the weekly check",[6,4,3,1],"count","lower"),
    ("Count accuracy (items with zero variance ÷ items counted)",[(5,12),(6,12),(7,12),(8,12)],"%","higher"),("Supplier deliveries on time",[(3,5),(4,5),(3,5),(4,5)],"%","higher")]
rows=[]
for nm,vals,kind,d in KP:
    if kind=="%":
        pct=[D(a)/D(b)*100 for a,b in vals]; cells=[f(p,0)+"%" for p in pct]; ch=f(pct[-1]-pct[0],0)+" pts"
    else:
        cells=[str(v) for v in vals]; ch=("+" if vals[-1]-vals[0]>0 else "")+str(vals[-1]-vals[0])
    rows.append((nm,*cells,ch))
T["ch19_kpi"]=table(["Measure","Week 1","Week 2","Week 3","Week 4","Change, week 1 to 4"],rows,["---","--:","--:","--:","--:","--:"])
assert rows[3][1:]==("42%","50%","58%","67%","25 pts") and rows[4][1:]==("60%","80%","60%","80%","20 pts") and rows[0][-1]=="-3" and rows[1][-1]=="-3"
print("c4 ok")
