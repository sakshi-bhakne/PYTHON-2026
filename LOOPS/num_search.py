#Map , filter an reduce

nums = [1,3,4,5,6,7]

result = list(map(lambda x:x*2,nums))
print(result)

#change to uppercase
names = ["sakshi","sujal","sampada"]

result = list(map(str.upper,names))
print(result)

#print even numbers.
nums = [1,2,3,4,5,6,7,8,9,10]

result = list(filter(lambda x: x%2==0,nums))
print(result)

#print number greater than 50.
import statistics
nums = [23,89,67,34,56,43,90,12]

result = list(filter(lambda x:x>50, nums))
print(result)
print("median: ",statistics.median(nums))
print("mean: ",statistics.mean(nums))


