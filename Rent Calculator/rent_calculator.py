# how to use this progrsam 
#we will take input for rent / food / wifi / electricity 

rent = int(input("Enter the Rent : "))
food = int (input ("Enter the food Bill : "))
wifi = int (input("Enter the wifi bill :"))
electricity = int ( input("Enter the bill :"))
elccharge= int (input("how much charge per bill :"))
tottalbill =(electricity*elccharge)
person = int(input("how many person in room : "))
cast = (rent+food + wifi+ tottalbill)// person 
print("the tottal cast ")
print( cast)