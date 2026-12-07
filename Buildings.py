class Buildings:
    #these names aren't ever gonna move to a non placeholder since am too lazy also too late
    building_types = {"building1":0,"building2":0,"building3":0,"building4":0,"building5":0} 
    building_cash_make = {"building1":1,"building2":5,"building3":30,"building4":100,"building5":1000}
    building_prices = {"building1":1,"building2":50,"building3":550,"building4":2000,"building5":15000}
    
    #yeahyeah I know that trees aren't buildings but they use similar systems so close enough
    tree_prices = {"production":10,"cap":50}

    def __init__(self):
        pass
    
    

    def add_building(self,building_type):
        self.building_types[building_type] += 1
    
    def pool_building_cash(self):
        total = 0
        total += self.building_types["building1"] * self.building_cash_make["building1"]
        total += self.building_types["building2"] * self.building_cash_make["building2"]
        total += self.building_types["building3"] * self.building_cash_make["building3"]
        total += self.building_types["building4"] * self.building_cash_make["building4"]
        total += self.building_types["building5"] * self.building_cash_make["building5"]
        return total
    
    def change_building_value(self,value,building_type):
        self.building_cash_make[building_type] *= value
    
    def inflate_price(self,building_type):
        self.building_prices[building_type] *= 1.2
    
    def get_building_price(self,building_type):
        a = round(self.building_prices[building_type])
        return str(a)
    
    def get_building_count(self,building_type):
        return str(self.building_types[building_type])
      
    def get_building_profit(self,builing_type):
        return str(round(self.building_cash_make[builing_type]))

    def change_building_price(self,buillding_type,value):
        self.building_prices[buillding_type] -= round(self.building_prices[buillding_type]/value)
    
    def reset_buildings(self):
        self.building_cash_make["building1"] = 1
        self.building_cash_make["building2"] = 5
        self.building_cash_make["building3"] = 30
        self.building_cash_make["building4"] = 100
        self.building_cash_make["building5"] = 1000
        self.building_types["building1"] = 0
        self.building_types["building2"] = 0
        self.building_types["building3"] = 0
        self.building_types["building4"] = 0
        self.building_types["building5"] = 0
        self.building_prices["building1"]=1
        self.building_prices["building2"]=50
        self.building_prices["building3"]=550
        self.building_prices["building4"]=2000
        self.building_prices["building5"]=15000

    def inflate_tree_price(self,tree_type):
        self.tree_prices[tree_type] *= 1.2
