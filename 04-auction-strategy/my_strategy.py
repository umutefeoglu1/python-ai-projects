class mystrategy:
    def __init__(self, num_strategies, auction_type="ascending"):
        self.num_strategies = num_strategies
        self.auction_type = auction_type
        self.remaining_money = 0
        self.num_auctions = 0

    def name(self):
        return "mystrategy"

    def author(self):
        return "mystrategy"

    def set_num_auctions(self, num_auctions):
        self.num_auctions = num_auctions

    def set_money(self, money):
        self.remaining_money = money

    def won(self, price):
        self.remaining_money -= price

    def set_value(self, value):
        self.value = value

    
    def interested(self, price, active_strats):
           
        if self.auction_type == "ascending":
            max_price = self.value * 0.8   
            return (price <= max_price) and (price <= self.remaining_money)

       
        elif self.auction_type == "descending":
            threshold = self.value * 0.7  
            return (price <= threshold) and (price <= self.remaining_money)

      
        return False

def strategy_ascending(num_strategies):
    return mystrategy(num_strategies, auction_type="ascending")

def strategy_descending(num_strategies):
    return mystrategy(num_strategies, auction_type="descending")
