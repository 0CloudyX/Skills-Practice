def count_suits_iterative(suits):
    if suits == []:
       return 0 
    
    diffSuits = 1

    for x in range(1,len(suits)):
        if suits[x] is not suits[x-1]:
            diffSuits += 1

    return diffSuits

    
def count_suits_recursive(suits):
    if suits == []:
       return 0
    
    if suits[0] in suits[1:]:
        return count_suits_recursive(suits[1:])
    else:
        return 1 + count_suits_recursive(suits[1:])

print(count_suits_iterative(["Mark I", "Mark I", "Mark III"]))
print(count_suits_recursive(["Mark I", "Mark I", "Mark III"]))