import time
from Buildings import *
from Upgrades import *
class Wallet:
    cash=1
    prestige_points = 0

    def __init__(self):
        pass
    
    def get_cash(self):
        money = str(round(self.cash))
        return money

    def get_raw_cash(self):
        return self.cash

    def calculate_cash(self,building_object):#reset back to orginal uprade wont do anything
        self.cash += building_object.pool_building_cash()/60       

    def round_cash(self):
        return round(self.cash)

    def buy_buildings(self,building_type,building_object):
        if self.cash>=building_object.building_prices[building_type]:
            self.cash -= building_object.building_prices[building_type]
            building_object.add_building(building_type)
            building_object.inflate_price(building_type)
            return
        else:
            #print("Not enough cash")
            return
    
    def autobuy(self,building_type,building_object,upgrade,upgrade_type):#totally didn't just copy and paste
        if upgrade.get_cash_upgrade(upgrade_type) == True:
            if self.cash>=building_object.building_prices[building_type]:
                building_object.add_building(building_type)
                building_object.inflate_price(building_type)
            else:
                return
        

    def get_cash_per_second(self,building_object): #I hated every second of reworking this, just released this is probably for nothing I hate myslef oh my god
        money = round(building_object.pool_building_cash())#it was for nothing
        return str(money)
    
    def debug_cash(self):
        self.cash+=10000
    
    def buy_upgrade(self,upgrade,upgrade_buy):
        if upgrade.get_cash_upgrade(upgrade_buy)==True:
            return
        else:
            if self.get_raw_cash() >= upgrade.cash_upgrade_costs[upgrade_buy]:
                self.cash -= upgrade.cash_upgrade_costs[upgrade_buy]
                upgrade.buy(upgrade_buy)
            else:
                return
    
    def prestige(self,upgrade,buildings):
        money = self.cash
        self.cash = 0
        money -= 2000000
        self.prestige_points += 1 + round(money/150000)
        upgrade.reset_cash_upgrades()
        buildings.reset_buildings()
