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

#price mults
price_mult1 = False

#prestige layers
prestigeDone = False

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

#upgrade cost (cash)
upgrade1_cash_price=upgradeFont.render("300$",True,"black")
upgrade2_cash_price=upgradeFont.render("1000$",True,"black")
upgrade3_cash_price=upgradeFont.render("3000$",True,"black")
upgrade4_cash_price=upgradeFont.render("10000$",True,"black")
upgrade5_cash_price=upgradeFont.render("30000$",True,"black")
upgrade6_cash_price=upgradeFont.render("140000$",True,"black")
upgrade7_cash_price=upgradeFont.render("500000$",True,"black")
upgrade8_cash_price=upgradeFont.render("850000$",True,"black")
upgrade9_cash_price=upgradeFont.render("2000000$",True,"black")

#button text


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
                                
    #debug tools
    keys = pygame.key.get_pressed()
    if keys[pygame.K_c]:
           wallet.debug_cash()
                
    #set currency into motion
    wallet.calculate_cash(building)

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
    
    if upgrade.get_cash_upgrade("cash_upgrade9")==True and prestigeDone == False:
        prestigeLayer = 1
        prestigeDone == True


    #text for all flexible texts i.e those attached to variables
    cash_count = font.render(wallet.get_cash()+"$ " +wallet.get_cash_per_second(building)+ " cash per second(cps)",True,"black")

    #for buildings tab
    #should replace the temp names once layer 1 is done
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
    
    #right tab should change color with tab

    #right tab buttons go here
    if tab == 0: #buttons for buildings
        pygame.draw.rect(screen,"darkolivegreen3",[350,0,1000,1000]) #right tab screen

        screen.blit(cash_count,(700,100))

        pygame.draw.rect(screen,"darkolivegreen1",[700,300,500,50])#buy buttons
        pygame.draw.rect(screen,"darkolivegreen1",(700,360,500,50))
        pygame.draw.rect(screen,"darkolivegreen1",(700,420,500,50))
        pygame.draw.rect(screen,"darkolivegreen1",(700,480,500,50))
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

        pygame.draw.rect(screen,"lightskyblue2",(500,300,150,70))#upgrade buttons
        pygame.draw.rect(screen,"lightskyblue2",(660,300,150,70))
        pygame.draw.rect(screen,"lightskyblue2",(820,300,150,70))
        pygame.draw.rect(screen,"lightskyblue2",(980,300,150,70))
        pygame.draw.rect(screen,"lightskyblue2",(500,380,150,70))
        pygame.draw.rect(screen,"lightskyblue2",(660,380,150,70))
        pygame.draw.rect(screen,"lightskyblue2",(820,380,150,70))
        pygame.draw.rect(screen,"lightskyblue2",(980,380,150,70))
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

    if prestigeLayer >= 1: #prestige layer 1 & 1.5 are part of the same layer I just don't want to overwhelm the player
        if 30 <= mouse[0]<=90 and 230 <= mouse[1] <=290:
            pygame.draw.circle(screen,"cyan4",(60,260),30)
        else:
            pygame.draw.circle(screen,"cyan3",(60,260),30)

    if prestigeLayer >=1.5:
        pygame.draw.circle(screen,"blue",(170,260),30)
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
