import sys

def goldielock_approved(nums):
    if len(nums) % 2 == 0:
        return ("-1")
    else:
        nums.sort
        x = len(nums) / 2
        return (nums[int(x)])

if __name__ == "__main__":
    args = list(map(int, sys.argv[1:]))
    print (goldielock_approved(args))