# # Open - To open a file
# # Note: I removed the extra double quotes inside the string
# p = open(r"C:\Users\manis\Pictures\1000_F_1635191205_QNpEKZuoyEt0I7vSSQzBg7sCXHvYQ2iW.jpg")
# print(p.read())
# # p.close() # Always close your files!

#Project 1- File handling 
from pathlib import Path
import os

def showallfile ():
    path=Path.cwd()
    items=list(path.rglob('*'))
    #or items=list(path.rglob('*')) \\or// list(path.rglob('*.csv'))
    for i ,items in enumerate(items):
        print(f"{i+1} : {items.name}")
    
    

# print(showallfile())
    
def createfile():
    showallfile()
    
    new=input("Enter file name :- ")
    try :
        open(f"{new}","w")
    except Exception as err:
        print(f"There an error occred as {err}")

    
        

    

def readfile():
    read=input("Enter file name that you wanna read:- ")
    try:
        p=open(read)
        print(p.read())

    except Exception as err:
        print(f"got an error as {err}")
              

def updatefile():
    showallfile()

    try:
        edit=input("Enter the file name you want to update :- ")
        p=Path(edit)
        if p.exists() and p.is_file():
            print("Enter 1 for change the file name :- ") 
            print("Enter 2 for overwrite the file :- ")
            print("Enter 3 for appending inthe file :- ")
            res=int(input("enter your desired ip:- "))
            if res ==1:
                name2=input("tell new name :- ")
                p2=Path(name2)
                p.rename(p2)
                
            elif res==2 :
                with open(p,'w') as fs:
                    data =input("Enter data wanna write it will overwrite the data in this file :- ")
                    fs.write(data)


            elif res== 3:
                with open (p,'a') as fs:
                    data=input("Enter data wanna appent in the file :- ")
                    fs.write(data)

            else :
                print("Invalid input")
    except Exception as err:
        print(f"an error occured as {err}")



def deletefile():
    showallfile()

    dl=input("Enter file name wanna delete :- ")
    p=Path(dl)
    if p.exists() and p.is_file():
         os.remove(dl)



print("enter 1 to create a file ")
print("enter 2 to read a file ")
print("enter 3 to update a file ")
print("enter 4 to Delete a file ")

check=int(input("Enter your input :-- "))

if check ==1:
    createfile()

elif check ==2:
    readfile()

elif check==3:
    updatefile()

elif check == 4:
    deletefile()

else :
    print ("Invalid Input")
