class computer:
    def __init__ (self):
        self._mp = 900
    def sell(self):
        print("selling price: {}".format(self._mp))
    def smp(self, price):
        self._mp = price
c = computer()
c.sell()
c._mp = 1000
c.sell()
c.smp(1000)
c.sell()

