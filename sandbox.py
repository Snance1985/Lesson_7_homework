# Tell me the first year multiple of 14 between 2000 and 2100
for year in range(2000, 2101):
   # If the year is multiple of 14, print it and break
   if year % 14 == 0:
       print(f"{year} is multiple of 14.")
       break