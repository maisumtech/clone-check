mydict = {"a":"apple","b":"banana","c":"cat"}
print("before updation",mydict)
key= "a"
if key in mydict.keys():
    mydict.update({"a":"ahmed"})
else:
    print("key dosent exist")

print("after updation",mydict)