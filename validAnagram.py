# Karlee Wasson   12-9-25
# COM S 1270
# Need code practice


def isAnagram(s: str, t: str) -> bool: # neetcode solution
    if len(s) != len(t):
        return False
    return sorted(s) == sorted(t)

def main(): # added
    s = input("Enter the first string: ")
    t = input("Enter the second string: ")

    if isAnagram(s, t):
        print("Strings ARE anagrams.")
    else:
        print("Strings are NOT anagrams.")

if __name__ == "__main__":
    main()
