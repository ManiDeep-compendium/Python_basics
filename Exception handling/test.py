a = 0
b = 4
try:
  print(a/b)
  print("fvdc" + 2)
  print(b/a)
except ZeroDivisionError as e:
    print(f"Error {e}")
    # print(type(e).__name__,"error type")
except:
    print("something went wrong")
print("Math execution order completed")
