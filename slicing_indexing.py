Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#indexing
a="abhishek jajimoggala"
a[0]
'a'
a[9]
'j'
a[15]
'g'
a[17]
'a'
a[7]
'k'
a[2]+a[4]
'hs'
b="Codegnan is a best institution in vijayawada"
b[9]+b[11]
'i '
b[0]+b[1]+b[2]+b[3]+b[4]+b[5]+b[6]+b[7]+b[8]+b[9]
'Codegnan i'
b[20]+b[21]+b[22]+b[23]+b[24]+b[25]+b[26]+b[27]+b[28]+b[29]+b[30]+b[31]
'nstitution i'
b[19]+b[20]+b[21]+b[22]+b[23]+b[24]+b[25]+b[26]+b[27]+b[28]+b[29]+b[30]
'institution '
b[8]+b[9]
' i'
b[9]+b[10]
'is'
b[14]+b[15]+b[16]+b[17]
'best'
b[34]+b[35]+b[36]+b[37]+b[38]+b[39]+b[40]+b[41]+b[42]+b[43]
'vijayawada'
b[-34]+b[-35]+b[-36]+b[-37]+b[-38]+b[-39]+b[-40]+b[-41]+b[-42]+b[-43]
'si nangedo'
b[-43]+b[-42]+b[-40]
'odg'
#slicing
#It is divided into small pieces is called Slicing.Indexing is time taken process
>>> a="codegnan it solution"
>>> a[0:8]
'codegnan'
>>> a[12:]
'solution'
>>> a[-2:-8]
''
>>> a[-2:]
'on'
>>> a[:-4]
'codegnan it solu'
>>> a[10]
't'
>>> a[4:10]
'gnan i'
>>> a[-4:]
'tion'
>>> a[-24:]
'codegnan it solution'
