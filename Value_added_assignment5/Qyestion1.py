#Largest odd number in a string:
def LargestOddNumber(s:str)-> str:
    for i in range(len(s)-1 , -1, -1):
        if int(s[i])%2  != 0:
            return s [:i+ 1]
    return ""

s = "354276"

result = LargestOddNumber(s)
print("Largest Odd Number:", result)