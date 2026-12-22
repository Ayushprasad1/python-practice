with open('notes2.txt','r') as f:
    data = f.readlines()
    no_of_lines = len(data)
    for i in range(no_of_lines):
        print((i+1),". ",data[i],sep ='' ,end = '')
    
    
