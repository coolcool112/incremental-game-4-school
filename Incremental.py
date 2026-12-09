from Wallet import *
from Buildings import *
from Upgrades import *
import pygame
import os
#things that are needed for pygame to work in general
pygame.init()
screen = pygame.display.set_mode((1280,720))
clock = pygame.time.Clock()
running = True

#initiatize class objects
wallet = Wallet()
building = Buildings()
upgrade = Upgrades()

tab = 0 #determines which screen on the right is seen
prestigeLayer = 0 #determines what buttons is seen relates to the highest progress user has

#for cash mults to make sure they don't apply twice
cash_mult1 = False
cash_mult2 = False
cash_mult3 = False
prestige_cash_mult = False

#price mults
price_mult1 = False

upgrade_price_mult1=False

#fonts
font = pygame.font.SysFont('Corbel',35)#please change these fonts
smallfont = pygame.font.Font('./fonts/PixelifySans-Medium.ttf',19)
upgradeFont = pygame.font.Font('./fonts/PixelifySans-Medium.ttf',10)

#caption list for tree buttons
caption1=font.render('Bu',True,"black")
caption2=font.render("Up",True,"black")
caption3=font.render("Pr",True,"black")

#explaination text
explain_building_count=smallfont.render("Building count",True,"black")
explain_building_buy=smallfont.render("Buy buildings",True,"black")

#upgrade text (cash)
upgrade1_cash=upgradeFont.render("Multiplies all cash gain by 1.2",True,"black")
upgrade2_cash=upgradeFont.render("All buildings are 20% cheaper",True,"black")
upgrade3_cash=upgradeFont.render("Autobuys houses",True,"black")
upgrade4_cash=upgradeFont.render("Houses and shops make 5 times as much",True,"black")
upgrade5_cash=upgradeFont.render("Autobuys shops",True,"black")
upgrade6_cash=upgradeFont.render("Autobuys offices and malls",True,"black")
upgrade7_cash=upgradeFont.render("Cash gain is multpied by 1.2 again",True,"black")
upgrade8_cash=upgradeFont.render("Autobuys skyscrapers",True,"black")
upgrade9_cash=upgradeFont.render("Unlocks prestige",True,"black")

#upgrade text (prestige)
upgrade1_presitge = upgradeFont.render("Double building profits",True,"black")
upgrade2_presitge = upgradeFont.render("20% cheaper upgrades",True,"black")
upgrade3_presitge = upgradeFont.render("Unlock Trees",True,"black")
upgrade4_presitge = upgradeFont.render("Auto buy building upgrades",True,"black")
upgrade5_presitge = upgradeFont.render("Double prestige point gain",True,"black")
upgrade6_presitge = upgradeFont.render("Double leaf gain",True,"black")
upgrade7_presitge = upgradeFont.render("Unlock challenges",True,"black")

#upgrade cost (prestige)
upgrade1_presitge_price = upgradeFont.render("1p",True,"black")
upgrade2_presitge_price = upgradeFont.render("4p",True,"black")
upgrade3_presitge_price = upgradeFont.render("15p",True,"black")
upgrade4_presitge_price = upgradeFont.render("60p",True,"black")
upgrade5_presitge_price = upgradeFont.render("200p",True,"black")
upgrade6_presitge_price = upgradeFont.render("700p",True,"black")
upgrade7_presitge_price = upgradeFont.render("1500p",True,"black")

#upgrade text (leaves)
upgrade1_tree = upgradeFont.render("Skyscraper profits are doubled",True,"black")
upgrade2_tree = upgradeFont.render("Double cash gain",True,"black")
upgrade3_tree = upgradeFont.render("Quadruple leaf gain",True,"black")
upgrade4_tree = upgradeFont.render("Autobuy tree cap",True,"black")
upgrade5_tree = upgradeFont.render("Unlock challenges 4-6",True,"black")
upgrade6_tree = upgradeFont.render("5% of prestige points are autmatically gained",True,"black")
upgrade7_tree = upgradeFont.render("Boost mall profits by 4",True,"black")
upgrade8_tree = upgradeFont.render("Unlock challenge 7",True,"black")

