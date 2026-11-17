from Buildings import *
from Wallet import *
class Upgrades:
#we love forgetting things
    #not naming this properly is going to bite me in the ass later isn't it
    cash_upgrade_list = {"cash_upgrade1":False,"cash_upgrade2":False,"cash_upgrade3":False
                         ,"cash_upgrade4":False,"cash_upgrade5":False,"cash_upgrade6":False
                         ,"cash_upgrade7":False,"cash_upgrade8":False,"cash_upgrade9":False}
    cash_upgrade_costs = {"cash_upgrade1":300,"cash_upgrade2":1000,"cash_upgrade3":3000
                         ,"cash_upgrade4":10000,"cash_upgrade5":30000,"cash_upgrade6":140000
                         ,"cash_upgrade7":500000,"cash_upgrade8":850000,"cash_upgrade9":2000000}

    prestige_upgrade_list={"prestige_upgrade1":False,"prestige_upgrade2":False,"prestige_upgrade3":False
                           ,"prestige_upgrade4":False,"prestige_upgrade5":False,"prestige_upgrade6":False
                           ,"prestige_upgrade7":False}
    prestige_upgrade_costs={"prestige_upgrade1":1,"prestige_upgrade2":4,"prestige_upgrade3":15
                           ,"prestige_upgrade4":60,"prestige_upgrade5":200,"prestige_upgrade6":700
                           ,"prestige_upgrade7":1500}

    def __init__(self):
        pass

    def get_cash_upgrade(self,upgrade):
        return self.cash_upgrade_list[upgrade]
        
    def buy(self,upgrade):
        self.cash_upgrade_list[upgrade] = True

    def change_building_profit(self,building,building_type,value):
        building.change_building_value(value,building_type)

    def change_building_cost(self,building,building_type,value):
        building.change_building_price(building_type,value)
    
    def reset_cash_upgrades(self):
        self.cash_upgrade_list["cash_upgrade1"] = False
        self.cash_upgrade_list["cash_upgrade2"] = False
        self.cash_upgrade_list["cash_upgrade3"] = False
        self.cash_upgrade_list["cash_upgrade4"] = False
        self.cash_upgrade_list["cash_upgrade5"] = False
