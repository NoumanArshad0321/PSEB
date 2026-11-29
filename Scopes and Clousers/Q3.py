def count_types(text:str) -> tuple[int,int,int,int]:
   
   letters = 0
   digits = 0
   spaces = 0
   others = 0

   for char in text:
      if char.isalpha():
         letters += 1
      elif char.isdigit():
         digits +=1
      elif char.isspace():
         spaces +=1 
      else:
         others += 1 

   return(letters,digits,spaces,others)

sample = "Pakistan 2026"

print(count_types(sample))

