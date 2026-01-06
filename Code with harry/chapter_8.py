def greatestOfThreeNumbers(a,b,c):
    if a>c and a>b:
        return a
    elif b>a and b>c:
        return b
    else:
        return c
    
print(greatestOfThreeNumbers(1,2,3))   

def celciusToFarenheit(c):
    return (c/5)*9+32

print(celciusToFarenheit(37.777777))

def PatternRecusrion(n):
    if(n>0):
        print(n*("*"))
        return PatternRecusrion(n-1)
    return ""

PatternRecusrion(5)

def inchToCm(inch):
    return inch*2.54

print(inchToCm(6))