class slot:
    def __init__(self,sl):
        self.sl=sl
        self.v=""
        self.st="available"
    def ass(self,vn):
        self.v=vn
        self.st="occupied"
        print("vehicle occupied a slot")
    def rel(self):
        self.v=""
        self.st="available"
        print("slot available")
    def disp(self):
        print("slot no:",self.sl)
        print("vehicle no:",self.v)
        print("status:",self.st)
    def check(self):
        print("free slot??")
        if self.st=="available":
            print("slot no available in:",self.sl)
        else:
            print("not available in",self.sl)
p1=slot(101)
p2=slot(111)
p1.ass("TN16BB0316")
p1.disp()
p2.ass("TN23AB12")
p2.disp()
p1.rel()
p1.disp()
p1.check()
p2.check()