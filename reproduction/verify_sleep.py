"""Exact enumeration of fictional weekly release histories. Python >=3.9, no dependencies."""
from fractions import Fraction as F
from itertools import product
from functools import lru_cache
from pathlib import Path
import csv
from decimal import Decimal, ROUND_HALF_UP
def rnd(x,n=2):
    f=F(x); return (Decimal(f.numerator)/Decimal(f.denominator)).quantize(Decimal(10)**-n, rounding=ROUND_HALF_UP)
R, B0, q, u, T = 2, F(24), F(1, 2), F(4), 4
POLICIES = ('Early bird', 'Fixed calendar', 'Threshold alarm', 'FOMO (fixed alarm)', 'Oversleeper', 'Hindsight oracle')
def history(path):
    b = [B0]
    for j in path:
        b.append(b[-1] * (q if j else 1))
    return b
def enumerate_rows(p=F(1,2)):
    for path in product((0,1), repeat=T):
        b = history(path)
        alarm = next((t for t,x in enumerate(b) if p*(1-q)*x <= u), T)
        oracle = min(range(T+1), key=lambda t: R+b[t]+u*t)
        weight = p**sum(path)*(1-p)**(T-sum(path))
        for i,t in enumerate((0,2,alarm,alarm,T,oracle)):
            spent = R+b[t]+(2*t if i == 3 else 0)
            yield (path,POLICIES[i],t,b[t],spent,spent+u*t,weight)
def summary(p=F(1,2)):
    rows=list(enumerate_rows(p))
    out={}
    for policy in POLICIES:
        r=[x for x in rows if x[1]==policy]
        out[policy] = (*(sum(x[i]*x[-1] for x in r) for i in (2,4,5)),max(x[5] for x in r if x[-1]))
    return out
def bellman(p, rate, h, b):
    @lru_cache(None)
    def v(n,b):
        if not n: return b
        return min(b, rate+p*v(n-1,b*q)+(1-p)*v(n-1,b))
    return R+v(h,b)
def main():
    assert [R+B0*q**t+u*t for t in range(T+1)]==[26,18,16,17,F(39,2)]
    expected=[(0,26,26,26),(2,F(31,2),F(47,2),34),(F(15,8),F(59,4),F(89,4),42),
              (F(15,8),F(37,2),26,50),(4,F(307,32),F(819,32),42),(F(13,8),F(109,8),F(161,8),26)]
    s=summary()
    assert list(s.values())==expected
    assert bellman(F(1,2),u,T,B0)==F(89,4)
    assert bellman(F(1,2),F(6),T,B0)==26 # FOMO-aware reoptimization; equality at t=0.
    for p in [F(i,100) for i in range(1,101)] + [F(1,3)]:
        assert summary(p)['Threshold alarm'][2]==bellman(p,u,T,B0)
    # Check the action-level criterion independently on many small exact states, including ties.
    checks=0
    for p in (F(0),F(1,3),F(1,2),F(1)):
        for h in range(1,5):
            for b in (F(0),F(4),F(12),F(16),F(24),F(48),F(96)):
                for rate in (F(0),F(4),F(6),F(10)):
                    wake=R+b
                    wait=rate+p*bellman(p,rate,h-1,b*q)+(1-p)*bellman(p,rate,h-1,b)
                    assert (wait<wake)==(p*(1-q)*b>rate)
                    assert (wait==wake)==(p*(1-q)*b==rate)
                    checks+=1
    # No release can reduce friction when q=1; p=0 is likewise degenerate.
    boundary_checks=0
    for pp, qq in [(F(0), F(1,2)), (F(0), F(1)), (F(1,3), F(1)), (F(1), F(1))]:
        for rate in (F(0), F(4), F(10)):
            @lru_cache(None)
            def v_boundary(h,b):
                if not h:
                    return b
                return min(b, rate+pp*v_boundary(h-1,qq*b)+(1-pp)*v_boundary(h-1,b))
            for h in range(5):
                for b in (F(0), F(4), F(24), F(96)):
                    assert v_boundary(h,b)==b
                    boundary_checks+=1
    print(f'PASS: {boundary_checks} degenerate probability/update boundary checks.')
    gap=s[POLICIES[0]][2]-s[POLICIES[-1]][2]
    assert gap==F(47,8)
    print('policy | mean weeks | mean spent | mean bill | worst | saved %')
    for k,(t,spent,bill,worst) in s.items():
        print(f'{k:21} | {rnd(t):5.2f} | {rnd(spent):5.2f} | {rnd(bill):5.2f} | {rnd(worst,1):5.1f} | {rnd(100*(26-bill)/gap,1):5.1f}')
    with (Path(__file__).parent/'all_paths.csv').open('w',newline='') as fp:
        wr=csv.writer(fp);wr.writerow(('release_bits','policy','wake_week','friction_h','spent_h','bill_h_equivalent','probability'))
        for path,*x in enumerate_rows():wr.writerow((''.join(map(str,path)),*x))
    print(f'PASS: 16 histories x 6 policies; 101 probability DP comparisons; {checks} exact action checks.')
if __name__=='__main__': main()
