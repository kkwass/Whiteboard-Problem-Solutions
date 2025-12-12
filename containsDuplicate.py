# Karlee Wasson   12-9-25
# COM S 1270
# Need code practice


def hasDuplicate(nums) -> bool: # neetcode solution
    seen = set()
    for num in nums:
        if num in seen:
            return True
        seen.add(num)
    return False

def main(): # added for vscode to run
    nums = [1,2,3,4,1,6,4]
    result = hasDuplicate(nums)

    if result:
        print("Duplicate found.")
    else:
        print("No duplicates found.")

if __name__ == "__main__":
    main()
