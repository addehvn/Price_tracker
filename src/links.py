import requests
import bs4
def link_list(l):
    link=input("Enter nike product's link: ")
    l.append(link)

def data(l):
    html_list=[]
    for i in l: 
        r=requests.get(i)
        data=r.text
        html_list.append(data)
    return html_list
