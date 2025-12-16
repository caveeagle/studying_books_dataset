
input_file = r"D:\BigData\library_authors_dump.txt"  # lines: 14_890_320

input_file = r"D:\BigData\library_works_dump.txt"    # lines: 40_560_519

str_count = 0

print('Begin work...')

with open(input_file, "r", encoding="utf-8", errors="replace") as fin:
    
    for line in fin:
        
        str_count += 1
        
        if(str_count%1000_000==0):
            print(str_count//1000_000)
    
    
    print('\nCount of lines:',str_count)

##########################################

print('\nJob finished')    
    