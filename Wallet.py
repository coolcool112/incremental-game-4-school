import time
from Buildings import *
from Upgrades import *
class Wallet:
    cash=1
    timer = time.perf_counter #might be useful later maybe WE LOVE DELETING CODE (how has this happened twice???)
    def __init__(self):
        pass
    
    def get_cash(self):
        money = str(round(self.cash))
        return money

    def get_raw_cash(self):
        return self.cash

    def calculate_cash(self,building_object,upgrades):#this is prob gonna be reset back to orginial version
        total_mult=1
        if upgrades.cash_upgrade_list["cash_upgrade1"]==True:
            total_mult *= 1.2
            if upgrades.cash_upgrade_list["cash_upgrade7"] == True:
                total_mult *= 1.2
                self.cash += building_object.pool_building_cash(upgrades)/60*total_mult
                return
            self.cash += building_object.pool_building_cash(upgrades)/60*total_mult
            return
        self.cash += building_object.pool_building_cash(upgrades)/60*total_mult        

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
        

    def get_cash_per_second(self,building_object,upgrades): #I hated every second of reworking this, just released this is probably for nothing I hate myslef oh my god
        total_mult=1
        money = building_object.pool_building_cash(upgrades)
        if upgrades.cash_upgrade_list["cash_upgrade1"]==True:
            total_mult *= 1.2
            if upgrades.cash_upgrade_list["cash_upgrade7"] == True:
                total_mult *= 1.2
                money *= total_mult
                round(money)
                return str(money)
            money *= total_mult
            round(money)
            return str(money) 
        round(money)
        return str(money)
    
    def debug_cash(self):
        self.cash+=1000
    
    def buy_upgrade(self,upgrade,upgrade_buy):
        if upgrade.get_cash_upgrade(upgrade_buy)==True:
            return
        else:
            if self.get_raw_cash() >= upgrade.cash_upgrade_costs[upgrade_buy]:
                self.cash -= upgrade.cash_upgrade_costs[upgrade_buy]
                upgrade.buy(upgrade_buy)
            else:
                return
        
        
