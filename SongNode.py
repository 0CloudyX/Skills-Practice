class SongNode:
    def __init__(self, song, next=None):
        self.song = song
        self.next = next

# For testing
def print_linked_list(node):
    current = node
    while current:
        print(current.song, end=" -> " if current.next else "")
        current = current.next
    print()
        
top_hits_2010s = SongNode("Uptown Funk")
bad_romance = SongNode("Bad romance")
party_rock_anthem = SongNode("Party Rock Anthem")
top_hits_2010s.next = party_rock_anthem
party_rock_anthem.next = bad_romance

print_linked_list(top_hits_2010s)
