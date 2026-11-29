"""Rebuild all certified generating functions and check the catalog ledger.

Run next to automata.py and sequence-certificates.json. Standard library only.
Polynomial coefficient arrays in the ledger are in ascending powers of x.
"""
from fractions import Fraction
from functools import cache
from hashlib import sha256
from pathlib import Path
import json
from automata import actual, certify


def trim(a):
    a = list(a)
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a


def times(a,b):
    c = [0]*(len(a)+len(b)-1)
    for i,ai in enumerate(a):
        for j,bj in enumerate(b):
            c[i+j] += ai*bj
    return trim(c)


def factor(period, multiplier=1):
    return [1] + [0]*(period-1) + [-multiplier]


def cutoff(model):
    if hasattr(model,'polynomial_start'):
        return model.polynomial_start
    return model.start + 2*getattr(model, 'depth', model.start+model.period) + 4*model.period + 8


@cache
def population(rule,t):
    model = certify(rule)
    start = cutoff(model)
    p = model.period
    if t <= start+3*p:
        return model.population(t)
    # On each residue class the count is eventually a quadratic. Interpolate
    # in the binomial basis to avoid division or rounding of the result.
    s = start + (t-start) % p
    j = (t-s)//p
    a,b,c = [model.population(s+i*p) for i in range(3)]
    return a + j*(b-a) + (j*(j-1)//2)*(c-2*b+a)


def value(row,n):
    rule = row['rule']
    mode = row['observation']
    if mode == 'population':
        return population(rule,n)
    if mode == 'difference':
        return population(rule,n+1) - population(rule,n)
    if mode == 'partial sum':
        return sum(population(rule,t) for t in range(n+1))
    if mode == 'at powers of two minus one':
        return population(rule,2**n-1)
    model = certify(rule)
    base = row['base']
    digits = range(n+1) if mode == 'origin to corner' else range(n,-1,-1)
    result = 0
    for d in digits:
        result = base*result + model.diag(n,d)
    return result


def denominator(row):
    model = certify(row['rule'])
    p = model.period
    mode = row['observation']
    if mode in ('origin to corner','corner to origin'):
        # Along d=0,...,n the changing boundary for a radial model is near
        # 2d=n. For n -> n+2p it moves by p positions; the far endpoint moves
        # by 2p. Geometric sums on each fixed digit phase have these factors.
        base = row['base']
        return times(times(factor(2*p),factor(2*p,base**p)),factor(2*p,base**(2*p)))
    if mode == 'at powers of two minus one':
        assert p & (p-1) == 0
        return times(times(factor(1),factor(1,2)),factor(1,4))
    result = [1]
    for _ in range(4 if mode == 'partial sum' else 3):
        result = times(result,factor(p))
    return result


def rational_gf(row):
    q = denominator(row)
    bound = cutoff(certify(row['rule'])) + len(q) + 2
    a = [value(row,n) for n in range(bound+12)]
    def coefficient(n):
        return sum(q[j]*a[n-j] for j in range(min(n+1,len(q))))
    assert all(coefficient(n) == 0 for n in range(bound,len(a)))
    return trim([coefficient(n) for n in range(bound)]),q


def same_gf(p,q,r,s):
    return times(p,s) == times(r,q)


def literal(row,n):
    rule,mode=row['rule'],row['observation']
    def count(t):
        return actual(rule,t).population(t)
    if mode=='population': return count(n)
    if mode=='difference': return count(n+1)-count(n)
    if mode=='partial sum': return sum(count(i) for i in range(n+1))
    if mode=='at powers of two minus one': return count(2**n-1)
    direct=actual(rule,n)
    digits=range(n+1) if mode=='origin to corner' else range(n,-1,-1)
    result=0
    for d in digits:
        result=row['base']*result+direct.bit(d,d)
    return result


def run():
    rows = json.loads(Path(__file__).with_name('sequence-certificates.json').read_text(encoding='utf-8'))
    good = wrong = 0
    for row in rows:
        p,q = rational_gf(row)
        assert same_gf(p,q,*row['derived_gf']), row['id']
        for n, expected in enumerate(row['initial_terms']):
            assert value(row,n) == expected, (row['id'],n)
        record=','.join(str(value(row,n)) for n in range(row['source_terms_checked']))
        assert sha256(record.encode('ascii')).hexdigest()==row['source_terms_sha256'],row['id']
        for n in range(5 if row['observation']=='at powers of two minus one' else 17):
            assert value(row,n)==literal(row,n),(row['id'],n)
        if 'proposed_gf' in row:
            same = same_gf(p,q,*row['proposed_gf'])
            assert same == row['proposed_gf_correct'], row['id']
            good += same
            wrong += not same
        for claim in row.get('recurrences',[]):
            weights = claim['weights']
            # The numerator of (1-sum w_j x^j) A determines every failure,
            # once divided by Q. The recurrence is eventually exact iff the
            # residual is polynomial, in which case its support is finite.
            residual = divide_exact(times(p,[1]+[-w for w in weights]), q)
            if residual is None:
                i = claim['first_counterexample']
                assert value(row,i) != sum(w*value(row,i-1-j) for j,w in enumerate(weights))
            else:
                assert [n for n in range(claim['first_n'],len(residual)) if residual[n]] == claim['exceptions']
                start = 1+max((n for n,v in enumerate(residual) if v),default=-1)
                assert claim['valid_from'] == max(len(weights),start)
        if 'equals_after_zero' in row:
            other = row['equals_after_zero']
            a,b = rational_gf(other)
            delta = value(row,0)-value(other,0)
            assert times(p,b)==add(times(a,q),[delta*z for z in times(q,b)])
        for form in row.get('closed_forms',[]):
            for phase in form['phases']:
                check_phase(p,q,form['first'],phase)
    print(f"{len(rows)} full sequences checked. Proposed generating functions: {good} agree, {wrong} disagree.")


def divide_exact(numerator,divisor):
    dividend = [Fraction(i) for i in trim(numerator)]
    divisor = trim(divisor)
    quotient = [0]*max(1,len(dividend)-len(divisor)+1)
    while len(dividend) >= len(divisor) and dividend != [0]:
        j = len(dividend)-len(divisor)
        c = dividend[-1]/divisor[-1]
        quotient[j] = c
        for i,b in enumerate(divisor):
            dividend[i+j] -= c*b
        dividend = trim(dividend)
    return trim(quotient) if dividend == [0] else None


def add(a,b):
    return trim([(a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0)
                 for i in range(max(len(a),len(b)))])


def phase_residual(p,q,phase):
    h=phase['parity']
    qminus=[v*(-1)**i for i,v in enumerate(q)]
    # Extract the even/odd subsequence A(2j+h) by clearing odd powers.
    num=times(p,qminus)[h::2] or [0]
    den=times(q,qminus)[::2]
    # Each supplied term is P(j)*r^j. Its generating series has
    # denominator (1-r*x)^(degree(P)+1).
    expected_num,expected_den=[0],[1]
    for rate,coefs in phase['terms']:
        r=Fraction(rate)
        coefs=list(map(Fraction,coefs))
        eq=[1]
        for _ in coefs:
            eq=times(eq,[1,-r])
        seq=[r**j*sum(c*j**k for k,c in enumerate(coefs)) for j in range(len(coefs))]
        ep=times(seq,eq)[:len(coefs)] or [0]
        expected_num=add(times(expected_num,eq),times(ep,expected_den))
        expected_den=times(expected_den,eq)
    diff=add(times(num,expected_den),[-z for z in times(expected_num,den)])
    return diff,times(den,expected_den)


def check_phase(p,q,first,phase):
    h=phase['parity']
    diff,den=phase_residual(p,q,phase)
    rem=divide_exact(diff,den)
    if rem is None:
        n=phase['first_counterexample']
        seq=[]
        for j in range((n-h)//2+1):
            seq.append(((diff[j] if j<len(diff) else 0)-sum(den[i]*seq[j-i] for i in range(1,min(j+1,len(den)))))/Fraction(den[0]))
        assert [2*j+h for j,z in enumerate(seq) if z and 2*j+h>=first]==[n]
    else:
        assert phase['exceptions']==[2*j+h for j,z in enumerate(rem) if z and 2*j+h>=first]


if __name__ == '__main__':
    run()
