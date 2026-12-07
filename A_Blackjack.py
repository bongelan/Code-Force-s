n = int(input())
dic={"1":4,"2":4,"3":4,"4":4,"5":4,"6":4,'7':4,"8":4,"9":4,"10":15,"11":4}
m = str(n-10)
if m not in dic:
    print(0)
else:

    print(dic[m])