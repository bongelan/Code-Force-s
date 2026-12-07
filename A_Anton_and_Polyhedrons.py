n = int(input())

dic ={'Cube':6,'Tetrahedron':4 ,'Icosahedron':20,'Dodecahedron':12 ,'Octahedron':8}
l=[]
for i in range(n):
    s= input()
    l.append(dic[s])
print(sum(l))



    
    