#explaination text


#prestige_explain = smallfont.render("Prestige and reset all previous progress for prestige points")


while running:
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        
        if event.type == pygame.MOUSEBUTTONDOWN: # handles button presses for tree buttons and switches tabs
            if 90 <= mouse[0] <= 150 and 130 <= mouse[1] <=190:
                tab = 0
            if 190 <= mouse[0] <= 250 and 130 <= mouse[1]<=190:
                tab = 1
            if 30 <= mouse[0]<=90 and 230 <= mouse[1] <=290:
                tab =2
            
        
        if tab == 0: # for building tab only
            if event.type == pygame.MOUSEBUTTONDOWN:
                if 700 <= mouse[0] <=1200 and 300 <= mouse[1]<=350:
                    wallet.buy_buildings("building1",building)
                if 700 <= mouse[0] <=1200 and 360 <= mouse[1]<=410:
                    wallet.buy_buildings("building2",building)
                if 700 <= mouse[0] <=1200 and 420 <= mouse[1]<=470:
                    wallet.buy_buildings("building3",building)
                if 700 <= mouse[0] <=1200 and 480 <= mouse[1]<=530:
                    wallet.buy_buildings("building4",building)
                if 700 <= mouse[0] <=1200 and 540 <= mouse[1]<=590:
                    wallet.buy_buildings("building5",building)
        
        if tab==1: # for cash upgrades
            if event.type == pygame.MOUSEBUTTONDOWN:
                if 500 <= mouse[0] <= 650 and 300 <= mouse[1]<=370:
                    wallet.buy_upgrade(upgrade,"cash_upgrade1")
                if 660 <= mouse[0] <= 810 and 300 <= mouse[1]<=370:
                    wallet.buy_upgrade(upgrade,"cash_upgrade2")
                if 820 <= mouse[0] <= 970 and 300 <= mouse[1]<=370:
                    wallet.buy_upgrade(upgrade,"cash_upgrade3")
                if 980 <= mouse[0] <= 1130 and 300 <= mouse[1]<=370:
                    wallet.buy_upgrade(upgrade,"cash_upgrade4")
                if 500 <= mouse[0] <= 650 and 380 <= mouse[1]<=450:
                    wallet.buy_upgrade(upgrade,"cash_upgrade5")
                if 660 <= mouse[0] <= 810 and 380 <= mouse[1]<=450:
                    wallet.buy_upgrade(upgrade,"cash_upgrade6")
                if 820 <= mouse[0] <= 970 and 380 <= mouse[1]<=450:
                    wallet.buy_upgrade(upgrade,"cash_upgrade7")
                if 980 <= mouse[0] <= 1130 and 380 <= mouse[1]<=450:
                    wallet.buy_upgrade(upgrade,"cash_upgrade8")
                if 740 <= mouse[0] <= 890 and 460 <= mouse[1]<=530:
                    wallet.buy_upgrade(upgrade,"cash_upgrade9")
        
        if tab == 2: #prestige tab
            if event.type == pygame.MOUSEBUTTONDOWN:
                if 500 <= mouse[0] <= 650 and 300 <= mouse[1]<=370:
                    wallet.buy_prestige_upgrade(upgrade,"prestige_upgrade1")
                if 660 <= mouse[0] <= 810 and 300 <= mouse[1]<=370:
                    wallet.buy_prestige_upgrade(upgrade,"prestige_upgrade2")
                if 820 <= mouse[0] <= 970 and 300 <= mouse[1]<=370:
                    wallet.buy_prestige_upgrade(upgrade,"prestige_upgrade3")
                if 980 <= mouse[0] <= 1130 and 300 <= mouse[1]<=370:
                    wallet.buy_prestige_upgrade(upgrade,"prestige_upgrade4")
                if 500 <= mouse[0] <= 650 and 380 <= mouse[1]<=450:
                    wallet.buy_prestige_upgrade(upgrade,"prestige_upgrade5")
                if 660 <= mouse[0] <= 810 and 380 <= mouse[1]<=450:
                    wallet.buy_prestige_upgrade(upgrade,"prestige_upgrade6")
                if 820 <= mouse[0] <= 970 and 380 <= mouse[1]<=450:
                    wallet.buy_prestige_upgrade(upgrade,"prestige_upgrade7")
                
                if 650 <= mouse[0] <= 900 and 50 < mouse[1] <= 350:
                    if wallet.get_raw_cash() >= 2000000:
                        cash_mult1 =False
                        cash_mult2 = False
                        cash_mult3 = False
                        price_mult1 = False
                        prestige_cash_mult = False #there totally is an easier way for these but I don't care
                    wallet.prestige(upgrade,building)
                    

    #debug tools
    keys = pygame.key.get_pressed()
    if keys[pygame.K_c]:
           wallet.debug_cash()
                
    #set currency into motion
    wallet.calculate_cash(building)
    wallet.calculate_leaves(upgrade,building)


    #autobuyers
    wallet.autobuy("building1",building,upgrade,"cash_upgrade3")
    wallet.autobuy("building2",building,upgrade,"cash_upgrade5")
    wallet.autobuy("building3",building,upgrade,"cash_upgrade6")
    wallet.autobuy("building4",building,upgrade,"cash_upgrade6")
    wallet.autobuy("building5",building,upgrade,"cash_upgrade8")

    #upgrade processing
    if upgrade.get_cash_upgrade("cash_upgrade1") == True and cash_mult1 == False:
        upgrade.change_building_profit(building,"building1",1.2)
        upgrade.change_building_profit(building,"building2",1.2)
        upgrade.change_building_profit(building,"building3",1.2)
        upgrade.change_building_profit(building,"building4",1.2)
        upgrade.change_building_profit(building,"building5",1.2)
        cash_mult1 = True
    
    if upgrade.get_cash_upgrade("cash_upgrade2") == True and price_mult1 == False:
        upgrade.change_building_cost(building,"building1",5)
        upgrade.change_building_cost(building,"building2",5)
        upgrade.change_building_cost(building,"building3",5)
        upgrade.change_building_cost(building,"building4",5)
        upgrade.change_building_cost(building,"building5",5)
        price_mult1 = True

    if upgrade.get_cash_upgrade("cash_upgrade4") == True and cash_mult2 == False:
        upgrade.change_building_profit(building,"building1",5)
        upgrade.change_building_profit(building,"building2",5)
        cash_mult2 = True

    if upgrade.get_cash_upgrade("cash_upgrade7") == True and cash_mult3 == False:
        upgrade.change_building_profit(building,"building1",1.2)
        upgrade.change_building_profit(building,"building2",1.2)
        upgrade.change_building_profit(building,"building3",1.2)
        upgrade.change_building_profit(building,"building4",1.2)
        upgrade.change_building_profit(building,"building5",1.2)
        cash_mult3 = True
    
    if upgrade.get_prestige_upgrade("prestige_upgrade1")==True and prestige_cash_mult == False:
        upgrade.change_building_profit(building,"building1",2)
        upgrade.change_building_profit(building,"building2",2)
        upgrade.change_building_profit(building,"building3",2)
        upgrade.change_building_profit(building,"building4",2)
        upgrade.change_building_profit(building,"building5",2)
        prestige_cash_mult=True

    if upgrade.get_prestige_upgrade("prestige_upgrade2")==True and upgrade_price_mult1 == False:
        upgrade.change_cash_upgrade_cost("cash_upgrade1",5)
        upgrade.change_cash_upgrade_cost("cash_upgrade2",5)
        upgrade.change_cash_upgrade_cost("cash_upgrade3",5)
        upgrade.change_cash_upgrade_cost("cash_upgrade4",5)
        upgrade.change_cash_upgrade_cost("cash_upgrade5",5)
        upgrade.change_cash_upgrade_cost("cash_upgrade6",5)
        upgrade.change_cash_upgrade_cost("cash_upgrade7",5)
        upgrade.change_cash_upgrade_cost("cash_upgrade8",5)
        upgrade_price_mult1=True

    #prestige layer upgrades
    if upgrade.get_cash_upgrade("cash_upgrade9")==True and prestigeLayer <= 1:
        prestigeLayer = 1
    
    if upgrade.get_prestige_upgrade("prestige_upgrade3") == True and prestigeLayer <=1.1:
        prestigeLayer = 1.1

    #text for all flexible texts i.e those attached to variables
    cash_count = font.render(wallet.get_cash()+"$ " +wallet.get_cash_per_second(building)+ " cash per second(cps)",True,"black")
    
    prestige_count = font.render(wallet.get_prestige_points() + " + (" + wallet.predict_prestige_profit(upgrade) + ")",True,"black")

    #upgrade cost (cash)
    upgrade1_cash_price=upgradeFont.render(upgrade.get_cash_upgrade_cost("cash_upgrade1"),True,"black")
    upgrade2_cash_price=upgradeFont.render(upgrade.get_cash_upgrade_cost("cash_upgrade2"),True,"black")
    upgrade3_cash_price=upgradeFont.render(upgrade.get_cash_upgrade_cost("cash_upgrade3"),True,"black")
    upgrade4_cash_price=upgradeFont.render(upgrade.get_cash_upgrade_cost("cash_upgrade4"),True,"black")
    upgrade5_cash_price=upgradeFont.render(upgrade.get_cash_upgrade_cost("cash_upgrade5"),True,"black")
    upgrade6_cash_price=upgradeFont.render(upgrade.get_cash_upgrade_cost("cash_upgrade6"),True,"black")
    upgrade7_cash_price=upgradeFont.render(upgrade.get_cash_upgrade_cost("cash_upgrade7"),True,"black")
    upgrade8_cash_price=upgradeFont.render(upgrade.get_cash_upgrade_cost("cash_upgrade8"),True,"black")
    upgrade9_cash_price=upgradeFont.render(upgrade.get_cash_upgrade_cost("cash_upgrade9"),True,"black")

    #for buildings tab
    building1_text=smallfont.render("Purchase 1 house for "+building.get_building_price("building1")+"$ (adds "+building.get_building_profit("building1")+" cps)",True,"black")
    building2_text=smallfont.render("Purchase 1 shop for "+building.get_building_price("building2")+"$ (adds "+building.get_building_profit("building2")+" cps)",True,"black")
    building3_text=smallfont.render("Purchase 1 office building for "+building.get_building_price("building3")+"$ (adds "+building.get_building_profit("building3")+" cps)",True,"black")
    building4_text=smallfont.render("Purchase 1 mall for "+building.get_building_price("building4")+"$ (adds "+building.get_building_profit("building4")+" cps)",True,"black")
    building5_text=smallfont.render("Purchase 1 skyscraper for "+building.get_building_price("building5")+"$ (adds "+building.get_building_profit("building5")+" cps)",True,"black")

    building1_count_text=smallfont.render(building.get_building_count("building1"),True,"black")
    building2_count_text=smallfont.render(building.get_building_count("building2"),True,"black")
    building3_count_text=smallfont.render(building.get_building_count("building3"),True,"black")
    building4_count_text=smallfont.render(building.get_building_count("building4"),True,"black")
    building5_count_text=smallfont.render(building.get_building_count("building5"),True,"black")

    mouse=pygame.mouse.get_pos()#gets mouse pos

    #background for the tree buttons
    screen.fill("bisque4")
    
    #right tab buttons go here
    if tab == 0: #buttons for buildings
        pygame.draw.rect(screen,"darkolivegreen3",[350,0,1000,1000]) #right tab screen

        screen.blit(cash_count,(700,100))

        if 700 <= mouse[0] <=1200 and 300 <= mouse[1]<=350:#buy buttons
            pygame.draw.rect(screen,"darkolivegreen2",[700,300,500,50])
        else:
            pygame.draw.rect(screen,"darkolivegreen1",[700,300,500,50])
        if 700 <= mouse[0] <=1200 and 360 <= mouse[1]<=410:
            pygame.draw.rect(screen,"darkolivegreen2",(700,360,500,50))
        else:
            pygame.draw.rect(screen,"darkolivegreen1",(700,360,500,50))
        if 700 <= mouse[0] <=1200 and 420 <= mouse[1]<=470:
            pygame.draw.rect(screen,"darkolivegreen2",(700,420,500,50))
        else:
            pygame.draw.rect(screen,"darkolivegreen1",(700,420,500,50))
        if 700 <= mouse[0] <=1200 and 480 <= mouse[1]<=530:
            pygame.draw.rect(screen,"darkolivegreen2",(700,480,500,50))
        else:
            pygame.draw.rect(screen,"darkolivegreen1",(700,480,500,50))
        if 700 <= mouse[0] <=1200 and 540 <= mouse[1]<=590:
            pygame.draw.rect(screen,"darkolivegreen2",(700,540,500,50))
        else:
            pygame.draw.rect(screen,"darkolivegreen1",(700,540,500,50))

        pygame.draw.rect(screen,"darkseagreen3",(600,300,90,50))#building count ui
        pygame.draw.rect(screen,"darkseagreen3",(600,360,90,50))
        pygame.draw.rect(screen,"darkseagreen3",(600,420,90,50))
        pygame.draw.rect(screen,"darkseagreen3",(600,480,90,50))
        pygame.draw.rect(screen,"darkseagreen3",(600,540,90,50))

        #explaination text for buildings
        screen.blit(explain_building_count,(600,270))
        screen.blit(explain_building_buy,(750,270))

        #text for buildings
        screen.blit(building1_text,(720,310))
        screen.blit(building2_text,(720,370))
        screen.blit(building3_text,(720,430))
        screen.blit(building4_text,(720,490))
        screen.blit(building5_text,(720,550))

        #text for building count
        screen.blit(building1_count_text,(640,310))
        screen.blit(building2_count_text,(640,370))
        screen.blit(building3_count_text,(640,430))
        screen.blit(building4_count_text,(640,490))
        screen.blit(building5_count_text,(640,550))

    if tab == 1: # buttons for upgrades
        pygame.draw.rect(screen,"lightgreen",[350,0,1000,1000]) #right tab screen

        screen.blit(cash_count,(700,100))

        #upgrade buttons
        if upgrade.get_cash_upgrade("cash_upgrade1")==True or 500 <= mouse[0] <= 650 and 300 <= mouse[1]<=370:
            pygame.draw.rect(screen,"lightblue3",(500,300,150,70))
        else:
            pygame.draw.rect(screen,"lightskyblue2",(500,300,150,70))
        if upgrade.get_cash_upgrade("cash_upgrade2")==True or 660 <= mouse[0] <= 810 and 300 <= mouse[1]<=370:
            pygame.draw.rect(screen,"lightblue3",(660,300,150,70))
        else:
            pygame.draw.rect(screen,"lightskyblue2",(660,300,150,70))
        if upgrade.get_cash_upgrade("cash_upgrade3")==True or 820 <= mouse[0] <= 970 and 300 <= mouse[1]<=370:
            pygame.draw.rect(screen,"lightblue3",(820,300,150,70))
        else:
            pygame.draw.rect(screen,"lightskyblue2",(820,300,150,70))
        if upgrade.get_cash_upgrade("cash_upgrade4")==True or 980 <= mouse[0] <= 1130 and 300 <= mouse[1]<=370:
            pygame.draw.rect(screen,"lightblue3",(980,300,150,70))
        else:
            pygame.draw.rect(screen,"lightskyblue2",(980,300,150,70))
        if upgrade.get_cash_upgrade("cash_upgrade5")==True or 500 <= mouse[0] <= 650 and 380 <= mouse[1]<=450:
            pygame.draw.rect(screen,"lightblue3",(500,380,150,70))
        else:
            pygame.draw.rect(screen,"lightskyblue2",(500,380,150,70))
        if upgrade.get_cash_upgrade("cash_upgrade6")==True or 660 <= mouse[0] <= 810 and 380 <= mouse[1]<=450:
            pygame.draw.rect(screen,"lightblue3",(660,380,150,70))
        else:
            pygame.draw.rect(screen,"lightskyblue2",(660,380,150,70))
        if upgrade.get_cash_upgrade("cash_upgrade7")==True or 820 <= mouse[0] <= 970 and 380 <= mouse[1]<=450:
            pygame.draw.rect(screen,"lightblue3",(820,380,150,70))
        else:
            pygame.draw.rect(screen,"lightskyblue2",(820,380,150,70))
        if upgrade.get_cash_upgrade("cash_upgrade8")==True or 980 <= mouse[0] <= 1130 and 380 <= mouse[1]<=450:
            pygame.draw.rect(screen,"lightblue3",(980,380,150,70))
        else:
            pygame.draw.rect(screen,"lightskyblue2",(980,380,150,70))
        if upgrade.get_cash_upgrade("cash_upgrade9")==True or 740 <= mouse[0] <= 890 and 460 <= mouse[1]<=530:
            pygame.draw.rect(screen,"lightblue3",(740,460,150,70))
        else:
            pygame.draw.rect(screen,"lightskyblue2",(740,460,150,70))

        #upgrade text
        screen.blit(upgrade1_cash,(500,325))
        screen.blit(upgrade2_cash,(660,325))
        screen.blit(upgrade3_cash,(820,325))
        screen.blit(upgrade4_cash,(980,325))
        screen.blit(upgrade5_cash,(500,405))
        screen.blit(upgrade6_cash,(660,405))
        screen.blit(upgrade7_cash,(820,405))
        screen.blit(upgrade8_cash,(980,405))
        screen.blit(upgrade9_cash,(740,485))

        #upgrade costs
        screen.blit(upgrade1_cash_price,(500,350))
        screen.blit(upgrade2_cash_price,(660,350))
        screen.blit(upgrade3_cash_price,(820,350))
        screen.blit(upgrade4_cash_price,(980,350))
        screen.blit(upgrade5_cash_price,(500,430))
        screen.blit(upgrade6_cash_price,(660,430))
        screen.blit(upgrade7_cash_price,(820,430))
        screen.blit(upgrade8_cash_price,(980,430))
        screen.blit(upgrade9_cash_price,(740,510))

    if tab == 2: #prestige tab
        pygame.draw.rect(screen,"cyan3",[350,0,1000,1000])

        pygame.draw.rect(screen,"dodgerblue",[650,50,300,200])#BIG PRESTIGE BUTTON

        screen.blit(prestige_count,(650,20))
        
        #upgrade buttons
        if upgrade.get_prestige_upgrade("prestige_upgrade1") == True or 500 <= mouse[0] <= 650 and 300 <= mouse[1]<=370:
            pygame.draw.rect(screen,"lightsteelblue4",(500,300,150,70))
        else:
            pygame.draw.rect(screen,"lightsteelblue3",(500,300,150,70))
        if upgrade.get_prestige_upgrade("prestige_upgrade2") == True or 660 <= mouse[0] <= 810 and 300 <= mouse[1]<=370:
            pygame.draw.rect(screen,"lightsteelblue4",(660,300,150,70))
        else:
            pygame.draw.rect(screen,"lightsteelblue3",(660,300,150,70))
        if upgrade.get_prestige_upgrade("prestige_upgrade3") == True or 820 <= mouse[0] <= 970 and 300 <= mouse[1]<=370:
            pygame.draw.rect(screen,"lightsteelblue4",(820,300,150,70))
        else:
            pygame.draw.rect(screen,"lightsteelblue3",(820,300,150,70))
        if upgrade.get_prestige_upgrade("prestige_upgrade4") == True or 980 <= mouse[0] <= 1130 and 300 <= mouse[1]<=370:
            pygame.draw.rect(screen,"lightsteelblue4",(980,300,150,70))
        else:
            pygame.draw.rect(screen,"lightsteelblue3",(980,300,150,70))
        if upgrade.get_prestige_upgrade("prestige_upgrade5") == True or 500 <= mouse[0] <= 650 and 380 <= mouse[1]<=450:
            pygame.draw.rect(screen,"lightsteelblue4",(500,380,150,70))
        else:
            pygame.draw.rect(screen,"lightsteelblue3",(500,380,150,70))
        if upgrade.get_prestige_upgrade("prestige_upgrade6") == True or 660 <= mouse[0] <= 810 and 380 <= mouse[1]<=450:
            pygame.draw.rect(screen,"lightsteelblue4",(660,380,150,70))
        else:
            pygame.draw.rect(screen,"lightsteelblue3",(660,380,150,70))
        if upgrade.get_prestige_upgrade("prestige_upgrade7") == True or 820 <= mouse[0] <= 970 and 380 <= mouse[1]<=450:
            pygame.draw.rect(screen,"lightsteelblue4",(820,380,150,70))
        else:
            pygame.draw.rect(screen,"lightsteelblue3",(820,380,150,70))
        

        #upgrade text
        screen.blit(upgrade1_presitge,(500,325))
        screen.blit(upgrade2_presitge,(660,325))
        screen.blit(upgrade3_presitge,(820,325))
        screen.blit(upgrade4_presitge,(980,325))
        screen.blit(upgrade5_presitge,(500,405))
        screen.blit(upgrade6_presitge,(660,405))
        screen.blit(upgrade7_presitge,(820,405))
        
        #upgrade costs
        screen.blit(upgrade1_presitge_price,(500,350))
        screen.blit(upgrade2_presitge_price,(660,350))
        screen.blit(upgrade3_presitge_price,(820,350))
        screen.blit(upgrade4_presitge_price,(980,350))
        screen.blit(upgrade5_presitge_price,(500,430))
        screen.blit(upgrade6_presitge_price,(660,430))
        screen.blit(upgrade7_presitge_price,(820,430))

    #tree buttons here button formatting should be button first then txt
    if 90 <= mouse[0] <= 150 and 130 <= mouse[1] <= 190: 
        pygame.draw.circle(screen,"chartreuse3",(120,160),30)
    else:
        pygame.draw.circle(screen,"chartreuse2",(120,160),30)#changes color if mouse is on button
    screen.blit(caption1,(100,145))

    if 190 <= mouse[0] <= 250 and 130 <= mouse[1]<= 190:
        pygame.draw.circle(screen,"mediumseagreen",(220,160),30)
    else:    
        pygame.draw.circle(screen,"lightgreen",(220,160),30)
    screen.blit(caption2,(200,145))

    if prestigeLayer >= 1:
        if 30 <= mouse[0]<=90 and 230 <= mouse[1] <=290:
            pygame.draw.circle(screen,"cyan4",(60,260),30)
        else:
            pygame.draw.circle(screen,"cyan3",(60,260),30)
        screen.blit(caption3,(40,245))

    if prestigeLayer >=1.1:
        if 140 <= mouse[0]<=200 and 230 <= mouse[1]<=290:
            pygame.draw.circle(screen,"blue",(170,260),30)
        else:
            pygame.draw.circle(screen,"blue",(170,260),30)

    if prestigeLayer >=1.2:

        pygame.draw.circle(screen,"blue",(280,260),30)

    if prestigeLayer >= 2: #doesn't exist yet so these buttons will just chill here for a bit
        pygame.draw.circle(screen,"blue",(60,360),30)

    #lines connecting tree buttons
    pygame.draw.rect(screen,"black",(149,160,43,5))

    pygame.display.flip()


    clock.tick(60) #framerate limiter

pygame.quit()





#to do/problem list 
#finish buttons for 1st layer
#make fonts better
#add text explaining what to do
#add more description text
# #building balancing feels off
