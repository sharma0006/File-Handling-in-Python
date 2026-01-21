filename = "/Users/sumitsharma/Documents/Studeents.txt"
with open("/Users/sumitsharma/Documents/Studeents.txt","r") as file:
    # content = file.read()
        # content = file.readline()
        # lines_list = file.readlines()
        line_count = sum(1 for line in file)
        # for line in file:
        print(line_count)