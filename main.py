print("Te pedire que ingreses algnundatos u opciones despues de teclear presiona ENTER para continuar")
num_1=float(input("Escoge un numero : "))
num_2=float(input("Escoge un segundo numero : "))
def suma():
   return num_1+num_2
def resta():
   return num_1-num_2
def multi():
   return num_1*num_2
def divide():
   return num_1/num_2
def modulo():
   return num_1%num_2
while True:
    menu=int(input("\n\t MENU \n Selecciona que operación deseas realizar \n Suma = 1 \n Resta = 2 \n Multiplicación = 3\n Division = 4 \n Modulo = 5 \n Suma de 3 numeros = 6 \n Operaciones con mas numeros = 7 \n Salir = 0 \n Opción-->"))
    if menu==1:
      print("Resultado : ",num_1," + ",num_2," = ",suma())
      input("presiona ENTER para continuar ")
    elif menu==2:
      print("Resultado : ",num_1," - ",num_2," = ",resta())
      input("presiona ENTER para continuar ")
    elif menu==3:
      print("Resultado : ",num_1," * ",num_2," = ",multi())
      input("presiona ENTER para continuar ")
    elif menu==4:
      print("Resultado : ",num_1," / ",num_2," = ",divide())
      input("presiona ENTER para continuar ")
    elif menu==5:
      print("Resultado : ",num_1," % ",num_2," = ",modulo())
      input("presiona ENTER para continuar ")
    elif menu==6:
      num_3=float(input("Necesito que ingreses un tercer numero para la suma : "))
      suma_2=num_1+num_2+num_3
      print("Resultado : ",num_1," + ",num_2," + ",num_3," = ",suma_2)
      input("presiona ENTER para continuar ")
    elif menu==7:
      total=0
      while True:
        oper=str(input("Recuerda que ya ingresaste 2 numeros\n¿Qué operacion quieres para los primeros 2 numeros? + , / , - , * , % ->  "))
        if oper=='+':
            print(num_1," + ",num_2," = ",suma())
            total=suma()
            break
        elif oper=='-':
            print(num_1," - ",num_2," = ",resta())
            total=resta()
            break
        elif oper=='*':
            print(num_1," * ",num_2," = ",multi())
            total=multi()
            break
        elif oper=='/':
            print(num_1," / ",num_2," = ",divide())
            total=divide()
            break
        elif oper=='%':
            total=modulo()
            print(num_1," % ",num_2," = ",modulo())
            break
        else:
            print("No reconozco es opción ")
      res=total
      while True:
         oper=str(input("¿Qué operacion quieres hacer? + , - , / , % , * ->  "))
         num_1=float(input("¿Elige un numero? "))
         sele=str(input("Si quieres acabar presiona [S] o [s]  ,\n O quieres agregar mas numeros y operaciones [N] o [n] :  "))
         if sele=='S'or sele=='s':
            if oper=='+':
               res=total+num_1
               print(total, " + ", num_1, " = ",res)
               total=res
               break
            elif oper=='-':
               res=total-num_1
               print(total," - ",num_1," = ",res)
               total=res
               break
            elif oper=='*':
               res=total*num_1
               print(total," * ",num_1," = ",res)
               total=res
               break
            elif oper=='/':
               res=total/num_1
               print(total," / ",num_1," = ",res)
               total=res
               break
            elif oper=='%':
               res=total%num_1
               print(total," % ",num_1," = ",res)
               total=res
               break
            else:
               print("no entendi la operacion, vuelve a intentarlo")
         elif sele=='N' or sele=='n':
            if oper=='+':
               res=total+num_1
               print(total, " + ", num_1, " = ",res)
               total=res
            elif oper=='-':
               res=total-num_1
               print(total," - ",num_1," = ",res)
               total=res
            elif oper=='*':
               res=total*num_1
               print(total," * ",num_1," = ",res)
               total=res
            elif oper=='/':
               res=total/num_1
               print(total," / ",num_1," = ",res)
               total=res
            elif oper=='%':
               res=total%num_1
               print(total," % ",num_1," = ",res)
               total=res
            else:
               print("no entendi la operacion")
         else:
            print("No reconozco lo que ingresaste intentalo otra vez ")
    elif menu==0:
      break
        
    else:
      print("No reconozco esa opcion de menu ")
