with open('notes2.txt','r') as f:
    data = f.readlines()

with open('reverse.txt','w') as d:
    for line in reversed(data):
        d.write(line.strip()+'\n')
    

