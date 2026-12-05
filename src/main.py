import bs4 
import requests
import scraper
import price_tracker
import links
l=[]

links.link_list(l)


# Main menu
loop =True
while loop == True:
    print('----- Main menu -----')
    print()
    print('1. Add link')
    print('2. Full detail')
    print('3. Collection name')
    print('4. Product name')
    print('5. Price')
    print('6. Turn on checker')
    print('7. Exit')
    choose=int(input('Choose a number from list: '))
    try:
        if choose == 1:
            links.link_list(l)
        if choose == 2:
            scraper.details(l)
        if choose == 3: 
            scraper.collection(l)
        if choose == 4:
            scraper.product(l)
        if choose == 5:
            scraper.price(l)
        if choose == 6:
            price_tracker.start_check(scraper,l)
        if choose == 7:
            print('Have a nice day')
            loop = False 
    except ValueError as err:
        choose  
