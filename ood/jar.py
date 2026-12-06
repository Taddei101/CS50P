
import sys

class Jar:

    def __init__(self, capacity=12):

        if type(capacity) != int or capacity < 0:
            raise ValueError("Not non negative integer")

        self._capacity = capacity
        self._size = 0


    def __str__(self):
        return self._size * "🍪"

    def deposit(self, n):
        if self._size + n > self._capacity:
            raise ValueError("Jar overflowing")

        self._size += n


    def withdraw(self, n):
        if self._size - n < 0:
            raise ValueError()

        self._size -= n


    @property
    def capacity(self):
        return self._capacity

    @property
    def size(self):
        return self._size


def main():

  if len(sys.argv)>1 :
    pote = Jar(int(sys.argv[1]))
  else:
    pote = Jar(10)

  while True:
    transaction = input("Select transaction [Deposit/Withdraw]: ")
    number = int(input("Select number of cookies: "))
    if transaction == "Deposit":
        pote.deposit(number)
    elif transaction == "Withdraw":
        pote.withdraw(number)

    print(str(pote))


if __name__ == "__main__":
    main()
