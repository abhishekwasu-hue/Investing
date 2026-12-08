"""Chapter 22 exercises with answer key, chapter 20 test arithmetic, chapter 21 case numbers."""
import sys, pathlib, statistics; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from reg import *
Q=[]; A=[]
def ex(q,a): Q.append(q); A.append(a)
avg=lambda xs: D(sum(xs))/D(len(xs))
# 1
s=[18,21,17,20]; ma=avg(s); rop=ma*3+8; assert ma==19 and rop==65
ex(f"Weekly sales for the last four weeks were {', '.join(map(str,s))}. Lead time is 3 weeks and safety stock is 8 units. Find the four-week average and the reorder point.",
   f"Average = ({sum(s)}) ÷ 4 = {f(ma,2)}. Lead-time demand = {f(ma,2)} × 3 = {f(ma*3,2)}. Reorder point = {f(ma*3,2)} + 8 = {f(rop,2)}.")
# 2
s=[12,14,13,40,38,13,15,14]; plain=avg(s[-4:]); adj=avg([s[2],s[5],s[6],s[7]]); assert plain==D("20") and adj==D("13.75")
ex(f"Eight weeks of sales: {', '.join(map(str,s))}. Weeks 4 and 5 were a promotion. Find the plain average of the last four weeks and the adjusted average that uses the last four weeks that were not promotions.",
   f"Plain: ({'+'.join(map(str,s[-4:]))}) ÷ 4 = {f(plain,2)}. Adjusted: weeks 3, 6, 7, 8 = ({s[2]}+{s[5]}+{s[6]}+{s[7]}) ÷ 4 = {f(adj,2)}. The plain figure is {f((plain/adj-1)*100,1)}% higher because it still holds a promotion week.")
