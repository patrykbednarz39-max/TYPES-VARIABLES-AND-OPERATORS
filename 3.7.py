
total_population = 8000000000 
north_population = 7200000000  


south_population = total_population - north_population

north_percentage = (north_population / total_population) * 100
south_percentage = (south_population / total_population) * 100

print("World population:", total_population)
print("Northern Hemisphere population:", north_population)
print("Northern Hemisphere in %:", north_percentage)
print("Southern Hemisphere population:", south_population)
print("Southern Hemisphere in %:", south_percentage)
