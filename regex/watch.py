import re
import sys

def main():
    print(parse(input("HTML: ")))

def parse(s):
    pattern = r'(https?://)(www\.)?(youtube\.com/)embed/(.+)$'
    if re.search(pattern,s):

       for item in re.sub(pattern, r"\1youtu.be/\4", s).split("\""):
           if "http" in item:
               return item


if __name__ == "__main__":
    main()
