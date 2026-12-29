with open("Day 009/file.txt") as f:
    print(f.read())



# UPdated Python
with (open("Day 009/file.txt") as f1,
      open("Day 009/Write_File.txt") as f2):
    print(f1.read())
    print(f2.read())