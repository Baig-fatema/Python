def whatToBuy(prices, quantities, restriction, names):
    # Write code here
    if len(prices) == 0:
       return [[], 0]
    buy_list=[]
    sumofprice=0
    for i in prices:
        sumofprice+=i
    avg_price=sumofprice/len(prices) 
    sumofquan=0
    for i in quantities:
        sumofquan+=i 
    avg_quan=sumofquan/len(quantities)
    
    for i in range(len(prices)):
        price=prices[i]
        quan=quantities[i]
        total_price_to_buy=(quan*price)/(avg_quan*avg_price)
        if(total_price_to_buy<=restriction):
            buy_list.append(names[i])

    removed_items_number=len(names)-len(buy_list)
    buy_list.sort
    return[buy_list,removed_items_number]   

        
prices=[5, 2, 9, 3, 1, 2, 9]
quantities=[1, 1, 1, 1, 6, 6, 6]
restriction=0.5
names=['pencil', 'bottle', 'wallet', 'phone', 'toy', 'mouse', 'door']
#(quantity * price) / (average_quantity * average_price)
lst=whatToBuy(prices, quantities, restriction, names)
print(lst)
print("Second Test Case : ")
lst=whatToBuy([1],[5],10,['table'])
print(lst)
print("Third Test Case: ")
lst=whatToBuy([],[],0,[])
print(lst)