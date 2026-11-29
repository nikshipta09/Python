Python 3.14.2 (tags/v3.14.2:df79316, Dec  5 2025, 17:18:21) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#negative indexing
a = "My world is fun"
a[-12]+a[-11]+a[-10]+a[-9]+a[-8]
'world'
a[-3]+a[-2]+a[-1]
'fun'
a[-7]
' '
a[-6]+a[-5]
'is'

b = "World is full of adventure"
b[-17]+a[-16]+a[-15]+a[-14]
Traceback (most recent call last):
  File "<pyshell#8>", line 1, in <module>
    b[-17]+a[-16]+a[-15]+a[-14]
IndexError: string index out of range
b[-17]+b[-16]+b[-15]+b[-14]
'full'
b[-26]+b[-25]+b[-24]+b[-23]+b[-22]
'World'
b[-9]+b[-8]+b[-7]+b[-6]+b[-5]+b[-4]+b[-3]+b[-2]+b[-1]
'adventure'
b[-12]+b[-11]
'of'

#positive slicing
a = "The president of india"
a[4:15]
'president o'
a[:5]
'The p'
a[16:]
' india'

b = "entertainment"
b[0:4]
'ente'
b[5:]
'tainment'
b[9:13]
'ment'

c = "Vijayawada is emotion"
c[15:22]
'motion'
c[0:6]
'Vijaya'
c[11:15]
'is e'

#negative slicing
a = "Singing competition"
a[-19:-12]
'Singing'
a[-4:]
'tion'
a[-19:-155]
''
a[-19:-15]
'Sing'

b = "Entreprenuer"
b[-12:-7]
'Entre'
b[-7:]
'prenuer'
b[:-3]
'Entrepren'

c = "I am in python class"
c[-12:-6]
'python'
c[-15:-13]
'in'
c[-5:]
'class'

#positive striding
a = "Dancing
SyntaxError: unterminated string literal (detected at line 1)
a = "Thinking"
a[::]
'Thinking'
>>> a[::1]
'Thinking'
>>> a[::2]
'Tikn'
>>> a[0:5:2]
'Tik'
>>> 
>>> b = "Working hard is important"
>>> b[8:16:3]
'hds'
>>> b[16:24:2]
'ipra'
>>> b[0:12:2]
'Wrighr'
>>> 
>>> #negative striding
>>> a = "Artificial Intelligence
SyntaxError: unterminated string literal (detected at line 1)
>>> a = "Artificial Intelligence"
>>> a[::-2]
'englen acftA'
>>> a[-1:-13:-3]
'eelt'
>>> a[-12:-24:-2]
'Iliiir'
>>> 
>>> b = "Teacher teaches the lesson"
>>> b[::-4]
'neheeee'
>>> b[-1:-11:-3]
'ns t'
>>> b[-12:-19:-2]
'shat'
>>> b[::-2]
'nse h ece ece'
