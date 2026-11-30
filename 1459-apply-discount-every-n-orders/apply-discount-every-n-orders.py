class Cashier(object):
    def __init__(self, n, discount, products, prices):
        """
        :type n: int
        :type discount: int
        :type products: List[int]
        :type prices: List[int]
        """
        self.n = n
        self.discount_factor = (100 - discount) / 100.0
        self.price_map = dict(zip(products, prices))
        self.customer_count = 0
    def getBill(self, product, amount):
        """
        :type product: List[int]
        :type amount: List[int]
        :rtype: float
        """
        self.customer_count += 1
        total = 0
        for p, a in zip(product, amount):
            total += self.price_map[p] * a
        if self.customer_count % self.n == 0:
            return total * self.discount_factor
        return float(total)