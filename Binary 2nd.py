def Binary(str):
    if str is None:
        return -1
    result = int(str[0])
    
    for i in range(1, len(str), 2):
        operator = str[i]
        nextval= int(str[i + 1])

        if operator == 'A':      
            result = result & nextval
        elif operator == 'B':   
            result = result | nextval
        elif operator == 'C':    
            result = result ^ nextval

    return result
   
print(Binary("1C0C1C1A0B1"))