assert r((plain/adj-1)*100,1)==D("45.5")
# 3
av=15; L=2; ss=10; cyc=1; pos=20+8; rop=av*L+ss; tgt=rop+av*cyc; q=tgt-pos; pk=int(-(-q//12))*12; assert (rop,tgt,q)==(40,55,27) and max(24,pk)==36
ex("Average demand is 15 units a week, lead time 2 weeks, safety stock 10, order cycle 1 week. On hand 20, on order 8. The supplier sells in packs of 12 with a minimum order of 24. Should you order, and how many?",
   f"Reorder point = 15 × 2 + 10 = {rop}. Position = 20 + 8 = {pos}, which is at or below {rop}, so order. Order-up-to level = {rop} + 15 × 1 = {tgt}. Quantity to reach it = {tgt} − {pos} = {q}. Round up to whole packs of 12: {pk}. The minimum of 24 is met. Order {pk}.")
# 4
s=[30,34,28,41,33,36,31,35]; av=avg(s); buf=(D(max(s))-av)*2; assert av==D("33.5") and buf==15
ex(f"Eight weeks of sales: {', '.join(map(str,s))}. Lead time is 2 weeks. Using the peak-week buffer method (highest week minus average, times lead time), what is the buffer?",
   f"Average = {sum(s)} ÷ 8 = {f(av,2)}. Highest week = {max(s)}. Buffer = ({max(s)} − {f(av,2)}) × 2 = {f(buf,0)} units.")
# 5
sd=D(str(statistics.stdev(s))); z=D("1.65")*sd*D(4).sqrt(); assert r(sd,2)==D("4.04") and r(z,1)==D("13.3")
ex("Using the same eight weeks, find the standard deviation of weekly demand (sample standard deviation, as the spreadsheet function STDEV gives) and the z-method buffer for a lead time of 4 weeks with z = 1.65.",
   f"Standard deviation = {f(sd,2)}. Buffer = 1.65 × {f(sd,2)} × √4 = 1.65 × {f(sd,2)} × 2 = {f(z,1)} units. Compare it with the peak-week buffer: two methods give two different answers, and the owner chooses.")
# 6
c=D(8); p=c*D("1.6"); m=(p-c)/p*100; assert p==D("12.80") and m==D("37.5")
ex("A product costs 8.00 and you add a 60% markup. What is the price, and what is the margin as a percentage of the price?",
   f"Price = 8.00 × 1.60 = {f(p,2)}. Margin per unit = {f(p-c,2)}. Margin on price = {f(p-c,2)} ÷ {f(p,2)} = {f(m,1)}%. A 60% markup is a {f(m,1)}% margin.")
# 7
shelf=D("33.00"); net=shelf/D("1.10"); c=D(21); m=(net-c)/net*100; assert net==D("30.00") and m==D("30.0")
ex("A shelf price of 33.00 includes a sales tax of 10% (an invented rate for this exercise). The cost is 21.00. What is the price before tax, and the margin on it?",
   f"Price before tax = 33.00 ÷ 1.10 = {f(net,2)}. Margin = ({f(net,2)} − 21.00) ÷ {f(net,2)} = {f(m,1)}%. (Using 33.00 instead would wrongly give {f((shelf-c)/shelf*100,1)}%.)")
assert r((shelf-c)/shelf*100,1)==D("36.4")
# 8
cost=D(5); price=D(15); lad=[(20,10),(40,14),(60,10)]; rev=D(0); sold=0; lines=[]
for pc,u in lad:
    pp=price*(1-D(pc)/100); rev+=pp*u; sold+=u; lines.append(f"{pc}% off = {f(pp,2)} × {u} = {f(pp*u,2)}")
mg=rev-cost*sold; left=40-sold; assert rev==D("12")*10+D("9")*14+D("6")*10 and rev==D("306.00") and mg==D("306")-D(5)*34 and mg==D("136.00") and left==6
ex("Cost 5.00, original price 15.00, 40 units. Week 1: 20% off, 10 sold. Week 2: 40% off, 14 sold. Week 3: 60% off, 10 sold. Find revenue, margin on the units sold, and the stock left at cost.",
   f"{'; '.join(lines)}. Revenue = {f(rev,2)}. Units sold = {sold}, cost of those = {f(cost*sold,2)}, margin = {f(mg,2)}. Left: {left} units, cost {f(cost*left,2)}.")
# 9
c=D(20); p=D(50); need=(p-c)/(p*D("0.8")-c); assert need==D("1.5")
ex("Cost 20.00, price 50.00. You are considering 20% off. How many more units must you sell, as a percentage, to earn the same total margin?",
   f"New price = 40.00. Margin per unit falls from 30.00 to 20.00. Units needed = 30 ÷ 20 = 1.5 times the old volume, so 50% more units.")
# 10
V=[("P",5200),("Q",3100),("R",900),("S",450),("T",250),("U",100)]; tot=sum(v for _,v in V); cum=0; lines=[]
for k,v in V:
    before=D(cum)/tot*100; cl="A" if before<70 else ("B" if before<90 else "C"); cum+=v; lines.append((k,v,f(D(cum)/tot*100,1),cl))
assert tot==10000 and [l[3] for l in lines]==["A","A","B","C","C","C"] and [l[2] for l in lines]==["52.0","83.0","92.0","96.5","99.0","100.0"]
ex("Six items have annual cost values of P 5,200; Q 3,100; R 900; S 450; T 250; U 100. Classify them with this book's example rule: an item is A if the cumulative share before it is under 70%, B if under 90%, otherwise C.",
   "; ".join(f"{k}: value {f(v)}, cumulative {c}%, class {cl}" for k,v,c,cl in lines)+". Total value 10,000. Note that Q starts at 52.0% (under 70%) so it is A even though it ends at 83.0%.")
# 11
CT=[("a",40,38,D("2.50")),("b",12,12,D("9.00")),("c",25,28,D("4.00")),("d",8,5,D("12.00")),("e",60,59,D("1.50"))]
net=sum((c-s)*u for _,s,c,u in CT); gross=sum(abs(c-s)*u for _,s,c,u in CT); fl=[k for k,s,c,u in CT if abs((c-s)*u)>10]; stock=sum(s*u for _,s,c,u in CT)
assert net==D("-30.5") and gross==D("54.5") and fl==["c","d"] and stock==D("494")
ex("Count sheet (system, counted, unit cost): a 40, 38, 2.50; b 12, 12, 9.00; c 25, 28, 4.00; d 8, 5, 12.00; e 60, 59, 1.50. Threshold 10.00. Find each variance value, the net and gross totals, and the items to investigate.",
   f"a: −2 × 2.50 = −5.00; b: 0; c: +3 × 4.00 = +12.00; d: −3 × 12.00 = −36.00; e: −1 × 1.50 = −1.50. Net = {f(net,2)}. Gross (ignoring signs) = {f(gross,2)}. Above 10.00 in absolute value: c (+12.00) and d (−36.00). Stock at system quantities and cost = {f(stock,2)}; gross variance = {f(gross/stock*100,1)}% of it.")
assert r(gross/stock*100,1)==D("11.0")
# 12 shrinkage percentage
g=D("62.40"); st=D("3120.00"); assert g/st*100==D(2)
ex("A month's counts show gross variance of 62.40 on counted stock of 3,120.00 at cost. What is the gross variance as a percentage of stock, and why must you not set a target from one month?",
   "62.40 ÷ 3,120.00 = 2.00%. One month of a records clean-up reflects the cleaning, not the true rate; wait for several months of reliable counts before setting a target.")
# 13
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import c4
stem="840123400200"; cd=c4.check_digit(stem); code=stem+str(cd); assert c4.valid(code)
bad=code[:-1]+str((cd+3)%10); assert not c4.valid(bad)
ds=[int(x) for x in stem][::-1]; a=sum(ds[0::2]); b=sum(ds[1::2])
ex(f"Find the check digit for the 12-digit start {stem}, using the method in Chapter 17. Then say whether {bad} is a valid code.",
   f"Digits from the right, alternate ones: {' + '.join(str(x) for x in ds[0::2])} = {a}; × 3 = {a*3}. The others: {' + '.join(str(x) for x in ds[1::2])} = {b}. Total = {a*3+b}. The next multiple of 10 is {(a*3+b+9)//10*10}, so the check digit is {cd} and the full code is {code}. The code {bad} ends in {bad[-1]}, not {cd}, so it is invalid.")
# 14 supplier
late=[0,0,2,0,1]; ordq=[50,50,50,50,50]; rec=[50,46,50,50,50]; dmg=[0,0,0,2,0]
ot=sum(1 for x in late if x==0); fill=D(sum(rec)-sum(dmg))/D(sum(ordq))*100; full=sum(1 for o,rc,dm in zip(ordq,rec,dmg) if o==rc and dm==0)
otif=sum(1 for l,o,rc,dm in zip(late,ordq,rec,dmg) if l==0 and o==rc and dm==0); assert (ot,full,otif)==(3,3,1) and fill==D("97.6")
ex("Five deliveries of 50 units each. Days late: 0, 0, 2, 0, 1. Units received: 50, 46, 50, 50, 50. Units damaged: 0, 0, 0, 2, 0. Find on time, in full and undamaged, on time and in full, and usable units as a percentage of ordered.",
   f"On time: 3 of 5 (deliveries 1, 2, 4). In full and undamaged: 3 of 5 (deliveries 1, 3, 5). On time and in full: only delivery 1 (delivery 2 is on time but short; delivery 4 is on time but has damaged units), so {otif} of 5. Usable units = {sum(rec)} − {sum(dmg)} = {sum(rec)-sum(dmg)} of {sum(ordq)} = {f(fill,1)}%.")
# 15
ex("In a month there were 480 orders and 36 returns; 9 returns were for wrong size. Find the return rate and the share of returns that were wrong size.",
   f"Return rate = 36 ÷ 480 = {f(D(36)/480*100,1)}%. Wrong size share = 9 ÷ 36 = {f(D(9)/36*100,0)}% of returns, or {f(D(9)/480*100,2)} per 100 orders.")
assert D(36)/480*100==D("7.5") and D(9)/36*100==25
# 16
buf=4*2; shown=15-buf; assert (buf,shown)==(8,7)
ex("An item has 15 units in the single source. Peak daily sales through other channels are 4 units, and the marketplace is updated every 2 days. What buffer, and what quantity is shown on the marketplace?",
   f"Buffer = 4 × 2 = {buf}. Shown = 15 − {buf} = {shown}.")
# 17
cover=D(90)/(D(260)/52); assert cover==D(18)
ex("90 units are on hand and 260 were sold in the last 52 weeks. How many weeks of cover is that?",
   "Weekly sales = 260 ÷ 52 = 5. Weeks of cover = 90 ÷ 5 = 18.0 weeks.")
# 18 prompt test
res=["pass"]*16+["minor"]*3+["fail"]; rate=D(res.count("pass"))/20*100; assert rate==80
ex("You tested a prompt on 20 synthetic cases: 16 correct, 3 with a minor error a person would fix, 1 wrong. Four of the 20 were cases that must go to a person, and all four were sent there. Report the result, and say what it does and does not show.",
   f"16 of 20 fully correct = {f(rate,0)}%; 19 of 20 usable after a person's check = 95%. All four must-escalate cases were escalated. It shows how this prompt behaved on these 20 cases. It does not show how it will behave on real data or on other cases; keep checking a sample of real outputs.")
# tests lead time sanity: 2 weeks vs 3
T["ch22_q"]="\n".join(f"{i}. {q}" for i,q in enumerate(Q,1))+"\n"
T["ch22_a"]="\n".join(f"{i}. {a}" for i,a in enumerate(A,1))+"\n"
N["n_ex"]=len(Q)
print("c5 ok",len(Q))
# ---- chapter 20 test example ----
assert D(16)/20*100==80 and D(19)/20*100==95
# ---- chapter 21 case numbers ----
cA=(D("23")*2+6)-(D("15.25")*2+6); capA=cA*D("8.00"); assert cA==D("15.5") and capA==D("124.00")
N.update(caseA_units=f(cA,1),caseA_cap=f(capA,2))
latew=D("11.1")/7; ltd_q=D(14)*1; ltd_a=D(14)*latew; extra=ltd_a-ltd_q
assert r(latew,3)==D("1.586") and r(ltd_a,1)==D("22.2") and r(extra,1)==D("8.2")
N.update(caseB_ltd=f(ltd_a,1),caseB_extra=f(extra,1))
loss=6*4*D("2.50"); assert loss==D("60.00"); N["caseC_loss"]=f(loss,2)
