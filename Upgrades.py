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

    def __init__(self):
        pass

    def get_cash_upgrade(self,upgrade):
        return self.cash_upgrade_list[upgrade]
        
    def buy(self,upgrade):
        self.cash_upgrade_list[upgrade] = True

    def change_building_profit(self,building,building_type,value):
        building.change_building_value(value,building_type)
