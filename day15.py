import time
hours = int ( time.strftime('%H'))
if hours >= 4 and hours <=11.50 :
   print ("good morning sir")
elif hours >= 12 and hours <= 15 :
     print("good afternoon")
elif hours >= 15 and hours <= 19 :
   print ("good evening")    
elif hours >= 19 and hours <= 24 :
   print ("good night")
   