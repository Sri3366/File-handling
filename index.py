#creating a file
f=open('sample.txt','w')
f.writelines(["Best friend names and their behaviour:\n",
              'Gowtham:Movie lover and funniest person\n',
              'satish:Funniest and energetic person\n',
              'karthik:Enjoyable person says yes for everything\n',
              'shankar:handsome,caring and tricking\n',
              'Dinesh:Daring and chill guy\n'])
f.close()
print(f.closed)

#Reading the file
f=open('sample.txt','r')
op=f.read()
print(op)

#updating the file
with open('sample.txt','a') as f:
    f.write("My hobbies are playng volleyball and listening music")
f.close()

with open('sample.txt','r') as g:
    print(g.read())
    print(g.closed)
    g.close()
    print(g.closed)


