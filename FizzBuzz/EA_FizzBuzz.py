def FizzBuzz(n):
    for i in range(1, n+1):
        if i % 3 == 0 and i % 5 ==0:
            print("FizzBuzz")
        elif i % 3 == 0:
            print("Fizz " , i)
        elif i % 5 == 0:
            print("Buzz " , i)
        else:
            print(i)



if __name__ == "__main__":
    FizzBuzz(int(input("Digite um número: ")))