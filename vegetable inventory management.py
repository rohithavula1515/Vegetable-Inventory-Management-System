veg = ['brinjal', 'tomato', 'onion']
quantity = [10, 15, 7]
price = [50, 25, 35]
cost_price=[45,20,30]
user_name=[]
phone_no=[]
total_bill1=0
sale_item=[]
sale_quant=[]
u_veg = []
u_amt = []
u_quantity = []
while True:
    ch = input("chose your view(OWNERS VIEW /CUSTOMERS VIEW/EXIT)")
    if ch == "OWNERS VIEW":
        while True:
                print("1.Add items to inventory:")
                print("2.remove items in inventory:")
                print("3.update items in inventory:")
                print("4.view the cart:")
                print("5.view user details:")
                print("6.to view total revenue:")
                print("7.to view itemized profit")
                print("8.to exit")
# inventory----------------------------------------------
# add item code------------------------------------------
                ch=int(input("enter your choice:"))
                if ch==1:
                    item = input("enter the item name:")
                    if item in veg:
                        print("item is already available")
                    else:
                        veg.append(item)
                        qty = float(input("enter the quantity"))
                        idx = veg.index(item)
                        quantity.insert(idx, qty)
                        rate = int(input("enter the price of item"))
                        price.insert(idx, rate)

# remove item-----------------------------------------
                elif ch==2:
                    item = input("enter the item name to remove:")
                    if item in veg:

                        idx = veg.index(item)
                        veg.remove(item)
                        quantity.pop(idx)
                        price.pop(idx)
                    else:
                        print("your entered item is not in cart")
# update item-----------------------------------------------------
                elif ch==3:
                    item = input("enter the item name to update")
                    if item in veg:
                        idx = veg.index(item)
                        ch1 = input("enter whether you need to update(price/quantity/both)")
                        if ch1 == 'quantity':
                            quant = int(input("enter the value of quantity to update:"))
                            quantity[idx] = quant
                        elif ch1 == 'price':
                            rate = int(input("enter the updated value of price:"))
                            price[idx] = rate
                        elif ch1 == "both":
                            quant = int(input("enter the value of quantity to update:"))
                            quantity[idx] = quant
                            rate = int(input("enter the updated value of price:"))
                            price[idx] = rate
                    else:
                        print("item you need to update is not in cart")
#view cart-------------------------------------------------------------
                elif ch==4:
                    print('*' * 7, 'PRODUCTS INFO', '*' * 7)
                    print(veg)
                    print(quantity)
                    print(price)
                    print('-' * 20)
# customer details code--------------------------------
                elif ch==5:
                    print(user_name)
                    print(phone_no)
#total revenue-------------------------------------------------------------
                elif ch==6:
                    print("-------,TOTAL REVENUE OF ITEMS,------------")
                    print(total_bill1)
                elif ch==7:


                    item1 = input("Enter item name: ")

                    if item1 in veg:

                        idx = veg.index(item1)

                        cp = cost_price[idx]
                        sp = price[idx]

                        profit = 0

                        for i in range(len(sale_item)):

                            if sale_item[i] == item1:
                                profit += (sp - cp) * sale_quant[i]

                        print("Profit of", item1, "=", profit)

                    else:

                        print("Item not found.")
                elif ch==8:


                    ch1 = input("do you want to exit(yes/no)")
                    if ch1 =="yes":
                        break
                else:
                    break
# ---------------USers View----------------------------
    elif ch=="CUSTOMERS VIEW":
        while True:
                print("it is mandate to enter the your details plaese enter(0):")
                print("1.Add items to cart:")
                print("2.remove items in cart:")
                print("3.update items in cart:")
                print("4.view the cart:")
                print("5.to view total bill:")
                print("6.to exit")
                ch1=int(input("enter your choice:"))
                if ch1==0:

                    ch=input('--------------please enter your details----------')
                    ch1=input("enter your name:")
                    user_name.append(ch1)
                    phone=int(input("enter your phone_no:"))
                    phone_no.append(phone)
                    ch2=input("have you entered your details(yes/no):")
#add cart-----------------------------------------------
                elif ch1==1:

                    u_item=input("enter the item name:")
                    if u_item in veg:
                        if u_item in u_veg:
                            print("your item is in cart please enter (3) to update value")
                        else:
                            u_veg.append(u_item)
                            u_qty=float(input("enter how much quantity you need:"))
                            idx=veg.index(u_item)
                            idx1=u_veg.index(u_item)
                            sale_item.append(u_item)

                            if u_qty<quantity[idx]:
                                u_quantity.append(u_qty)
                                amt=price[idx]*u_qty
                                u_amt.append(amt)
                                sale_quant.append(u_qty)
                                quantity[idx]-=u_qty


                            else:
                                print("out of stock")


                    else:
                        print("not available")

#remove item program
                elif ch1==2:
                        r_item=input("enter the item name that you need to remove:")
                        if r_item not in u_veg:
                            print("Vegetable does not exist")
                        else:
                            idx1 = u_veg.index(r_item)
                            u_veg.pop(idx1)
                            u_amt.pop(idx1)
                            u_quantity.pop(idx1)
                            sale_item.pop(idx1)
                            sale_quant.pop(idx1)
#update cart---------------------------------------------
                elif ch1==3:
                        u_item = input("enter the item name to update its quantity")
                        idx1 = u_veg.index(u_item)
                        if u_item in u_veg:

                            ch=input("do you want (increase/decrease) your item")
                            ch1=input("to increases item in your cart enter(yes),to decrease enter(no)")

                            if ch1=="yes":
                                i_qty=float(input("enter how much quantity to increase:"))
                                u_quantity[idx1]=u_quantity[idx1]+i_qty
                                sale_quant[idx1]=sale_quant[idx1]+i_qty
                            elif ch1=="no":
                                i_qty=float(input("enter the quantity of items to decrease:"))
                                u_quantity[idx1]=u_quantity[idx1]-i_qty
                                sale_quant[idx1] = sale_quant[idx1] - i_qty

                elif ch1==4:
                    print('*' * 10, "your cart details", '*' * 10)
                    print(u_veg)
                    print(u_quantity)
                    print(u_amt)


#bill program-----------------------------------------------------------
                elif ch1==5:
                    total_bill=0
                    for i in range(len(u_veg)):
                        print(f'{u_veg[i]: <10} {u_quantity[i]: <5} {u_amt[i]}')
                        total_bill+=u_amt[i]
                    print('-'*20,total_bill)
                    total_bill1+=total_bill1
                #exit section code
                elif ch1==6:
                    print("THANK YOU,VISIT AGAIN")

                    u_quantity.clear()
                    u_veg.clear()
                    u_amt.clear()
                    break
                else:
                    print("invalid choice")
    if ch=="exit":
        break
