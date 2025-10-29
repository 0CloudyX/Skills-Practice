def reverse_comments_queue(comments):
  
    stack  = []
    result =  []
    
    for i in range (len(comments)):
        stack.append(comments[i])

    for i in range (len(stack)):
        result.append(stack.pop())

    return result

print (reverse_comments_queue(["Nice post!", "Thanks for sharing.", "Great read!"])) # ["Great read!", "Thanks for sharing.", "Nice post!"]