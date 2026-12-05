import links 
import bs4
def collection(l):
    col_list=[]
    data=links.data(l)
    for i in data:
        soup=bs4.BeautifulSoup(i,'lxml')
        collection_name=soup.select_one('#pdp_product_title')
        col_list.append(collection_name.get_text())
    for j in col_list:
        print(f'Collection: {j}')


def product(l):
    prod_list=[]
    data=links.data(l)
    for i in data:
        soup=bs4.BeautifulSoup(i,'lxml')
        product_name=soup.select_one('#pdp_product_subtitle')
        prod_list.append(product_name.get_text())
    for j in prod_list:
        print(f'Product: {j}')


def price(l):
    price_list=[]
    data=links.data(l)
    for i in data:
        soup=bs4.BeautifulSoup(i,'lxml')
        price=soup.select_one('#price-container > span')
        price_list.append(price.get_text())
    for j in price_list:
        print(f'Price: {j}')

def details(l):
    collection(l)
    product(l)
    price(l)
