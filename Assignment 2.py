#Enter user's name
name = input("Hello. Please enter your name: ")

#Enter user's height in centimetres
height_cm = int(input("Please enter your height in centimetres: "))

#Convert cm into inches
height_inches = height_cm / 2.54

#Calculate how many feet in height
height_feet = int(height_inches // 12)

#Calculate leftover inches in height 
inches = int(height_inches % 12)

#Calculate quarter inches 
height_qtinches = int((height_inches % 12 - inches) * 4)

#Print out message
print("Dear,",name.upper(),", you are",height_feet,"ft,",inches,"and",height_qtinches,"/4 in tall.")

input("\nPress the enter key to exit.")