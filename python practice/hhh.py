# # my_lst=[1,2,3,4,5,6,7,8,9,10]
# # # my_lst=[]
# # # for i in range(1 ,11):
# # #     my_lst[i]=i+1
# # # print(my_lst)
# # for count in range (len(my_lst)):
# #     print(my_lst[count])

# # my_lst = []
# # s=0
# # for i in range(1, 11):
# #     i+=1
# #     s+=i

# #     my_lst.append(i)
# #     # s+=1

# # print(my_lst)
# # print(s)

# a=10
# b=20
# c=a
# a=b
# b=c
# print(a)
# print(b)
# lst=[1,2,3,4]
# lst[0],lst[3]=lst[3],lst[0]
# lst[1],lst[2]=lst[2],lst[1]
# print(lst)

beatles=[]
# band="john lennon","paul","george"

beatles.append("john ")
beatles.append("paul ")
beatles.append("george")
print(beatles)
name=input("enter a name :")
beatles.append(name)
print(beatles)
del beatles[3]
print(beatles)

beatles.insert(0,"mohit")
print(beatles)

