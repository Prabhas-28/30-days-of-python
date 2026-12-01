marks=[24.5,76.9,94.6,99.9]
print(marks)
print(type(marks))
print(marks[0])
print(marks[1])


student=["prabhas",20,"bengaluru"]
print(student)
student[0]="rahul"     # lists are mutable
print(student)

#list slicing

marks=[25,78,56,98,97]
print(marks[1:4])
print(marks[0:])
print(marks[:-1])
print(marks[-2:1])

#list methods
numbers=[10,20,30]
(numbers.sort())
print(numbers)
(numbers.sort(reverse=True))
print(numbers)
(numbers.reverse())
print(numbers)
(numbers.append(40))
print(numbers)
(numbers.insert(2,15))
print(numbers)


#tuples (immutable)

tup=(2,3,4,1)
print(type(tup))
print(tup[0])
print(tup[3])


#practice

#wap to ask the user to enter names of their 3 favorite movies & store them in a list
A=input("first movie=")
B=input("second movie=")
C=input("third movie=")
movies=[A,B,C]
print(movies)


#copy method
list1=[1,2,1]
list2=[3,6,3]
copy_list1=list1.copy()
copy_list1.reverse()

if(copy_list1==list1):
    print("palindrome")

else:
    print("not palindrome")