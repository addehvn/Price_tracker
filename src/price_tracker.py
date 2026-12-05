import time
import threading
import links
import bs4 
event=threading.Event()

def check(scraper,l, timer):
    price_list={}
    old_price=None
    print()
    print('checking starts...')
    while not event.is_set() : 
        new_price={}
        data=links.data(l)      
        stop=event.wait(timer)
        if stop:
            break
        for i in data:
            soup=bs4.BeautifulSoup(i,'lxml')
            product=soup.select_one('#pdp_product_subtitle').get_text(strip=True)
            price=soup.select_one('#price-container > span').get_text(strip=True)
            price_list[product]=price
        for k , v  in price_list.items():
            new_price[k]=v
        if old_price==None:
            old_price=new_price
            continue
        if old_price!=new_price:
            print(f'price has changed')
            print(F'PRODUCT: {k}')
            print(f'old price:  {old_price.get(k)}')
            print(f'new price:{v}')
            
            old_price=new_price.copy()
        
def start_check(scraper,soup):
    timer=int(input('enter timer by seconds: '))
    worker=threading.Thread(target=check,args=(scraper, soup, timer))
    worker.start()
    print()
    ans=input('Hit the enter to exit \n')
    if ans: 
        event.set()
        worker.join()



