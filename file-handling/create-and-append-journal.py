with open("journal.txt","x") as f:
    data = "Entry1 \nEntry2\n"
    chars_written = f.write(data)
    f.close

with open("journal.txt","a") as d:
    data = "Entry3\n"
    chars_written = d.write(data)
    d.close