class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


def collect_false_evidence(evidence):
    if not evidence:
        return []  # return an empty list, not 0

    # Floyd's cycle detection
    slow, fast = evidence, evidence
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            break
    else:
        return []  # no cycle reachable from head

    # Find cycle entry
    p1, p2 = evidence, slow
    while p1 is not p2:
        p1 = p1.next
        p2 = p2.next
    start = p1

    # Collect all values in the cycle
    vals = []
    cur = start
    while True:
        vals.append(cur.value)
        cur = cur.next
        if cur is start:
            break
    return vals

clue1 = Node("Unmarked sedan seen near the crime scene")
clue2 = Node("The stolen goods are at an abandoned warehouse")
clue3 = Node("The mayor is accepting bribes")
clue4 = Node("They dumped their disguise in the lake")
clue1.next = clue2
clue2.next = clue3
clue3.next = clue4
clue4.next = clue2

clue5 = Node("A masked figure was seen fleeing the scene")
clue6 = Node("Footprints lead to the nearby woods")
clue7 = Node("A broken window was found at the back")
clue5.next = clue6
clue6.next = clue7

if __name__ == "__main__":
    print(collect_false_evidence(clue1))
    print(collect_false_evidence(clue5))