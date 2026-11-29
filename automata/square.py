"""Finite induction for dihedrally symmetric squares growing at half speed."""
from itertools import product


class Square:
    def __init__(self,rule,start,p,depth,margin,actual,update):
        self.rule,self.start,self.p,self.period = rule,start,p,2*p
        self.depth,self.margin = depth,margin
        self.actual,self.update = actual,update
        self.table,self.bg = {},{}

    def key(self,n,a,b,c):
        d,p = self.depth,self.p
        return n%self.period,a%p,b%p,c%p,min(d,a),min(d,b),min(d,c)

    def bit(self,n,x,y):
        v,u = sorted((abs(x),abs(y)))
        c = n//2+self.margin-u
        if c<0:
            return self.bg[n%self.period]
        return self.table[self.key(n,v,u-v,c)]

    def learn(self):
        # With a+b+c=floor(n/2)+margin, each clipped/residue key has
        # representatives with all three coordinates at most start+depth+2p.
        d,p,t = self.depth,self.p,self.start
        for n in range(t,2*(3*(d+p)+t+2)+2):
            state = self.actual(self.rule,n)
            if self.bg.setdefault(n%self.period,state.background)!=state.background:
                return False
            radius=n//2+self.margin
            if any(max(abs(x),abs(y))>radius for x,y in state.exceptions):
                return False
            for a in range(radius+1):
                for b in range(radius-a+1):
                    key=self.key(n,a,b,radius-a-b)
                    val=state.bit(a+b,a)
                    if self.table.setdefault(key,val)!=val:
                        return False
        return True

    def validate(self):
        d,p,t = self.depth,self.p,self.start
        initial=self.actual(self.rule,t)
        h=t//2+self.margin
        if any(max(abs(x),abs(y))>h for x,y in initial.exceptions): return False
        if any(initial.bit(x,y)!=self.bit(t,x,y) for x in range(h+1) for y in range(x+1)): return False
        for phase,z in self.bg.items():
            if self.update(self.rule,z,4*z)!=self.bg[(phase+1)%self.period]: return False
        # Coordinates a=v, b=u-v, c=floor(n/2)+margin-u vary by <=1
        # in a neighbor. Fix the time parity while reducing large coordinates
        # modulo p. For c<-1 the inputs and target are all background.
        B=t+d+2*p+2*self.margin+6
        for a,b,c,parity in product(range(B+1),range(B+1),range(-1,B+1),range(2)):
            n=2*(a+b+c-self.margin)+parity
            if n<t: continue
            x,y=a+b,a
            k=sum(self.bit(n,i,j) for i,j in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)))
            if self.update(self.rule,self.bit(n,x,y),k)!=self.bit(n+1,x,y):
                return False
        return True

    def population(self,n):
        if n<self.start:
            return self.actual(self.rule,n).population(n)
        bg=self.bg[n%self.period]
        result=bg*(2*n+1)**2
        radius=min(n,n//2+self.margin)
        for a in range(radius+1):
            for b in range(radius-a+1):
                weight=1 if a==b==0 else 4 if a*b==0 else 8
                result+=weight*(self.bit(n,a+b,a)-bg)
        return result

    def diag(self,n,d):
        if n<self.start:
            return self.actual(self.rule,n).bit(d,d)
        return self.bit(n,d,d)

    @property
    def polynomial_start(self):
        return self.start+6*(self.depth+self.p)+8+2*self.margin


def probe(rule,start,p,depth,margin,actual,update):
    model=Square(rule,start,p,depth,margin,actual,update)
    return model if model.learn() and model.validate() else None
