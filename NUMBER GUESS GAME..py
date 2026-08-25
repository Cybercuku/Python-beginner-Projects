import sys
import random
while True:
   try:
      level = int(input("Level: "))
      if level > 0:
         secret = random.randint(1,level)
         while True:
            try:
               guess = int(input("Guess: "))
               if guess > 0:
                  if guess == secret:
                     print("Just right")
                     sys.exit()
                  elif guess < secret:
                     print("Too small!")
                  elif guess > secret:
                     print("Too large!")   
            except ValueError:
               pass
                
   except ValueError:
      pass
      
 

    
        
   

