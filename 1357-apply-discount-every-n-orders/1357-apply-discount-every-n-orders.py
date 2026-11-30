class Cashier:
    def __init__(self, n, discount, products, prices):
        self.n = n 
        self.discount = discount 
        self.d1 = {}
        self.count = 0
        for i in range(len(products)):self.d1[products[i]] = prices[i]
    def getBill(self, product, amount):
        self.count+=1 
        sum = float(0.0)
        for i in range(len(product)):
            sum+=float(self.d1[product[i]]*amount[i]) 
        if self.count%self.n!=0:return sum 
        else:return (sum)*float((100-self.discount)/100)
        


