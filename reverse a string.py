#input a word or sentence
string=input("Please input a word or sentence:")

string2=('')

#loop  for printing in reverse
for i in string:
    string2=i+string2
    
print("\n The original word or sentnce",  string)
print("\n The flipped word or sentnce", string2)