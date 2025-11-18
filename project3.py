record=[]
while True:

  print("Welcome to the Data Analyzer and Trasformer Program")
  print()

  print("Main Menu :")
  print("1. Input Data")
  print("2. Display Data Summary(Bulit-in-Function)")
  print("3. Calculate Factorial(Recursion)")
  print("4. Filter Data by Threshold(Lambda Function)")
  print("5. Sort data")
  print("6. Display dataset statistics(Return Multiple values)")
  print("7. Exit program")
  print()

  choice=int(input("Please Enter Your Choice :"))
  print()
  newlist=[int(a) for a in record]

  if choice==1:
    record=input("Enter Data for 1-D Array(Seprated-by-space):").split()
    print(record)
    print(type(record))
    print()

    print("Data has been stored successfully!")

  elif choice==2:
    print("Data Summary :")
    print()
    

    print("Total Elements :",len(record))
    print("Minimum Value :",min(record))
    print("Maximum Value :",max(record))
    print("Sum of the ALL Value :",sum(newlist))
    print("Average Value :",sum(newlist)/len(record))

  elif choice==3:
    def factorial(i):
      if i<1:
        return print("The Number is not Valid.")
      if i==1:
        return 1
      return i*factorial(i-1)
    number=int(input("Enter a Number to Calulate it's Factorial :"))
    print()
    ans=factorial(number)
    print(ans)

  elif choice==4:
    value=input("Enter a Threshold value to filter out data above this value : ")
    newrecord=list(filter(lambda x:x>=value,record))
    print(newrecord)

  elif choice==5:
     
     print("Choose Sorting option")
     print("1.Ascending Order")
     print("2.Descending Order")
     print()

     option=int(input("Enter a Choice :"))

     if option==1:
       record.sort()
       print("Sorted in Ascending Order")
       print(record)

     elif option==2:
       record.sort(reverse=True)
       print("Sorted in Descending Order")
       print(record)

     else:
       print("Choice is Incorrect")

  elif choice==6:
    print("Data Statistics :")
    print()

    print("-Minimum Value :",min(record))
    print("-Maximum Value :",max(record))
    print("-Sum of the ALL Value :",sum(newlist))
    print("-Average Value :",sum(newlist)/len(record))

  elif choice==7:
    print("Thank you for using the Data Analyzer and Transformer Program.Goodbye! ")
    break

  else:
    print("Choice is Incorrect!")
  




        


      


    







