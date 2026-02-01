Python 3.13.12 (tags/v3.13.12:1cbe481, Feb  3 2026, 18:22:25) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> num = 69;
>>> print(num);
69
>>> print(type(num));
<class 'int'>
>>> name = "Nurul";
>>> print(name);
Nurul
>>> print(type(name));
<class 'str'>
>>> numFloat = 69.699;
>>> print(numFloat);
69.699
>>> print(type(numFloat));
<class 'float'>
>>> data = {1 ,2 ,3 4 ,7 9, 4 ,2 ,1,1}print(numFloat);
SyntaxError: invalid syntax. Perhaps you forgot a comma?
>>> data = {1 ,2 ,3 4 ,7 9, 4 ,2 ,1,1};
SyntaxError: invalid syntax. Perhaps you forgot a comma?
>>> data = {1 ,2 ,3 , 4 ,7 9, 4 ,2 ,1,1};
SyntaxError: invalid syntax. Perhaps you forgot a comma?
>>> data = {1 ,2 ,3 , 4 ,7 ,9, 4 ,2 ,1,1};
>>> print(data)
{1, 2, 3, 4, 7, 9}
>>> print(type(data))
<class 'set'>
>>> data = (1 ,2 ,3 , 4 ,7 ,9, 4 ,2 ,1,1);
>>> print(type(data));
<class 'tuple'>
>>> print(data)
(1, 2, 3, 4, 7, 9, 4, 2, 1, 1)
>>> data = [1 ,2 ,3 , 4 ,7 ,9, 4 ,2 ,1,1];
>>> print(data)
[1, 2, 3, 4, 7, 9, 4, 2, 1, 1]
>>> print(type(data));
<class 'list'>
>>> 
>>> user = {"name" : "Nurul ,}
...         
SyntaxError: unterminated string literal (detected at line 1)
>>> user = {"name" : "Nurul" , id : 49}
...         
>>> print(user)
...         
{'name': 'Nurul', <built-in function id>: 49}
>>> print(type(user));
...         
<class 'dict'>
