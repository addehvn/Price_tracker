import time
import threading

event=threading.Event()



def check(scraper,soup, timer ):
    old_price=scraper.price(soup)
    print()
    print('checking starts...')
    while not event.is_set() :       
        stop=event.wait(timer)

        if stop:
            break
        new_price=scraper.price(soup)
        if old_price!=new_price:
            print('price has changed')
            print(f'price is: {new_price}')
            old_price=new_price
        

       
def start_check(scraper,soup):
    timer=int(input('enter timer with seconds: '))
    worker=threading.Thread(target=check,args=(scraper, soup, timer))
    worker.start()
    print()
    ans=input('Hit the enter to exit \n')
    if ans: 
        event.set()
        worker.join()



