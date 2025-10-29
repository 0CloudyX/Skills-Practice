def is_valid_post_format(posts):
    
    dict = {'(': ')', '{': '}', '[': ']'}
    stack = []
   
    for i in range (len(posts)):
        if stack and stack[-1] == dict.get(posts[i]) and posts[i] in dict.keys():
            stack.pop()
            continue
        stack.append(posts[i])
    return len(stack) == 0

print(is_valid_post_format("()"))
print(is_valid_post_format("()[]{}")) 
print(is_valid_post_format("(]"))