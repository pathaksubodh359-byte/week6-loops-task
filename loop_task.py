'''
Qn1


for i in range(1,6):
    if i%2==0:
        print(f"Number{i} is even")
    else:
        print(f"Number{i} is odd")'''

'''
Qn2

list=[10,20,30,40]
total=0
for i in list:
    total+=i
    print(f'Added{i}. Running total is{total}')
print(f"\ntotal sum:{total}")'''

'''
Qn3
std_names=['ram','hari','sita']

header="email greatings generated"
for i in std_names:
    print(f'\t{header}\nHi {i}, your course approval is ready')'''

'''
Qn4

page_count=[45,30,50,40]

header='---Book chapter Summary---'

for i in range(len(page_count)):
    print(f'\t{header}\n\tChapter{i+1}has{page_count[i]}pages.')'''

'''
Qn5

list=[4,5,3,2]
product=1
for i in list:
    product*=i
    print(product)
   '''

'''
Qn6

num=11
for i in range(1,11):
    print(f'{num} x {i} = {num*i}')'''

'''
Qn7

list=[3,2,1,4,5]
for i in reversed(list):
    print(i)'''

'''
Qn8

num1=[1,2,3,4,5]
num2=[3,4,5,6,7]
common_elemt=[]
for i in num1:
    for j in num2:
        if i==j:
            common_elemt.append(j)
        
print(common_elemt) '''   

'''
QN9

lst=[1,2,3,4]
for i in lst:
    if i==2 or i==3:
        continue
    print(i)    '''

'''
Qn10

vowels=['a','e','i','o','u']
strg=input("enter any sting")
new_str=strg
for i in vowels:
        new_str= new_str.replace(i,"")
print(new_str)    '''

'''
Qn11

sentence='Loops are Fun'

vowels='aeiou'
vowel_count=0
consonant_count=0

for i in sentence.lower():
    if i.isalpha():
        if i in vowels:
            vowel_count+=1
        else:
            consonant_count+=1

print(f'vowels:{vowel_count}')
print(f'consonants:{consonant_count}')
'''

'''
Qn12

lst=[1,2,3,4,5]

odd=[]
even=[]

for i in lst:
    if i%2==0:
        even.append(i)
    else:
        odd.append(i)

print(f'even:{even}')
print(f'odd:{odd}')
'''

'''
Qn13

num=7
count=0

for i in range(1,num+1):
    if num%i==0:
        count+=1

if count==2:
    print('prime number')
else:
    print('not prime number')
'''

'''
Qn14

lst=[1,2,3,4,"a","b"]

int_list=[]
str_list=[]

for i in lst:
    if type(i)==int:
        int_list.append(i)
    else:
        str_list.append(i)

print(int_list)
print(str_list)
'''

'''
Qn15

strg='python123'

digit=0
letter=0

for i in strg:
    if i.isdigit():
        digit+=1
    elif i.isalpha():
        letter+=1

print(f'digits:{digit}')
print(f'letters:{letter}')
'''

'''
Qn16

username=input("enter username:")
password=input("enter password:")

if username=="admin" and password=="1234":
    print("valid user")
else:
    print("invalid user")
'''

'''
Qn17

num=8

if num%2==0:
    print("even")
else:
    print("odd")
'''

'''
Qn18

num=5
fact=1

for i in range(1,num+1):
    fact*=i

print(fact)
'''

'''
Qn19

for i in range(1,9):
    for j in range(1,11):
        print(f'{i} x {j} = {i*j}')
    print()
'''

'''
Qn20

lst=[1,2,3,4]

for i in lst:
    if i==3 or i==4:
        continue
    print(i)
'''

'''
Qn21

total=0

for i in range(1,11):
    if i%2!=0:
        total+=i

print(total)
'''

'''
Qn22

total=0

for i in range(1,11):
    if i%2==0:
        total+=i

print(total)
'''

'''
Qn23

strg='python programming'
count=0

for i in strg:
    if i==" ":
        count+=1

print(count)
'''

'''
Qn24

lst=[1,2,3,4]

new_list=[]

for i in lst:
    new_list.append(i**3)

print(new_list)
'''

'''
Qn25

a="programming"

reverse=""

for i in a:
    reverse=i+reverse

print(reverse)
'''

'''
Qn26

for i in range(50):
    if i==8:
        break
    print(i)
'''

'''
Qn27

strg="python"

for i in strg:
    print(i)
'''

'''
Qn28

a=["ram","shyam",1,2]

for i in a:
    if type(i)==str:
        print(f'Hello!{i}')
'''

'''
Qn29

a=["ram","shyam",1,2]

new_list=[]

for i in a:
    new_list.append(f'Dr.{i}')

print(new_list)
'''

'''
Qn30

lst=[1,2,3,4]

new_list=[]

for i in lst:
    new_list.append(i*i)

print(new_list)
'''

'''
Qn31

lst1=[111,32,-9,-45,-17,9,85,-10]

new_list=[]

for i in lst1:
    if i>0:
        new_list.append(i)

print(new_list)
'''

'''
Qn32

lst=[0,1,2,3,4,5,6]

for i in lst:
    if i==3 or i==6:
        continue
    print(i)
'''

'''
Qn33

lst=[1,2,'a','b',2.5]

type_list=[]

for i in lst:
    type_list.append(type(i))

print(type_list)
'''

'''
Qn34

for i in range(5):
    print(i)
else:
    print("Done")
'''

'''
Qn35

for i in range(105,6,-7):
    print(i,end=' ')
'''

'''
Qn36

bad_chars=[';',':','!',"*"]

string="py;th* o:n ! ;py * t*h:o !n"

new_str=""

for i in string:
    if i not in bad_chars and i!=" ":
        new_str+=i

print(new_str)
'''

'''
Qn37

lst=[1,2,3,4,5,6,7,8]

even=0
odd=0

for i in lst:
    if i%2==0:
        even+=1
    else:
        odd+=1

print(f'even numbers:{even}')
print(f'odd numbers:{odd}')
'''

'''
Qn38

total=0

for i in range(3,100):
    if i%3==0 or i%5==0:
        total+=i

print(total)
'''

'''
Qn39

even_sum=0
odd_sum=0

for i in range(1,101):
    if i%2==0:
        even_sum+=i
    else:
        odd_sum+=i

print(f'even sum:{even_sum}')
print(f'odd sum:{odd_sum}')
'''

'''
40

list1=[10,20,10,30,10,40,50]
target=10
target_count=0
for i in list1:
    if i==target:
        target_count+=1
print(target_count)'''