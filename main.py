import numpy as np

a = np.array([1, 2, 3])
b = np.array([4, 5, 6])

while True:
    print("\n1.Type\n2.ndim\n3.Shape\n4.Size\n5.Dtype\n6.Max\n7.Sum\n8.Add\n9.Subtract\n10.Exit")
    ch = input("Enter your choice: ")

    if ch == "1":
        print(type(a))
    elif ch == "2":
        print(a.ndim)
    elif ch == "3":
        print(a.shape)
    elif ch == "4":
        print(a.size)
    elif ch == "5":
        print(a.dtype)
    elif ch == "6":
        print(a.max())
    elif ch == "7":
        print(a.sum())
    elif ch == "8":
        print(np.add(a, b))
    elif ch == "9":
        print(np.subtract(a, b))
    elif ch == "10":
        break
    else:
        print("Invalid Choice")
