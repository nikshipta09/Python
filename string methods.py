Python 3.14.2 (tags/v3.14.2:df79316, Dec  5 2025, 17:18:21) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#string methods
#length
a = "Data structure"
len(a)
14
a = " Scientific "
len(a)
12
a = ""
len(a)
0
a = "  "
len(a)
2

#count
a = "Johnny johnny yes papa"
a.count("n")
4
a.count("y")
3
a.count("Johnny")
1

b = "johnny johnny yes papa"
b.count("johnny")
2
b.count("p")
2

#find
a = "My name is Nikshipta"
a[5]
'm'
a.find("n")
3
a.find("i")
8
a.find("b")
-1
a.find("a")
4

#escape sequences
a = "employeeid\nemployeename\tphoneno\nmailid"
print(a)
employeeid
employeename	phoneno
mailid
b = "001\nNikshipta\t9745928475\nnikki@gmail.com"
print(b)
001
Nikshipta	9745928475
nikki@gmail.com

#replace
a = "Working man"
a.replace("man","women")
'Working women'
a
'Working man'
b = a.replace("man","woman")
b
'Working woman'

c = "Singing"
b = c.replace("n","g")
b
'Siggigg'
b.replace("g","d")
'Siddidd'

#upper
a = "nikshipta"
a.upper()
'NIKSHIPTA'
b = "Naga Nikshipta"
b.upper()
'NAGA NIKSHIPTA'

#lower
a = "SCIENCE"
a.lower()
'science'
b = "Binding Game"
b.lower()
'binding game'

#capitalize
a = "dark secret"
a.capitalize()
'Dark secret'

#title
a = "my life is a wonderful journey"
a.title()
'My Life Is A Wonderful Journey'
b = "this is called science"
b.title()
'This Is Called Science'

a = "digital number"
a.isupper()
False
a.islower()
True
a.isdigit()
False
a.isalpha()
False
a = 56568
a.isdigit()
Traceback (most recent call last):
  File "<pyshell#76>", line 1, in <module>
    a.isdigit()
AttributeError: 'int' object has no attribute 'isdigit'
a="987495"
a.isdigit()
True
a="nikki2005"
a.isalpha()
False
a.isalnum()
True
b="nikki_123"
b.isalnum()
False

a = "student of year"
a.startswith("a")
False
a.startwith("s")
Traceback (most recent call last):
  File "<pyshell#87>", line 1, in <module>
    a.startwith("s")
AttributeError: 'str' object has no attribute 'startwith'. Did you mean: 'startswith'?
>>> a.startswith("s")
True
>>> a.startswith("S")
False
>>> a.endswith("r")
True
>>> a.endswith("t")
False
>>> 
>>> #strip
>>> a = "   non sense    "
>>> a.strip()
'non sense'
>>> a.rstrip()
'   non sense'
>>> a.lstrip()
'non sense    '
>>> 
>>> #split
>>> a = "My skills include python html css"
>>> a.split()
['My', 'skills', 'include', 'python', 'html', 'css']
>>> a = "Kindly handle with care"
>>> a.split()
['Kindly', 'handle', 'with', 'care']
>>> 
>>> #join
>>> a = "name","place","animal"
>>> "".join(a)
'nameplaceanimal'
>>> " ".join(a)
'name place animal'
>>> "k".join(a)
'namekplacekanimal'
