import re
import sys


def main():
    print(count(input("Text: ")))


def count(s):
    s = s.lower()
    pattern = r'(^um| um)(\w+|\s)?'
    return len(re.findall(pattern,s))



if __name__ == "__main__":
    main()