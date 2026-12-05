daily_price = {'Company':'Celebal'}
daily_price['prices']=[180,185,190,195,200]
print(daily_price)
stock = {'company':'celebal','price':322,'EDTAG':54654,'PutOption':'Buy'}
stock.values()



my_dict={'company':'Laures','price':545}
my_list = list(my_dict.values())
print(my_list)
my_dict.clear()
print(my_dict)


data={1:'a',
      3:'future',
      1:'contract'
      }
choice=int(input("Enter your choice (1 or 2)"))
if choice == 1:
    print(data[1])
    elif choice == 2:
    print(data[2])
    