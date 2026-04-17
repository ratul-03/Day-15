import os
import psutil


mark1 = [ 2, 4, 6, 8, 10, 45, 32, 5, 7, 46 ]
# print(mark1)

mark1.append(33)
# mark1.reverse()
# mark1.sort()

print(mark1.index(33))

print(mark1)

mark2 = mark1.copy()
print(mark2)

mark2.insert(3, 555)

print(mark2)

a1 = [1, 2, 3]
a2 = [4, 5, 6]

a3 = a1 + a2
print(a3)

if 7 in mark1:
  # print(True)
  pass

else:
  # print(False)
  pass

ls1 = [i for i in range(4)]
# print(ls1)

ls2 = [i for i in range(4) if i % 2 != 0]
# print(ls2)


def get_full_memory():
  # Get the current process ID
  process = psutil.Process(os.getpid())
  # memory_info().rss returns usage in bytes
  mem_bytes = process.memory_info().rss 
  return mem_bytes / (1024 ** 2) # Convert to MiB

print(f"Total Memory Usage: {get_full_memory():.2f} MB")

