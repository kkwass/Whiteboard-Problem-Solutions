# Karlee Wasson   12-9-25
# COM S 1270
# Need code practice


def topKFrequent(nums, k): # neetcode solution
    count = {}
    for num in nums:
        count[num] = 1 + count.get(num, 0)

    arr = []
    for num, cnt in count.items():
        arr.append([cnt, num])

    arr.sort()

    res = []
    while len(res) < k:
        res.append(arr.pop()[1])

    return res

def main(): #added
    nums = [int(x) for x in input("Enter numbers separated by spaces: ").split()]
    k = int(input("Enter k: "))

    result = topKFrequent(nums, k)
    print("Top", k, "frequent numbers:", result)

if __name__ == "__main__":
    main()
