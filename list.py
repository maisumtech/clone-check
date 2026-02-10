# mylist=[]
# print(mylist)
# print(type(mylist))
# mylist1=[10,20,30]
# print(mylist1)

# mylist3=["cars","can be","run"]
# print(mylist3)
# print(mylist3[2])

# mylist4=[1,2,"cars",4,5,"toys","cat"]
# print(mylist4)
# print(len(mylist4))


# mylist5=[["a","b","c","d"],
#          ["abbas ali","zaffar","babar","ahmad"]]
# print(mylist5[1][2])


# print(mylist4[-2])



# mystring=input("Enter Element with space seperated")
# lst=mystring.split()
# print("list of input data",lst)


n=int(input("Enter size of list"))
lst=list(map(int,
             input("enter integer"
               "the element")
               .strip().split()))[:n]
print("list of input data",lst)