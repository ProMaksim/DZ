import math
class Rational:
    def __init__(self,znam:int,delitel:int):
        if not (isinstance(znam, int) and isinstance(delitel, int)):
            raise ValueError("числитель и знаменатель должны быть int ")
        self.znam=znam
        self.delitel=delitel
        self.bb()

    def __str__(self):
        return str(self.znam) + "/" + str(self.delitel)
    def __bool__(self):
        return True if self.znam else False

    def __add__(self,other):
        self.test_2(other)
        if isinstance(other, int):
            return Rational(self.znam+other*self.delitel,self.delitel)
        elif isinstance(other, Rational):
            return Rational(self.znam*other.delitel+other.znam*self.delitel,self.delitel*other.delitel)
    def __radd__(self, other):
        return self+other
    def __iadd__(self, other):
        return self+other

    def __sub__(self, other):
        self.test_2(other)
        if isinstance(other, int):
            return Rational(self.znam-other*self.delitel,self.delitel)
        if isinstance(other, Rational):
            return Rational(self.znam*other.delitel-other.znam*self.delitel,self.delitel*other.delitel)
    def __rsub__(self, other):
        return self*(-1)+other
    def __isub__(self, other):
        return self-other

    def __mul__(self, other):
        self.test_2(other)
        if isinstance(other, int):
            return Rational(self.znam*other,self.delitel)
        if isinstance(other, Rational):
            return Rational(self.znam*other.znam,self.delitel*other.delitel)
    def __rmul__(self, other):
        return self*other
    def __imul__(self, other):
        return self*other

    def __truediv__(self, other):
        self.test_2(other)
        if isinstance(other, int):
            return Rational(self.znam,self.delitel*other)
        if isinstance(other, Rational):
            return Rational(self.znam*other.delitel,self.delitel*other.znam)
    def __rtruediv__(self, other):
        self.test_2(other)
        if isinstance(other, int):
            return Rational(other,1) / self
        if isinstance(other, Rational):
            return Rational(self.znam * other.delitel, self.delitel * other.znam)
    def __itruediv__(self, other):
        return self / other

    def __neg__(self):
        return self*(-1)

    def __eq__(self, other):
        self.test_2(other)
        if isinstance(other, int):
            return self.znam == other*self.delitel
        if isinstance(other, Rational):
            return self.znam*other.delitel == other.znam*self.delitel
    def __lt__(self, other):
        self.test_2(other)
        if isinstance(other, int):
            return self.znam < other*self.delitel
        if isinstance(other, Rational):
            return self.znam*other.delitel < other.znam*self.delitel
    def __gt__(self, other):
        self.test_2(other)
        if isinstance(other, int):
            return self.znam > other*self.delitel
        if isinstance(other, Rational):
            return self.znam*other.delitel > other.znam*self.delitel
    def __ne__(self, other):
        self.test_2(other)
        if isinstance(other, int):
            return self.znam != other*self.delitel
        if isinstance(other, Rational):
            return self.znam*other.delitel != other.znam*self.delitel
    def __ge__(self, other):
        return self == other or self>other
    def __le__(self, other):
        return self == other or self < other

    def bel(self,a,d):
        g = math.gcd(abs(a), abs(d))
        return a//g,d//g
    def bb(self):
        self.delitezero()
        self.znam,self.delitel=self.bel(self.znam,self.delitel)
        self.munis()
    def munis(self):
        if (self.znam >= 0 and self.delitel > 0) or (self.znam <= 0 and self.delitel < 0):
            self.znam=(abs(self.znam))
            self.delitel = (abs(self.delitel))
        else:
            self.znam = -(abs(self.znam))
            self.delitel = (abs(self.delitel))
    def delitezero(self):
        if self.delitel == 0:
            raise ZeroDivisionError("Делитель должен быть равен не нулевому значению")
        pass
    def test_2(self,other):
        if not isinstance(other, (int, Rational)):
            raise ValueError("Операнд справа должен иметь тип int или Rational")


















