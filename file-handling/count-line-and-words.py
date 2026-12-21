with open('notes.txt','r') as f:
    lines = f.readlines()
    line_count = len(lines)
    print("Lines =",line_count)
    count = 0
    for i in range(line_count):
        count += len(lines[i].split())

print("Word count =",count)



    