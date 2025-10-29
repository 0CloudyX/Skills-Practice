class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next

# For testing
def print_linked_list(head):
    current = head
    while current:
        print(current.value, end=" -> " if current.next else "\n")
        current = current.next

def count_critical_points(song_audio):
    prev = song_audio
    curr = song_audio.next
    count = 0

    while curr.next:
        next = curr.next
        if (curr.value > prev.value and curr.value > curr.next.value) or (curr.value < prev.value and curr.value < curr.next.value):
            count  += 1
        prev = curr
        curr = next
    return count

song_audio = Node(5, Node(3, Node(1, Node(2, Node(5, Node(1, Node(2)))))))

print(count_critical_points(song_audio))