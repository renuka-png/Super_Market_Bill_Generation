from datetime import datetime
name=input("Enter your name:")
#LISTS of items
lists='''
Rice    Rs 20/kg
Sugar   Rs 30/kg
Salt    Rs 20/kg
Oil     Rs 80/liter
Paneer  Rs 110/kg
Maggie  Rs 50/kg
Boost   Rs 90/each
Colgate Rs 85/each
'''
#declaration
price=0
pricelist=[]
totalprice=0
finalprice=0
ilist=[]
qlist=[]
plist=[]

#rates for items
items={"rice":20,"sugar":30,"salt":20,"oil":80,"paneer":110,"maggie":50,"boost":90,"colgate":85}

option=int(input("for list of items press 1:"))
if option==1:
    print(lists)
for i in range(len(items)):
    inp1=int(input("if you want to buy press 1 or 2 for exit:"))
    if inp1==2:
        break
    if inp1==1:
        item=input("Enter your items:")
        quantity=int(input("Enter quantity:"))
        if item in items.keys():
            price=quantity*(items[item])
            pricelist.append((item,quantity,items,price))
            totalprice+=price
            ilist.append(item)
            qlist.append(quantity)
            plist.append(price)
            gst=(totalprice*5)/100
            finalamount=gst+totalprice
        else:
            print("sorry you entered item is not available")
    else:
        print("you entered wrong number")
    inp=input("can i bill the items Yes or No:")
    if inp=="Yes":
        pass
        if finalamount!=0:
            print(25*"=","Smart Supermarket",25*"=")
            print(28*" ","Hyderabad")
            print("name:",name,30*" ","Date:",datetime.now())
            print(75*"-")
            print("sno",8*" ","items",8*" ","quantity",3*" ","price")
            for i in range(len(pricelist)):
                print(i,8*' ',5*'',ilist[i],5*'  ',qlist[i],8*" ",plist[i])
            print(75*"-")
            print(50*" ",'ToatalAmount:','Rs',totalprice)
            print("gst amount",40*" ",'Rs',gst)
            print(75*"-")
            print(50*" ",'FinalaAount:','Rs',finalamount)
            print(75*"-")
            print(20*" ","thanks for visiting")
            print(75*"-")









