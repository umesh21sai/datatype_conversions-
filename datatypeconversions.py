Python 3.14.4 (tags/v3.14.4:23116f9, Apr  7 2026, 14:10:54) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#int()
int(9)
9
int(9.0)
9
int('welcome')
Traceback (most recent call last):
  File "<pyshell#3>", line 1, in <module>
    int('welcome')
ValueError: invalid literal for int() with base 10: 'welcome'
int(7j)
Traceback (most recent call last):
  File "<pyshell#4>", line 1, in <module>
    int(7j)
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'complex'
int(true)
Traceback (most recent call last):
  File "<pyshell#5>", line 1, in <module>
    int(true)
NameError: name 'true' is not defined. Did you mean: 'True'?
int(True)
1
int(False)
0
#float()
float(7)
7.0
flaot(9.0)
Traceback (most recent call last):
  File "<pyshell#10>", line 1, in <module>
    flaot(9.0)
NameError: name 'flaot' is not defined. Did you mean: 'float'?
float('welcome')
Traceback (most recent call last):
  File "<pyshell#11>", line 1, in <module>
    float('welcome')
ValueError: could not convert string to float: 'welcome'
float(True)
1.0
float(False)
0.0
#str()
str(8)
'8'
str(8.8)
'8.8'
str("go_world)
    
SyntaxError: unterminated string literal (detected at line 1)
str('go_world")
    
SyntaxError: unterminated string literal (detected at line 1)
str("go_world")
    
'go_world'
str('door')
    
'door'
str(True)
    
'True'
str(False)
    
'False'
#complex
    
complex(9)
    
(9+0j)
complex(9.0)
    
(9+0j)
complex('welcome')
    
Traceback (most recent call last):
  File "<pyshell#26>", line 1, in <module>
    complex('welcome')
ValueError: complex() arg is a malformed string
complex(8j+9)
    
(9+8j)
complex(9j)
...     
9j
>>> complex(True)
...     
(1+0j)
>>> complex(False)
...     
0j
>>> #float
...     
>>> float(6j)
...     
Traceback (most recent call last):
  File "<pyshell#32>", line 1, in <module>
    float(6j)
TypeError: float() argument must be a string or a real number, not 'complex'
>>> #bool
...     
>>> bool(9)
...     
True
>>> bool(9.0)
...     
True
>>> bool('solo')
...     
True
>>> bool(8j)
...     
True
>>> bool(true)
...     
Traceback (most recent call last):
  File "<pyshell#39>", line 1, in <module>
    bool(true)
NameError: name 'true' is not defined. Did you mean: 'True'?
>>> bool(True)
...     
True
>>> bool(False)
...     
False
