import re
#Regex Functions
#findall
txt = 'The Rain in Spain'
x = re.findall('ai',txt)
print('Findall: ',x)
x = re.search('\s',txt)
print('First White Space Char. Location: ',x.start())
x = re.split('\s',txt,1) # 1 to split at first occurence
print('Split at 1st occurence: ',x)
x = re.sub('\s','9',txt,2)
print('Replace Space With 9: ',x)
x = re.search('ai',txt)
print('First Match: ',x)
x = re.search(r"\bS\w+",txt)
print('First Match Words That Start with an S',x.span())
