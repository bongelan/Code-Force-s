n = input()
dic={}
for i in n:
    if i.isalpha():
        dic[i]=1
print(len(dic))
