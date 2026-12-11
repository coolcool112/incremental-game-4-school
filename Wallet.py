import time
from Buildings import *
from Upgrades import *
class Wallet:
    cash=1
    prestige_points = 0
    leaves = 0

    def __init__(self):
        pass
    
    def get_cash(self):
        money = str(round(self.cash))
        return money

    def get_raw_cash(self):
        return self.cash

    def calculate_cash(self,building_object):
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
        

    def get_cash_per_second(self,building_object): 
        money = round(building_object.pool_building_cash())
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
        if self.cash < 2000000:
            return
        mult = 1
        if upgrade.get_prestige_upgrade("prestige_upgrade5") ==True:
            mult*=2
        money = self.cash
        self.cash = 1
        money -= 2000000
        self.prestige_points += 1 + round(money/150000) * mult
        upgrade.reset_cash_upgrades()
        buildings.reset_buildings()
    
    def get_prestige_points(self):
        fake =str(round(self.prestige_points))
        return fake
    
    def get_raw_prestige_points(self):
        return self.prestige_points

    def buy_prestige_upgrade(self,upgrade,upgrade_buy):
        if upgrade.get_prestige_upgrade(upgrade_buy)==True:
            return
        else:
            if self.get_raw_prestige_points() >= upgrade.prestige_upgrade_costs[upgrade_buy]:
                self.prestige_points -= upgrade.prestige_upgrade_costs[upgrade_buy]
                upgrade.buy_prestige(upgrade_buy)
                print(upgrade.get_prestige_upgrade(upgrade_buy))
            else:
                return
    
    def predict_prestige_profit(self,upgrade):
        if self.cash < 2000000:
            return "0"
        mult = 1
        if upgrade.get_prestige_upgrade("prestige_upgrade5") ==True:
            mult*=2
        money = self.cash
        money -= 2000000
        fake_prestige = 0
        fake_prestige += 1 + round(money/150000)*mult
        return str(fake_prestige)
    
    def calculate_leaves(self,upgrades,buildings):
        mult = 1
        if upgrades.get_tree_upgrade("tree_upgrade3") == True:
            mult *= 4
        if upgrades.get_prestige_upgrade("prestige_upgrade6") == True:
            mult *=2

        self.leaves += buildings.get_tree("production")*mult
        
        if self.leaves >= buildings.get_tree("cap"):
            self.leaves = buildings.get_tree("cap")
