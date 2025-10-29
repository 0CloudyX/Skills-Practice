

#haystack = [party animals suck]
#needle = ty
# return 3

def needle_finder(haystack, needle):

    if needle == null():
        return 0

    for x in range(len(haystack) - len(needle) + 1):
        if haystack[x:x+len(needle)] == needle:
            return x
        
    return -1

haystack = "sadbutsad" 
needle = "sad"

print (needle_finder)