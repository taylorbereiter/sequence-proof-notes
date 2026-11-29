"""Direct checks of the formulas for elementary automata in line-automata.txt."""
from math import isqrt


def rows(rule,limit):
    bg=0
    word=[1]
    for t in range(limit+1):
        yield word
        padded=[bg,bg,*word,bg,bg]
        word=[(rule>>(4*l+2*c+r))&1 for l,c,r in zip(padded,padded[1:],padded[2:])]
        bg=(rule>>(7*bg))&1


def main():
    limit=128
    sample={r:list(rows(r,limit)) for r in (37,81,126,129,169,182,206,233)}
    cumulative=0
    for n in range(limit+1):
        w=sample[37][n]
        assert w.count(0)==([0,2][n] if n<2 else 5 if n%2 else 2*n-2)
        if n:
            assert all(a+b==1 for a,b in zip(sample[126][n],sample[129][n]))
        for i,v in enumerate(sample[81][n],n*n):
            assert v==(1 if i==0 else isqrt(max(0,i-2))%2)
        for i,v in enumerate(sample[206][n],n*n):
            assert v==int(isqrt(4*i)%2==0)
        if n>=5: assert sample[169][n][n:]==[1]*(n+1)
        if n>=4: assert all(sample[233][n])
        cumulative+=sum(sample[233][n])
        assert cumulative==([1,1,4][n] if n<3 else (n+1)**2-6)
        white=sample[182][n].count(0)
        assert white==2**(n+1).bit_count()-2
    print('All eight elementary rules checked directly through row',limit)


if __name__=='__main__':
    main()
