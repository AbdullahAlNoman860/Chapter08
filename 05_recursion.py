'''
!0(factorial)=1
1!(factorial)=1
2!(factorial)=2x1
3!(factorial)=3x2x1
4!(factorial)=4x3x2x1
5!(factorial)=5x4x3x2x1
factorial(n)=n x n-1 x.......3x2x1

factorial(n)=n*factorial(n-1)
'''


# # উদাহরণ ১: শুধু প্রিন্ট করা (এখানে কোনো রিটার্ন নেই)
# def juice_maker_print(fruit):
#     result = fruit + "juice"
#     print(result) # স্ক্রিনে দেখাবে, কিন্তু মানটি হারিয়ে যাবে
    
# glass1 = juice_maker_print("komola ")# স্ক্রিনে দেখাবে:komola juice
# print(glass1) # আউটপুট আসবে: None (কারণ ভেতরে কিছু জমা হয়নি)


# # উদাহরণ ২: রিটার্ন করা
# def juice_maker_return(fruit):
#     result = fruit + "juice"
#     return result # মানটি ফাংশনের বাইরে পাঠিয়ে দেবে

# glass2 = juice_maker_return("mango ")# স্ক্রিনে সরাসরি কিছু দেখাবে না, কিন্তু glass2 এর ভেতর মানটি জমা হবে
# print(glass2) # আউটপুট আসবে: mango juice (কারণ মানটি সংরক্ষিত ছিল)



#উদাহরণ 3: 

def factorial(n):
    if (n==1 or n==0):
        return 1
    return n * factorial(n-1)

n=int(input("enter a number: "))
print(f"the factorial of this number is:{factorial(n)}")
