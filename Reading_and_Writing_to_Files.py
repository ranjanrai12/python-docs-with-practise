# Open a file 

# with open("dictinoary.py", "r") as f:
#     content = f.read(10)
#     print(content)
 

# with open("dictinoary.py") as f:
#     for line in f:
#         print(line)


# with open("dictinoary.py", "r") as f:
#     chunk_size = 10

#     content = f.read(chunk_size)

#     while len(content) > 0:
#         print(content)
#         content = f.read(chunk_size)



# with open("dictinoary.py") as f:
#     print(f.read(10))
#     f.seek(0)
#     print(f.read(10))

# with open("dictinoary.py", "a") as f:
#     f.write("\nHello world")

# with open("dictinoary.py", 'r') as rf:
#     with open("condition.py", "w") as wf:
#         for line in rf:
#             wf.write(line)