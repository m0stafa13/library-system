while True:

   frist_ask=int(input('''Choose the language of the book\n
For English language click (1) 
For Arabic click           (2)
For French click           (3)
For Spanish click          (4)
For Chinese click          (5)
For German click           (6)
For exit click             (7)
'''))

   if frist_ask==1:
    
    import mysql.connector as MYSQL
    conn=MYSQL.connect(
    host='localhost',
    user='root',
    password='root',
    database='english' )
   
    cursor=conn.cursor()
    cursor.execute('CREATE DATABASE IF NOT EXISTS english ')
    cursor.execute('CREATE TABLE IF NOT EXISTS Scientific (id INT PRIMARY KEY AUTO_INCREMENT,Scientific_book VARCHAR(50),Author_Scientific_book VARCHAR(50),Number_of_page INT)')
    cursor.execute('CREATE TABLE IF NOT EXISTS Historical (id INT PRIMARY KEY AUTO_INCREMENT,Historical_book VARCHAR(50),Author_Historical_book VARCHAR(50),Number_of_page INT)')
    cursor.execute('CREATE TABLE IF NOT EXISTS philosophical (id INT PRIMARY KEY AUTO_INCREMENT, Philosophical_book VARCHAR(50),Author_Philosophical_book VARCHAR(50),Number_of_page INT)')
    cursor.execute('CREATE TABLE IF NOT EXISTS political (id INT PRIMARY KEY AUTO_INCREMENT,Political VARCHAR(50),Author_Political_book VARCHAR(50),Number_of_page INT)')
    cursor.execute('CREATE TABLE IF NOT EXISTS cook (id INT PRIMARY KEY AUTO_INCREMENT,Cook_book VARCHAR(50),Author_Cook_book VARCHAR(50),Number_of_page INT)')
    cursor.execute('CREATE TABLE IF NOT EXISTS arts (id INT PRIMARY KEY AUTO_INCREMENT,Arts_book VARCHAR(50),Author_Arts_book VARCHAR(50),Number_of_page INT)')




    while True:
        print ("You chouse English language books.")
        ask1=int(input("If you are worker choose (1)\nIf you are user choose (2)\n"))
        if ask1==1:
           passwor=1234
           askpassword=int(input("Enter your password\n"))
           if askpassword == passwor:
                     book=int (input('''Which section do you want?\n
                       Scientific books click   (1)
                       Historical books click   (2)
                       Philosophical books click(3)
                       Political books click    (4)
                       Cook books click         (5)
                       Arts books click         (6)\n
'''))
                     if book ==1:

                        ask=int(input("Enter (1) if you want add new book \nEnter (2) to view all books\nEnter (3) to remove book\n"))
                        if ask ==1:
                            name_book=input("Enter name of the book\n")
                            name_Author_book=input("Enter name of the Author\n ")
                            Number_of_page=int(input("How many pages :\n"))

                            add="INSERT INTO Scientific (Scientific_book,Author_Scientific_book,Number_of_page) VALUES (%s,%s,%s)"
                            cursor.execute(add,(name_book,name_Author_book,Number_of_page,))
                            conn.commit()
                            print ("Book added successfully!")
                            
                        elif ask==2:
                           cursor.execute("SELECT Scientific_book,Author_Scientific_book,Number_of_page FROM Scientific ")
                           Scientific=cursor.fetchall()
                           for books in Scientific :
                              print(books)
                        elif ask==3:
                             aask=input("Name of the book you want to delete \n")
                             delete="DELETE FROM Scientific WHERE Scientific_book =%s"
                             cursor.execute(delete,(aask,))
                             print(f"{aask} is deleted ..")
                             conn.commit()

                     if book ==2:


                        ask=int(input("Enter (1) if you want add new book \nEnter (2) to view all books\nEnter (3) to remove book\n"))
                        if ask ==1:
                            name_book=input("Enter name of the book\n")
                            name_Author_book=input("Enter name of the Author\n ")
                            Number_of_page=int(input("How many pages :\n"))

                            add="INSERT INTO Historical (Historical_book,Author_Historical_book,Number_of_page) VALUES (%s,%s,%s)"
                            cursor.execute(add,(name_book,name_Author_book,Number_of_page,))
                            conn.commit()
                        elif ask==2:
                           cursor.execute("SELECT Historical_book,Author_Historical_book,Number_of_page FROM historical ")
                           Historical=cursor.fetchall()
                           for books in Historical :
                              print(books)
                        elif ask==3:
                             aask=input("Name of the book you want to delete \n")
                             delete="DELETE FROM Historical WHERE Historical_book =%s"
                             cursor.execute(delete,(aask,))
                             print(f"{aask} is deleted ..")
                             conn.commit()

                     if book ==3:


                        ask=int(input("Enter (1) if you want add new book \nEnter (2) to view all books\nEnter (3) to remove book\n"))
                        if ask ==1:
                            name_book=input("Enter name of the book\n")
                            name_Author_book=input("Enter name of the Author\n ")
                            Number_of_page=int(input("How many pages :\n"))

                            add="INSERT INTO philosophical (Philosophical_book,Author_Philosophical_book,Number_of_page) VALUES (%s,%s,%s)"
                            cursor.execute(add,(name_book,name_Author_book,Number_of_page,))
                            conn.commit()
                            print ("Book added successfully!")
                        elif ask==2:
                           cursor.execute("SELECT Philosophical_book,Author_Philosophical_book,Number_of_page FROM philosophical ")
                           Philosophical=cursor.fetchall()
                           for books in Philosophical :
                              print(books)
                        elif ask==3:
                             aask=input("Name of the book you want to delete \n")
                             delete="DELETE FROM philosophical WHERE Philosophical_book =%s"
                             cursor.execute(delete,(aask,))
                             print(f"{aask} is deleted ..")
                             conn.commit()



                     if book ==4:


                        ask=int(input("Enter (1) if you want add new book \nEnter (2) to view all books\nEnter (3) to remove book\n"))
                        if ask ==1:
                            name_book=input("Enter name of the book\n")
                            name_Author_book=input("Enter name of the Author\n ")
                            Number_of_page=int(input("How many pages :\n"))

                            add="INSERT INTO political (Political,Author_Political_book,Number_of_page) VALUES (%s,%s,%s)"
                            cursor.execute(add,(name_book,name_Author_book,Number_of_page,))
                            conn.commit()
                            print ("Book added successfully!")
                        elif ask==2:
                           cursor.execute("SELECT Political,Author_Political_book,Number_of_page FROM political ")
                           political=cursor.fetchall()
                           for books in political :
                              print(books)
                        elif ask==3:
                             aask=input("Name of the book you want to delete \n")
                             delete="DELETE FROM political WHERE Political =%s"
                             cursor.execute(delete,(aask,))
                             print(f"{aask} is deleted ..")
                             conn.commit()


                     if book ==5:


                        ask=int(input("Enter (1) if you want add new book \nEnter (2) to view all books\nEnter (3) to remove book\n"))
                        if ask ==1:
                            name_book=input("Enter name of the book\n")
                            name_Author_book=input("Enter name of the Author\n ")
                            Number_of_page=int(input("How many pages :\n"))

                            add="INSERT INTO cook (Cook_book,Author_Cook_book,Number_of_page) VALUES (%s,%s,%s)"
                            cursor.execute(add,(name_book,name_Author_book,Number_of_page,))
                            conn.commit()
                            print ("Book added successfully!")
                        elif ask==2:
                           cursor.execute("SELECT Cook_book,Author_Cook_book,Number_of_page FROM cook ")
                           cook=cursor.fetchall()
                           for books in cook :
                              print(books)
                        elif ask==3:
                             aask=input("Name of the book you want to delete \n")
                             delete="DELETE FROM cook WHERE Cook_book =%s"
                             cursor.execute(delete,(aask,))
                             print(f"{aask} is deleted ..")
                             conn.commit()

                     if book ==6:

                        ask=int(input("Enter (1) if you want add new book \nEnter (2) to view all books\nEnter (3) to remove book\n"))
                        if ask ==1:
                            name_book=input("Enter name of the book\n")
                            name_Author_book=input("Enter name of the Author\n ")
                            Number_of_page=int(input("How many pages :\n"))

                            add="INSERT INTO arts (Arts_book,Author_Arts_book,Number_of_page) VALUES (%s,%s,%s)"
                            cursor.execute(add,(name_book,name_Author_book,Number_of_page,))
                            conn.commit()
                            print ("Book added successfully!")
                        elif ask==2:
                           cursor.execute("SELECT Arts_book ,Author_Arts_book,Number_of_page FROM arts ")
                           arts=cursor.fetchall()
                           for books in arts :
                              print(books)
                        elif ask==3:
                             aask=input("Name of the book you want to delete \n")
                             delete="DELETE FROM arts WHERE Arts_book =%s"
                             cursor.execute(delete,(aask,))
                             print(f"{aask} is deleted ..")
                             conn.commit()



           elif askpassword !=passwor:
               print ("The password is wrong please Try agane ...")
# 88888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888

        elif ask1==2:
            namew=input("Please enter your name :\n")
            print(f'Welcome {namew} In my library \nYou chose books in English')
            ans=int(input('To continue, press 1.\n To return, press 2\n'))
            if ans==1:
                 print ("#### First, go to Building 1 ####")
                 book=int (input('''What kind of book do you want?\n
Scientific books click   (1)
Historical books click   (2)
Philosophical books click(3)
Political books click    (4)
Cook books click         (5)
Arts books click         (6)
\n'''))
                 if book ==1:
                     print('### Go to the first floor ###,\n (where there are scientific books)')
                     Show=int(input('To view scientific books, press 1.\n To return, press 2\n'))
                     if Show ==1:
                          cursor.execute("SELECT ID,Scientific_book,Author_Scientific_book,Number_of_page FROM Scientific ")
                          Scientific=cursor.fetchall()
                          for books in Scientific :
                              print(books) 
                          
                                                 
                     elif Show ==2:
                         break
                     else:
                         print('Try again !! ')


                 if book ==2:
                     print('### Go to the second floor ###,\n (where there are Historical books)')
                     Show=int(input('To view Historical books, press 1.\n To return, press 2\n'))
                     if Show ==1:
                          cursor.execute("SELECT Historical_book,Author_Historical_book,Number_of_page FROM historical ")
                          Historical=cursor.fetchall()
                          for books in Historical :
                              print(books)                          
                     elif Show ==2:
                         break
                     else:
                         print('Try again !! ')

                 if book ==3:
                     print('### Go to the third floor ###,\n (where there are Philosophical books)')
                     Show=int(input('To view Philosophical books, press 1.\n To return, press 2\n'))
                     if Show ==1:
                           cursor.execute("SELECT Philosophical_book,Author_Philosophical_book,Number_of_page FROM philosophical ")
                           Philosophical=cursor.fetchall()
                           for books in Philosophical :
                              print(books)                          
                     elif Show ==2:
                         break
                     else:
                         print('Try again !! ')

                 if book ==4:
                     print('### Go to the Fourth floor ###,\n (where there are Political books)')
                     Show=int(input('To view Political books, press 1.\n To return, press 2\n'))
                     if Show ==1:
                           cursor.execute("SELECT Political,Author_Political_book,Number_of_page FROM political ")
                           political=cursor.fetchall()
                           for books in political :
                              print(books)                          
                     elif Show ==2:
                         break
                     else:
                         print('Try again !! ')

                 if book ==5:
                     print('### Go to the Fifth floor ###,\n (where there are Cook books)')
                     Show=int(input('To view Cook books, press 1.\n To return, press 2\n'))
                     if Show ==1:
                           cursor.execute("SELECT Cook_book,Author_Cook_book,Number_of_page FROM cook ")
                           cook=cursor.fetchall()
                           for books in cook :
                              print(books)                          
                     elif Show ==2:
                         break
                     else:
                         print('Try again !! ')

                 if book ==6:
                     print('### Go to the Sixth floor ###,\n (where there are Arts books)')
                     Show=int(input('To view Arts books, press 1.\n To return, press 2\n'))
                     if Show ==1:
                           cursor.execute("SELECT Arts_book ,Author_Arts_book,Number_of_page FROM arts ")
                           arts=cursor.fetchall()
                           for books in arts :
                              print(books)
                          
                     elif Show ==2:
                         break
                     else:
                         print('Try again !! ')

            elif ans==2:
                break  
            else :
                print ('Try again !! ')       
         # uuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuu
         # vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv
         # cccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccc        
   elif frist_ask==2:
    import mysql.connector as MYSQL
    conn=MYSQL.connect(
    host='localhost',
    user='root',
    password='root',
    database='Arabic')
   
    cursor=conn.cursor()
    cursor.execute('CREATE DATABASE IF NOT EXISTS Arabic')
    cursor.execute('CREATE TABLE IF NOT EXISTS Scientific (id INT PRIMARY KEY AUTO_INCREMENT,Scientific_book VARCHAR(50),Author_Scientific_book VARCHAR(50),Number_of_page INT)')
    cursor.execute('CREATE TABLE IF NOT EXISTS Historical (id INT PRIMARY KEY AUTO_INCREMENT,Historical_book VARCHAR(50),Author_Historical_book VARCHAR(50),Number_of_page INT)')
    cursor.execute('CREATE TABLE IF NOT EXISTS philosophical (id INT PRIMARY KEY AUTO_INCREMENT, Philosophical_book VARCHAR(50),Author_Philosophical_book VARCHAR(50),Number_of_page INT)')
    cursor.execute('CREATE TABLE IF NOT EXISTS political (id INT PRIMARY KEY AUTO_INCREMENT,Political VARCHAR(50),Author_Political_book VARCHAR(50),Number_of_page INT)')
    cursor.execute('CREATE TABLE IF NOT EXISTS cook (id INT PRIMARY KEY AUTO_INCREMENT,Cook_book VARCHAR(50),Author_Cook_book VARCHAR(50),Number_of_page INT)')
    cursor.execute('CREATE TABLE IF NOT EXISTS arts (id INT PRIMARY KEY AUTO_INCREMENT,Arts_book VARCHAR(50),Author_Arts_book VARCHAR(50),Number_of_page INT)')
    while True:
        print ("You chouse Arabic language books.")
        ask1=int(input("If you are worker choose (1)\nIf you are user choose (2)\n"))
        if ask1==1:
           passwor=1234
           askpassword=int(input("Enter your password\n"))
           if askpassword == passwor:
                     book=int (input('''What kind of book do you want?\n
                       Scientific books click   (1)
                       Historical books click   (2)
                       Philosophical books click(3)
                       Political books click    (4)
                       Cook books click         (5)
                       Arts books click         (6)\n
'''))
                     if book ==1:

                        ask=int(input("Enter (1) if you want add new book \nEnter (2) to view all books\nEnter (3) to remove book\n"))
                        if ask ==1:
                            name_book=input("Enter name of the book\n")
                            name_Author_book=input("Enter name of the Author\n ")
                            Number_of_page=int(input("How many pages :\n"))

                            add="INSERT INTO Scientific (Scientific_book,Author_Scientific_book,Number_of_page) VALUES (%s,%s,%s)"
                            cursor.execute(add,(name_book,name_Author_book,Number_of_page,))
                            conn.commit()
                            print ("Book added successfully!")
                        elif ask==2:
                           cursor.execute("SELECT Scientific_book,Author_Scientific_book,Number_of_page FROM Scientific ")
                           Scientific=cursor.fetchall()
                           for books in Scientific :
                              print(books)
                        elif ask==3:
                             aask=input("Name of the book you want to delete \n")
                             delete="DELETE FROM Scientific WHERE Scientific_book =%s"
                             cursor.execute(delete,(aask,))
                             print(f"{aask} is deleted ..")
                             conn.commit()

                     if book ==2:


                        ask=int(input("Enter (1) if you want add new book \nEnter (2) to view all books\nEnter (3) to remove book\n"))
                        if ask ==1:
                            name_book=input("Enter name of the book\n")
                            name_Author_book=input("Enter name of the Author\n ")
                            Number_of_page=int(input("How many pages :\n"))

                            add="INSERT INTO Historical (Historical_book,Author_Historical_book,Number_of_page) VALUES (%s,%s,%s)"
                            cursor.execute(add,(name_book,name_Author_book,Number_of_page,))
                            conn.commit()
                        elif ask==2:
                           cursor.execute("SELECT Historical_book,Author_Historical_book,Number_of_page FROM historical ")
                           Historical=cursor.fetchall()
                           for books in Historical :
                              print(books)
                        elif ask==3:
                             aask=input("Name of the book you want to delete \n")
                             delete="DELETE FROM Historical WHERE Historical_book =%s"
                             cursor.execute(delete,(aask,))
                             print(f"{aask} is deleted ..")
                             conn.commit()

                     if book ==3:


                        ask=int(input("Enter (1) if you want add new book \nEnter (2) to view all books\nEnter (3) to remove book\n"))
                        if ask ==1:
                            name_book=input("Enter name of the book\n")
                            name_Author_book=input("Enter name of the Author\n ")
                            Number_of_page=int(input("How many pages :\n"))

                            add="INSERT INTO philosophical (Philosophical_book,Author_Philosophical_book,Number_of_page) VALUES (%s,%s,%s)"
                            cursor.execute(add,(name_book,name_Author_book,Number_of_page,))
                            conn.commit()
                            print ("Book added successfully!")
                        elif ask==2:
                           cursor.execute("SELECT Philosophical_book,Author_Philosophical_book,Number_of_page FROM philosophical ")
                           Philosophical=cursor.fetchall()
                           for books in Philosophical :
                              print(books)
                        elif ask==3:
                             aask=input("Name of the book you want to delete \n")
                             delete="DELETE FROM philosophical WHERE Philosophical_book =%s"
                             cursor.execute(delete,(aask,))
                             print(f"{aask} is deleted ..")
                             conn.commit()



                     if book ==4:


                        ask=int(input("Enter (1) if you want add new book \nEnter (2) to view all books\nEnter (3) to remove book\n"))
                        if ask ==1:
                            name_book=input("Enter name of the book\n")
                            name_Author_book=input("Enter name of the Author\n ")
                            Number_of_page=int(input("How many pages :\n"))

                            add="INSERT INTO political (Political,Author_Political_book,Number_of_page) VALUES (%s,%s,%s)"
                            cursor.execute(add,(name_book,name_Author_book,Number_of_page,))
                            conn.commit()
                            print ("Book added successfully!")
                        elif ask==2:
                           cursor.execute("SELECT Political,Author_Political_book,Number_of_page FROM political ")
                           political=cursor.fetchall()
                           for books in political :
                              print(books)
                        elif ask==3:
                             aask=input("Name of the book you want to delete \n")
                             delete="DELETE FROM political WHERE Political =%s"
                             cursor.execute(delete,(aask,))
                             print(f"{aask} is deleted ..")
                             conn.commit()


                     if book ==5:


                        ask=int(input("Enter (1) if you want add new book \nEnter (2) to view all books\nEnter (3) to remove book\n"))
                        if ask ==1:
                            name_book=input("Enter name of the book\n")
                            name_Author_book=input("Enter name of the Author\n ")
                            Number_of_page=int(input("How many pages :\n"))

                            add="INSERT INTO cook (Cook_book,Author_Cook_book,Number_of_page) VALUES (%s,%s,%s)"
                            cursor.execute(add,(name_book,name_Author_book,Number_of_page,))
                            conn.commit()
                            print ("Book added successfully!")
                        elif ask==2:
                           cursor.execute("SELECT Cook_book,Author_Cook_book,Number_of_page FROM cook ")
                           cook=cursor.fetchall()
                           for books in cook :
                              print(books)
                        elif ask==3:
                             aask=input("Name of the book you want to delete \n")
                             delete="DELETE FROM cook WHERE Cook_book =%s"
                             cursor.execute(delete,(aask,))
                             print(f"{aask} is deleted ..")
                             conn.commit()

                     if book ==6:

                        ask=int(input("Enter (1) if you want add new book \nEnter (2) to view all books\nEnter (3) to remove book\n"))
                        if ask ==1:
                            name_book=input("Enter name of the book\n")
                            name_Author_book=input("Enter name of the Author\n ")
                            Number_of_page=int(input("How many pages :\n"))

                            add="INSERT INTO arts (Arts_book,Author_Arts_book,Number_of_page) VALUES (%s,%s,%s)"
                            cursor.execute(add,(name_book,name_Author_book,Number_of_page,))
                            conn.commit()
                            print ("Book added successfully!")
                        elif ask==2:
                           cursor.execute("SELECT Arts_book ,Author_Arts_book,Number_of_page FROM arts ")
                           arts=cursor.fetchall()
                           for books in arts :
                              print(books)
                        elif ask==3:
                             aask=input("Name of the book you want to delete \n")
                             delete="DELETE FROM arts WHERE Arts_book =%s"
                             cursor.execute(delete,(aask,))
                             print(f"{aask} is deleted ..")
                             conn.commit()



           elif askpassword !=passwor:
               print ("The password is wrong please Try agane ...")
# 88888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888

        elif ask1==2:
            namew=input("Please enter your name :\n")
            print(f'Welcome {namew} In my library \nYou chose books in Arabic')
            ans=int(input('To continue, press 1.\n To return, press 2\n'))
            if ans==1:
                 print ("#### First, go to Building 2 ####")
                 book=int (input('''What kind of book do you want?\n
Scientific books click   (1)
Historical books click   (2)
Philosophical books click(3)
Political books click    (4)
Cook books click         (5)
Arts books click         (6)
\n'''))
                 if book ==1:
                     print('### Go to the first floor ###,\n (where there are scientific books )')
                     Show=int(input('To view scientific books, press 1.\n To return, press 2\n'))
                     if Show ==1:
                          cursor.execute("SELECT ID,Scientific_book,Author_Scientific_book,Number_of_page FROM Scientific ")
                          Scientific=cursor.fetchall()
                          for books in Scientific :
                              print(books) 
                          
                          
                                                 
                     elif Show ==2:
                         break
                     else:
                         print('Try again !! ')


                 if book ==2:
                     print('### Go to the second floor ###,\n (where there are Historical books)')
                     Show=int(input('To view Historical books, press 1.\n To return, press 2\n'))
                     if Show ==1:
                          cursor.execute("SELECT Historical_book,Author_Historical_book,Number_of_page FROM historical ")
                          Historical=cursor.fetchall()
                          for books in Historical :
                              print(books)                          
                     elif Show ==2:
                         break
                     else:
                         print('Try again !! ')

                 if book ==3:
                     print('### Go to the third floor ###,\n (where there are Philosophical books)')
                     Show=int(input('To view Philosophical books, press 1.\n To return, press 2\n'))
                     if Show ==1:
                           cursor.execute("SELECT Philosophical_book,Author_Philosophical_book,Number_of_page FROM philosophical ")
                           Philosophical=cursor.fetchall()
                           for books in Philosophical :
                              print(books)                          
                     elif Show ==2:
                         break
                     else:
                         print('Try again !! ')

                 if book ==4:
                     print('### Go to the Fourth floor ###,\n (where there are Political books)')
                     Show=int(input('To view Political books, press 1.\n To return, press 2\n'))
                     if Show ==1:
                           cursor.execute("SELECT Political,Author_Political_book,Number_of_page FROM political ")
                           political=cursor.fetchall()
                           for books in political :
                              print(books)                          
                     elif Show ==2:
                         break
                     else:
                         print('Try again !! ')

                 if book ==5:
                     print('### Go to the Fifth floor ###,\n (where there are Cook books)')
                     Show=int(input('To view Cook books, press 1.\n To return, press 2\n'))
                     if Show ==1:
                           cursor.execute("SELECT Cook_book,Author_Cook_book,Number_of_page FROM cook ")
                           cook=cursor.fetchall()
                           for books in cook :
                              print(books)                          
                     elif Show ==2:
                         break
                     else:
                         print('Try again !! ')

                 if book ==6:
                     print('### Go to the Sixth floor ###,\n (where there are Arts books)')
                     Show=int(input('To view Arts books, press 1.\n To return, press 2\n'))
                     if Show ==1:
                           cursor.execute("SELECT Arts_book ,Author_Arts_book,Number_of_page FROM arts ")
                           arts=cursor.fetchall()
                           for books in arts :
                              print(books)
                          
                     elif Show ==2:
                         break
                     else:
                         print('Try again !! ')

            elif ans==2:
                break  
            else :
                print ('Try again !! ')  

       # uuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuu
       # vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv
       # cccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccc
   elif frist_ask==3:
    import mysql.connector as MYSQL
    conn=MYSQL.connect(
    host='localhost',
    user='root',
    password='root',
    database='French')
   
    cursor=conn.cursor()
    cursor.execute('CREATE DATABASE IF NOT EXISTS French ')
    cursor.execute('CREATE TABLE IF NOT EXISTS Scientific (id INT PRIMARY KEY AUTO_INCREMENT,Scientific_book VARCHAR(50),Author_Scientific_book VARCHAR(50),Number_of_page INT)')
    cursor.execute('CREATE TABLE IF NOT EXISTS Historical (id INT PRIMARY KEY AUTO_INCREMENT,Historical_book VARCHAR(50),Author_Historical_book VARCHAR(50),Number_of_page INT)')
    cursor.execute('CREATE TABLE IF NOT EXISTS philosophical (id INT PRIMARY KEY AUTO_INCREMENT, Philosophical_book VARCHAR(50),Author_Philosophical_book VARCHAR(50),Number_of_page INT)')
    cursor.execute('CREATE TABLE IF NOT EXISTS political (id INT PRIMARY KEY AUTO_INCREMENT,Political VARCHAR(50),Author_Political_book VARCHAR(50),Number_of_page INT)')
    cursor.execute('CREATE TABLE IF NOT EXISTS cook (id INT PRIMARY KEY AUTO_INCREMENT,Cook_book VARCHAR(50),Author_Cook_book VARCHAR(50),Number_of_page INT)')
    cursor.execute('CREATE TABLE IF NOT EXISTS arts (id INT PRIMARY KEY AUTO_INCREMENT,Arts_book VARCHAR(50),Author_Arts_book VARCHAR(50),Number_of_page INT)')
    while True:
        print ("You chouse French language books.")
        ask1=int(input("If you are worker choose (1)\nIf you are user choose (2)\n"))
        if ask1==1:
           passwor=1234
           askpassword=int(input("Enter your password\n"))
           if askpassword == passwor:
                     book=int (input('''Which section do you want?\n
                       Scientific books click   (1)
                       Historical books click   (2)
                       Philosophical books click(3)
                       Political books click    (4)
                       Cook books click         (5)
                       Arts books click         (6)\n
'''))
                     if book ==1:

                        ask=int(input("Enter (1) if you want add new book \nEnter (2) to view all books\nEnter (3) to remove book\n"))
                        if ask ==1:
                            name_book=input("Enter name of the book\n")
                            name_Author_book=input("Enter name of the Author\n ")
                            Number_of_page=int(input("How many pages :\n"))

                            add="INSERT INTO Scientific (Scientific_book,Author_Scientific_book,Number_of_page) VALUES (%s,%s,%s)"
                            cursor.execute(add,(name_book,name_Author_book,Number_of_page,))
                            conn.commit()
                            print ("Book added successfully!")
                        elif ask==2:
                           cursor.execute("SELECT Scientific_book,Author_Scientific_book,Number_of_page FROM Scientific ")
                           Scientific=cursor.fetchall()
                           for books in Scientific :
                              print(books)
                        elif ask==3:
                             aask=input("Name of the book you want to delete \n")
                             delete="DELETE FROM Scientific WHERE Scientific_book =%s"
                             cursor.execute(delete,(aask,))
                             print(f"{aask} is deleted ..")
                             conn.commit()

                     if book ==2:


                        ask=int(input("Enter (1) if you want add new book \nEnter (2) to view all books\nEnter (3) to remove book\n"))
                        if ask ==1:
                            name_book=input("Enter name of the book\n")
                            name_Author_book=input("Enter name of the Author\n ")
                            Number_of_page=int(input("How many pages :\n"))

                            add="INSERT INTO Historical (Historical_book,Author_Historical_book,Number_of_page) VALUES (%s,%s,%s)"
                            cursor.execute(add,(name_book,name_Author_book,Number_of_page,))
                            conn.commit()
                        elif ask==2:
                           cursor.execute("SELECT Historical_book,Author_Historical_book,Number_of_page FROM historical ")
                           Historical=cursor.fetchall()
                           for books in Historical :
                              print(books)
                        elif ask==3:
                             aask=input("Name of the book you want to delete \n")
                             delete="DELETE FROM Historical WHERE Historical_book =%s"
                             cursor.execute(delete,(aask,))
                             print(f"{aask} is deleted ..")
                             conn.commit()

                     if book ==3:


                        ask=int(input("Enter (1) if you want add new book \nEnter (2) to view all books\nEnter (3) to remove book\n"))
                        if ask ==1:
                            name_book=input("Enter name of the book\n")
                            name_Author_book=input("Enter name of the Author\n ")
                            Number_of_page=int(input("How many pages :\n"))

                            add="INSERT INTO philosophical (Philosophical_book,Author_Philosophical_book,Number_of_page) VALUES (%s,%s,%s)"
                            cursor.execute(add,(name_book,name_Author_book,Number_of_page,))
                            conn.commit()
                            print ("Book added successfully!")
                        elif ask==2:
                           cursor.execute("SELECT Philosophical_book,Author_Philosophical_book,Number_of_page FROM philosophical ")
                           Philosophical=cursor.fetchall()
                           for books in Philosophical :
                              print(books)
                        elif ask==3:
                             aask=input("Name of the book you want to delete \n")
                             delete="DELETE FROM philosophical WHERE Philosophical_book =%s"
                             cursor.execute(delete,(aask,))
                             print(f"{aask} is deleted ..")
                             conn.commit()



                     if book ==4:


                        ask=int(input("Enter (1) if you want add new book \nEnter (2) to view all books\nEnter (3) to remove book\n"))
                        if ask ==1:
                            name_book=input("Enter name of the book\n")
                            name_Author_book=input("Enter name of the Author\n ")
                            Number_of_page=int(input("How many pages :\n"))

                            add="INSERT INTO political (Political,Author_Political_book,Number_of_page) VALUES (%s,%s,%s)"
                            cursor.execute(add,(name_book,name_Author_book,Number_of_page,))
                            conn.commit()
                            print ("Book added successfully!")
                        elif ask==2:
                           cursor.execute("SELECT Political,Author_Political_book,Number_of_page FROM political ")
                           political=cursor.fetchall()
                           for books in political :
                              print(books)
                        elif ask==3:
                             aask=input("Name of the book you want to delete \n")
                             delete="DELETE FROM political WHERE Political =%s"
                             cursor.execute(delete,(aask,))
                             print(f"{aask} is deleted ..")
                             conn.commit()


                     if book ==5:


                        ask=int(input("Enter (1) if you want add new book \nEnter (2) to view all books\nEnter (3) to remove book\n"))
                        if ask ==1:
                            name_book=input("Enter name of the book\n")
                            name_Author_book=input("Enter name of the Author\n ")
                            Number_of_page=int(input("How many pages :\n"))

                            add="INSERT INTO cook (Cook_book,Author_Cook_book,Number_of_page) VALUES (%s,%s,%s)"
                            cursor.execute(add,(name_book,name_Author_book,Number_of_page,))
                            conn.commit()
                            print ("Book added successfully!")
                        elif ask==2:
                           cursor.execute("SELECT Cook_book,Author_Cook_book,Number_of_page FROM cook ")
                           cook=cursor.fetchall()
                           for books in cook :
                              print(books)
                        elif ask==3:
                             aask=input("Name of the book you want to delete \n")
                             delete="DELETE FROM cook WHERE Cook_book =%s"
                             cursor.execute(delete,(aask,))
                             print(f"{aask} is deleted ..")
                             conn.commit()

                     if book ==6:

                        ask=int(input("Enter (1) if you want add new book \nEnter (2) to view all books\nEnter (3) to remove book\n"))
                        if ask ==1:
                            name_book=input("Enter name of the book\n")
                            name_Author_book=input("Enter name of the Author\n ")
                            Number_of_page=int(input("How many pages :\n"))

                            add="INSERT INTO arts (Arts_book,Author_Arts_book,Number_of_page) VALUES (%s,%s,%s)"
                            cursor.execute(add,(name_book,name_Author_book,Number_of_page,))
                            conn.commit()
                            print ("Book added successfully!")
                        elif ask==2:
                           cursor.execute("SELECT Arts_book ,Author_Arts_book,Number_of_page FROM arts ")
                           arts=cursor.fetchall()
                           for books in arts :
                              print(books)
                        elif ask==3:
                             aask=input("Name of the book you want to delete \n")
                             delete="DELETE FROM arts WHERE Arts_book =%s"
                             cursor.execute(delete,(aask,))
                             print(f"{aask} is deleted ..")
                             conn.commit()



           elif askpassword !=passwor:
               print ("The password is wrong please Try agane ...")
# 88888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888

        elif ask1==2:
            namew=input("Please enter your name :\n")
            print(f'Welcome {namew} In my library \nYou chose books in French')
            ans=int(input('To continue, press 1.\n To return, press 2\n'))
            if ans==1:
                 print ("#### First, go to Building 3 ####")
                 book=int (input('''What kind of book do you want?\n
Scientific books click   (1)
Historical books click   (2)
Philosophical books click(3)
Political books click    (4)
Cook books click         (5)
Arts books click         (6)
\n'''))
                 if book ==1:
                     print('### Go to the first floor ###,\n (where there are scientific books )')
                     Show=int(input('To view all scientific books, press 1.\n To return, press 2\n'))
                     if Show ==1:
                          cursor.execute("SELECT ID,Scientific_book,Author_Scientific_book,Number_of_page FROM Scientific ")
                          Scientific=cursor.fetchall()
                          for books in Scientific :
                              print(books) 
                          
                          
                                                 
                     elif Show ==2:
                         break
                     else:
                         print('Try again !! ')


                 if book ==2:
                     print('### Go to the second floor ###,\n (where there are Historical books)')
                     Show=int(input('To view all Historical books, press 1.\n To return, press 2\n'))
                     if Show ==1:
                          cursor.execute("SELECT Historical_book,Author_Historical_book,Number_of_page FROM historical ")
                          Historical=cursor.fetchall()
                          for books in Historical :
                              print(books)                          
                     elif Show ==2:
                         break
                     else:
                         print('Try again !! ')

                 if book ==3:
                     print('### Go to the third floor ###,\n (where there are Philosophical books)')
                     Show=int(input('To view all Philosophical books, press 1.\n To return, press 2\n'))
                     if Show ==1:
                           cursor.execute("SELECT Philosophical_book,Author_Philosophical_book,Number_of_page FROM philosophical ")
                           Philosophical=cursor.fetchall()
                           for books in Philosophical :
                              print(books)                          
                     elif Show ==2:
                         break
                     else:
                         print('Try again !! ')

                 if book ==4:
                     print('### Go to the Fourth floor ###,\n (where there are Political books)')
                     Show=int(input('To view all Political books, press 1.\n To return, press 2\n'))
                     if Show ==1:
                           cursor.execute("SELECT Political,Author_Political_book,Number_of_page FROM political ")
                           political=cursor.fetchall()
                           for books in political :
                              print(books)                          
                     elif Show ==2:
                         break
                     else:
                         print('Try again !! ')

                 if book ==5:
                     print('### Go to the Fifth floor ###,\n (where there are Cook books)')
                     Show=int(input('To view all Cook books, press 1.\n To return, press 2\n'))
                     if Show ==1:
                           cursor.execute("SELECT Cook_book,Author_Cook_book,Number_of_page FROM cook ")
                           cook=cursor.fetchall()
                           for books in cook :
                              print(books)                          
                     elif Show ==2:
                         break
                     else:
                         print('Try again !! ')

                 if book ==6:
                     print('### Go to the Sixth floor ###,\n (where there are Arts books)')
                     Show=int(input('To view all Arts books, press 1.\n To return, press 2\n'))
                     if Show ==1:
                           cursor.execute("SELECT Arts_book ,Author_Arts_book,Number_of_page FROM arts ")
                           arts=cursor.fetchall()
                           for books in arts :
                              print(books)
                          
                     elif Show ==2:
                         break
                     else:
                         print('Try again !! ')

            elif ans==2:
                break  
            else :
                print ('Try again !! ')  

      # uuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuu
     # vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv
     # cccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccc
   elif frist_ask==4:
    import mysql.connector as MYSQL
    conn=MYSQL.connect(
    host='localhost',
    user='root',
    password='root',
    database='Spanish')
   
    cursor=conn.cursor()
    cursor.execute('CREATE DATABASE IF NOT EXISTS Spanish ')
    cursor.execute('CREATE TABLE IF NOT EXISTS Scientific (id INT PRIMARY KEY AUTO_INCREMENT,Scientific_book VARCHAR(50),Author_Scientific_book VARCHAR(50),Number_of_page INT)')
    cursor.execute('CREATE TABLE IF NOT EXISTS Historical (id INT PRIMARY KEY AUTO_INCREMENT,Historical_book VARCHAR(50),Author_Historical_book VARCHAR(50),Number_of_page INT)')
    cursor.execute('CREATE TABLE IF NOT EXISTS philosophical (id INT PRIMARY KEY AUTO_INCREMENT, Philosophical_book VARCHAR(50),Author_Philosophical_book VARCHAR(50),Number_of_page INT)')
    cursor.execute('CREATE TABLE IF NOT EXISTS political (id INT PRIMARY KEY AUTO_INCREMENT,Political VARCHAR(50),Author_Political_book VARCHAR(50),Number_of_page INT)')
    cursor.execute('CREATE TABLE IF NOT EXISTS cook (id INT PRIMARY KEY AUTO_INCREMENT,Cook_book VARCHAR(50),Author_Cook_book VARCHAR(50),Number_of_page INT)')
    cursor.execute('CREATE TABLE IF NOT EXISTS arts (id INT PRIMARY KEY AUTO_INCREMENT,Arts_book VARCHAR(50),Author_Arts_book VARCHAR(50),Number_of_page INT)')
    while True:
        print ("You chouse Spanish language books.")
        ask1=int(input("If you are worker choose (1)\nIf you are user choose (2)\n"))
        if ask1==1:
           passwor=1234
           askpassword=int(input("Enter your password\n"))
           if askpassword == passwor:
                     book=int (input('''Which section do you want?\n
                       Scientific books click   (1)
                       Historical books click   (2)
                       Philosophical books click(3)
                       Political books click    (4)
                       Cook books click         (5)
                       Arts books click         (6)\n
'''))
                     if book ==1:

                        ask=int(input("Enter (1) if you want add new book \nEnter (2) to view all books\nEnter (3) to remove book\n"))
                        if ask ==1:
                            name_book=input("Enter name of the book\n")
                            name_Author_book=input("Enter name of the Author\n ")
                            Number_of_page=int(input("How many pages :\n"))

                            add="INSERT INTO Scientific (Scientific_book,Author_Scientific_book,Number_of_page) VALUES (%s,%s,%s)"
                            cursor.execute(add,(name_book,name_Author_book,Number_of_page,))
                            conn.commit()
                            print ("Book added successfully!")
                        elif ask==2:
                           cursor.execute("SELECT Scientific_book,Author_Scientific_book,Number_of_page FROM Scientific ")
                           Scientific=cursor.fetchall()
                           for books in Scientific :
                              print(books)
                        elif ask==3:
                             aask=input("Name of the book you want to delete \n")
                             delete="DELETE FROM Scientific WHERE Scientific_book =%s"
                             cursor.execute(delete,(aask,))
                             print(f"{aask} is deleted ..")
                             conn.commit()

                     if book ==2:


                        ask=int(input("Enter (1) if you want add new book \nEnter (2) to view all books\nEnter (3) to remove book\n"))
                        if ask ==1:
                            name_book=input("Enter name of the book\n")
                            name_Author_book=input("Enter name of the Author\n ")
                            Number_of_page=int(input("How many pages :\n"))

                            add="INSERT INTO Historical (Historical_book,Author_Historical_book,Number_of_page) VALUES (%s,%s,%s)"
                            cursor.execute(add,(name_book,name_Author_book,Number_of_page,))
                            conn.commit()
                        elif ask==2:
                           cursor.execute("SELECT Historical_book,Author_Historical_book,Number_of_page FROM historical ")
                           Historical=cursor.fetchall()
                           for books in Historical :
                              print(books)
                        elif ask==3:
                             aask=input("Name of the book you want to delete \n")
                             delete="DELETE FROM Historical WHERE Historical_book =%s"
                             cursor.execute(delete,(aask,))
                             print(f"{aask} is deleted ..")
                             conn.commit()

                     if book ==3:


                        ask=int(input("Enter (1) if you want add new book \nEnter (2) to view all books\nEnter (3) to remove book\n"))
                        if ask ==1:
                            name_book=input("Enter name of the book\n")
                            name_Author_book=input("Enter name of the Author\n ")
                            Number_of_page=int(input("How many pages :\n"))

                            add="INSERT INTO philosophical (Philosophical_book,Author_Philosophical_book,Number_of_page) VALUES (%s,%s,%s)"
                            cursor.execute(add,(name_book,name_Author_book,Number_of_page,))
                            conn.commit()
                            print ("Book added successfully!")
                        elif ask==2:
                           cursor.execute("SELECT Philosophical_book,Author_Philosophical_book,Number_of_page FROM philosophical ")
                           Philosophical=cursor.fetchall()
                           for books in Philosophical :
                              print(books)
                        elif ask==3:
                             aask=input("Name of the book you want to delete \n")
                             delete="DELETE FROM philosophical WHERE Philosophical_book =%s"
                             cursor.execute(delete,(aask,))
                             print(f"{aask} is deleted ..")
                             conn.commit()



                     if book ==4:


                        ask=int(input("Enter (1) if you want add new book \nEnter (2) to view all books\nEnter (3) to remove book\n"))
                        if ask ==1:
                            name_book=input("Enter name of the book\n")
                            name_Author_book=input("Enter name of the Author\n ")
                            Number_of_page=int(input("How many pages :\n"))

                            add="INSERT INTO political (Political,Author_Political_book,Number_of_page) VALUES (%s,%s,%s)"
                            cursor.execute(add,(name_book,name_Author_book,Number_of_page,))
                            conn.commit()
                            print ("Book added successfully!")
                        elif ask==2:
                           cursor.execute("SELECT Political,Author_Political_book,Number_of_page FROM political ")
                           political=cursor.fetchall()
                           for books in political :
                              print(books)
                        elif ask==3:
                             aask=input("Name of the book you want to delete \n")
                             delete="DELETE FROM political WHERE Political =%s"
                             cursor.execute(delete,(aask,))
                             print(f"{aask} is deleted ..")
                             conn.commit()


                     if book ==5:


                        ask=int(input("Enter (1) if you want add new book \nEnter (2) to view all books\nEnter (3) to remove book\n"))
                        if ask ==1:
                            name_book=input("Enter name of the book\n")
                            name_Author_book=input("Enter name of the Author\n ")
                            Number_of_page=int(input("How many pages :\n"))

                            add="INSERT INTO cook (Cook_book,Author_Cook_book,Number_of_page) VALUES (%s,%s,%s)"
                            cursor.execute(add,(name_book,name_Author_book,Number_of_page,))
                            conn.commit()
                            print ("Book added successfully!")
                        elif ask==2:
                           cursor.execute("SELECT Cook_book,Author_Cook_book,Number_of_page FROM cook ")
                           cook=cursor.fetchall()
                           for books in cook :
                              print(books)
                        elif ask==3:
                             aask=input("Name of the book you want to delete \n")
                             delete="DELETE FROM cook WHERE Cook_book =%s"
                             cursor.execute(delete,(aask,))
                             print(f"{aask} is deleted ..")
                             conn.commit()

                     if book ==6:

                        ask=int(input("Enter (1) if you want add new book \nEnter (2) to view all books\nEnter (3) to remove book\n"))
                        if ask ==1:
                            name_book=input("Enter name of the book\n")
                            name_Author_book=input("Enter name of the Author\n ")
                            Number_of_page=int(input("How many pages :\n"))

                            add="INSERT INTO arts (Arts_book,Author_Arts_book,Number_of_page) VALUES (%s,%s,%s)"
                            cursor.execute(add,(name_book,name_Author_book,Number_of_page,))
                            conn.commit()
                            print ("Book added successfully!")
                        elif ask==2:
                           cursor.execute("SELECT Arts_book ,Author_Arts_book,Number_of_page FROM arts ")
                           arts=cursor.fetchall()
                           for books in arts :
                              print(books)
                        elif ask==3:
                             aask=input("Name of the book you want to delete \n")
                             delete="DELETE FROM arts WHERE Arts_book =%s"
                             cursor.execute(delete,(aask,))
                             print(f"{aask} is deleted ..")
                             conn.commit()



           elif askpassword !=passwor:
               print ("The password is wrong please Try agane ...")
         # 88888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888

        elif ask1==2:
            namew=input("Please enter your name :\n")
            print(f'Welcome {namew} In my library \nYou chose books in Spanish')
            ans=int(input('To continue, press 1.\n To return, press 2\n'))
            if ans==1:
                 print ("#### First, go to Building 4 ####")
                 book=int (input('''What kind of book do you want?\n
Scientific books click   (1)
Historical books click   (2)
Philosophical books click(3)
Political books click    (4)
Cook books click         (5)
Arts books click         (6)
\n'''))
                 if book ==1:
                     print('### Go to the first floor ###,\n (where there are scientific books)')
                     Show=int(input('To view scientific books, press 1.\n To return, press 2\n'))
                     if Show ==1:
                          cursor.execute("SELECT ID,Scientific_book,Author_Scientific_book,Number_of_page FROM Scientific ")
                          Scientific=cursor.fetchall()
                          for books in Scientific :
                              print(books) 
                          
                                                 
                     elif Show ==2:
                         break
                     else:
                         print('Try again !! ')


                 if book ==2:
                     print('### Go to the second floor ###,\n (where there are Historical books)')
                     Show=int(input('To view Historical books, press 1.\n To return, press 2\n'))
                     if Show ==1:
                          cursor.execute("SELECT Historical_book,Author_Historical_book,Number_of_page FROM historical ")
                          Historical=cursor.fetchall()
                          for books in Historical :
                              print(books)                          
                     elif Show ==2:
                         break
                     else:
                         print('Try again !! ')

                 if book ==3:
                     print('### Go to the third floor ###,\n (where there are Philosophical books)')
                     Show=int(input('To view Philosophical books, press 1.\n To return, press 2\n'))
                     if Show ==1:
                           cursor.execute("SELECT Philosophical_book,Author_Philosophical_book,Number_of_page FROM philosophical ")
                           Philosophical=cursor.fetchall()
                           for books in Philosophical :
                              print(books)                          
                     elif Show ==2:
                         break
                     else:
                         print('Try again !! ')

                 if book ==4:
                     print('### Go to the Fourth floor ###,\n (where there are Political books)')
                     Show=int(input('To view Political books, press 1.\n To return, press 2\n'))
                     if Show ==1:
                           cursor.execute("SELECT Political,Author_Political_book,Number_of_page FROM political ")
                           political=cursor.fetchall()
                           for books in political :
                              print(books)                          
                     elif Show ==2:
                         break
                     else:
                         print('Try again !! ')

                 if book ==5:
                     print('### Go to the Fifth floor ###,\n (where there are Cook books)')
                     Show=int(input('To view Cook books, press 1.\n To return, press 2\n'))
                     if Show ==1:
                           cursor.execute("SELECT Cook_book,Author_Cook_book,Number_of_page FROM cook ")
                           cook=cursor.fetchall()
                           for books in cook :
                              print(books)                          
                     elif Show ==2:
                         break
                     else:
                         print('Try again !! ')

                 if book ==6:
                     print('### Go to the Sixth floor ###,\n (where there are Arts books)')
                     Show=int(input('To view Arts books, press 1.\n To return, press 2\n'))
                     if Show ==1:
                           cursor.execute("SELECT Arts_book ,Author_Arts_book,Number_of_page FROM arts ")
                           arts=cursor.fetchall()
                           for books in arts :
                              print(books)
                          
                     elif Show ==2:
                         break
                     else:
                         print('Try again !! ')

            elif ans==2:
                break  
            else :
                print ('Try again !! ')

        # uuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuu
        # vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv
        # cccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccc
   elif frist_ask==5:
    import mysql.connector as MYSQL
    conn=MYSQL.connect(
    host='localhost',
    user='root',
    password='root',
    database='Chinese' )
   
    cursor=conn.cursor()
    cursor.execute('CREATE DATABASE IF NOT EXISTS Chinese ')
    cursor.execute('CREATE TABLE IF NOT EXISTS Scientific (id INT PRIMARY KEY AUTO_INCREMENT,Scientific_book VARCHAR(50),Author_Scientific_book VARCHAR(50),Number_of_page INT)')
    cursor.execute('CREATE TABLE IF NOT EXISTS Historical (id INT PRIMARY KEY AUTO_INCREMENT,Historical_book VARCHAR(50),Author_Historical_book VARCHAR(50),Number_of_page INT)')
    cursor.execute('CREATE TABLE IF NOT EXISTS philosophical (id INT PRIMARY KEY AUTO_INCREMENT, Philosophical_book VARCHAR(50),Author_Philosophical_book VARCHAR(50),Number_of_page INT)')
    cursor.execute('CREATE TABLE IF NOT EXISTS political (id INT PRIMARY KEY AUTO_INCREMENT,Political VARCHAR(50),Author_Political_book VARCHAR(50),Number_of_page INT)')
    cursor.execute('CREATE TABLE IF NOT EXISTS cook (id INT PRIMARY KEY AUTO_INCREMENT,Cook_book VARCHAR(50),Author_Cook_book VARCHAR(50),Number_of_page INT)')
    cursor.execute('CREATE TABLE IF NOT EXISTS arts (id INT PRIMARY KEY AUTO_INCREMENT,Arts_book VARCHAR(50),Author_Arts_book VARCHAR(50),Number_of_page INT)')

    while True:
        print ("You chouse Chinese language books.")
        ask1=int(input("If you are worker choose (1)\nIf you are user choose (2)\n"))
        if ask1==1:
           passwor=1234
           askpassword=int(input("Enter your password\n"))
           if askpassword == passwor:
                     book=int (input('''What kind of book do you want?\n
                       Scientific books click   (1)
                       Historical books click   (2)
                       Philosophical books click(3)
                       Political books click    (4)
                       Cook books click         (5)
                       Arts books click         (6)\n
'''))
                     if book ==1:

                        ask=int(input("Enter (1) if you want add new book \nEnter (2) to view all books\nEnter (3) to remove book\n"))
                        if ask ==1:
                            name_book=input("Enter name of the book\n")
                            name_Author_book=input("Enter name of the Author\n ")
                            Number_of_page=int(input("How many pages :\n"))

                            add="INSERT INTO Scientific (Scientific_book,Author_Scientific_book,Number_of_page) VALUES (%s,%s,%s)"
                            cursor.execute(add,(name_book,name_Author_book,Number_of_page,))
                            conn.commit()
                            print ("Book added successfully!")
                        elif ask==2:
                           cursor.execute("SELECT Scientific_book,Author_Scientific_book,Number_of_page FROM Scientific ")
                           Scientific=cursor.fetchall()
                           for books in Scientific :
                              print(books)
                        elif ask==3:
                             aask=input("Name of the book you want to delete \n")
                             delete="DELETE FROM Scientific WHERE Scientific_book =%s"
                             cursor.execute(delete,(aask,))
                             print(f"{aask} is deleted ..")
                             conn.commit()

                     if book ==2:


                        ask=int(input("Enter (1) if you want add new book \nEnter (2) to view all books\nEnter (3) to remove book\n"))
                        if ask ==1:
                            name_book=input("Enter name of the book\n")
                            name_Author_book=input("Enter name of the Author\n ")
                            Number_of_page=int(input("How many pages :\n"))

                            add="INSERT INTO Historical (Historical_book,Author_Historical_book,Number_of_page) VALUES (%s,%s,%s)"
                            cursor.execute(add,(name_book,name_Author_book,Number_of_page,))
                            conn.commit()
                        elif ask==2:
                           cursor.execute("SELECT Historical_book,Author_Historical_book,Number_of_page FROM historical ")
                           Historical=cursor.fetchall()
                           for books in Historical :
                              print(books)
                        elif ask==3:
                             aask=input("Name of the book you want to delete \n")
                             delete="DELETE FROM Historical WHERE Historical_book =%s"
                             cursor.execute(delete,(aask,))
                             print(f"{aask} is deleted ..")
                             conn.commit()

                     if book ==3:


                        ask=int(input("Enter (1) if you want add new book \nEnter (2) to view all books\nEnter (3) to remove book\n"))
                        if ask ==1:
                            name_book=input("Enter name of the book\n")
                            name_Author_book=input("Enter name of the Author\n ")
                            Number_of_page=int(input("How many pages :\n"))

                            add="INSERT INTO philosophical (Philosophical_book,Author_Philosophical_book,Number_of_page) VALUES (%s,%s,%s)"
                            cursor.execute(add,(name_book,name_Author_book,Number_of_page,))
                            conn.commit()
                            print ("Book added successfully!")
                        elif ask==2:
                           cursor.execute("SELECT Philosophical_book,Author_Philosophical_book,Number_of_page FROM philosophical ")
                           Philosophical=cursor.fetchall()
                           for books in Philosophical :
                              print(books)
                        elif ask==3:
                             aask=input("Name of the book you want to delete \n")
                             delete="DELETE FROM philosophical WHERE Philosophical_book =%s"
                             cursor.execute(delete,(aask,))
                             print(f"{aask} is deleted ..")
                             conn.commit()



                     if book ==4:


                        ask=int(input("Enter (1) if you want add new book \nEnter (2) to view all books\nEnter (3) to remove book\n"))
                        if ask ==1:
                            name_book=input("Enter name of the book\n")
                            name_Author_book=input("Enter name of the Author\n ")
                            Number_of_page=int(input("How many pages :\n"))

                            add="INSERT INTO political (Political,Author_Political_book,Number_of_page) VALUES (%s,%s,%s)"
                            cursor.execute(add,(name_book,name_Author_book,Number_of_page,))
                            conn.commit()
                            print ("Book added successfully!")
                        elif ask==2:
                           cursor.execute("SELECT Political,Author_Political_book,Number_of_page FROM political ")
                           political=cursor.fetchall()
                           for books in political :
                              print(books)
                        elif ask==3:
                             aask=input("Name of the book you want to delete \n")
                             delete="DELETE FROM political WHERE Political =%s"
                             cursor.execute(delete,(aask,))
                             print(f"{aask} is deleted ..")
                             conn.commit()


                     if book ==5:


                        ask=int(input("Enter (1) if you want add new book \nEnter (2) to view all books\nEnter (3) to remove book\n"))
                        if ask ==1:
                            name_book=input("Enter name of the book\n")
                            name_Author_book=input("Enter name of the Author\n ")
                            Number_of_page=int(input("How many pages :\n"))

                            add="INSERT INTO cook (Cook_book,Author_Cook_book,Number_of_page) VALUES (%s,%s,%s)"
                            cursor.execute(add,(name_book,name_Author_book,Number_of_page,))
                            conn.commit()
                            print ("Book added successfully!")
                        elif ask==2:
                           cursor.execute("SELECT Cook_book,Author_Cook_book,Number_of_page FROM cook ")
                           cook=cursor.fetchall()
                           for books in cook :
                              print(books)
                        elif ask==3:
                             aask=input("Name of the book you want to delete \n")
                             delete="DELETE FROM cook WHERE Cook_book =%s"
                             cursor.execute(delete,(aask,))
                             print(f"{aask} is deleted ..")
                             conn.commit()

                     if book ==6:

                        ask=int(input("Enter (1) if you want add new book \nEnter (2) to view all books\nEnter (3) to remove book\n"))
                        if ask ==1:
                            name_book=input("Enter name of the book\n")
                            name_Author_book=input("Enter name of the Author\n ")
                            Number_of_page=int(input("How many pages :\n"))

                            add="INSERT INTO arts (Arts_book,Author_Arts_book,Number_of_page) VALUES (%s,%s,%s)"
                            cursor.execute(add,(name_book,name_Author_book,Number_of_page,))
                            conn.commit()
                            print ("Book added successfully!")
                        elif ask==2:
                           cursor.execute("SELECT Arts_book ,Author_Arts_book,Number_of_page FROM arts ")
                           arts=cursor.fetchall()
                           for books in arts :
                              print(books)
                        elif ask==3:
                             aask=input("Name of the book you want to delete \n")
                             delete="DELETE FROM arts WHERE Arts_book =%s"
                             cursor.execute(delete,(aask,))
                             print(f"{aask} is deleted ..")
                             conn.commit()



           elif askpassword !=passwor:
               print ("The password is wrong please Try agane ...")
# 88888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888

        elif ask1==2:
            namew=input("Please enter your name :\n")
            print(f'Welcome {namew} In my library \nYou chose books in Chinese')
            ans=int(input('To continue, press 1.\n To return, press 2\n'))
            if ans==1:
                 print ("#### First, go to Building 4 ####")
                 book=int (input('''What kind of book do you want?\n
Scientific books click   (1)
Historical books click   (2)
Philosophical books click(3)
Political books click    (4)
Cook books click         (5)
Arts books click         (6)
\n'''))
                 if book ==1:
                     print('### Go to the first floor ###,\n (where there are scientific books)')
                     Show=int(input('To view scientific books, press 1.\n To return, press 2\n'))
                     if Show ==1:
                          cursor.execute("SELECT ID,Scientific_book,Author_Scientific_book,Number_of_page FROM Scientific ")
                          Scientific=cursor.fetchall()
                          for books in Scientific :
                              print(books) 
                          
                                                 
                     elif Show ==2:
                         break
                     else:
                         print('Try again !! ')


                 if book ==2:
                     print('### Go to the second floor ###,\n (where there are Historical books)')
                     Show=int(input('To view Historical books, press 1.\n To return, press 2\n'))
                     if Show ==1:
                          cursor.execute("SELECT Historical_book,Author_Historical_book,Number_of_page FROM historical ")
                          Historical=cursor.fetchall()
                          for books in Historical :
                              print(books)                          
                     elif Show ==2:
                         break
                     else:
                         print('Try again !! ')

                 if book ==3:
                     print('### Go to the third floor ###,\n (where there are Philosophical books)')
                     Show=int(input('To view Philosophical books, press 1.\n To return, press 2\n'))
                     if Show ==1:
                           cursor.execute("SELECT Philosophical_book,Author_Philosophical_book,Number_of_page FROM philosophical ")
                           Philosophical=cursor.fetchall()
                           for books in Philosophical :
                              print(books)                          
                     elif Show ==2:
                         break
                     else:
                         print('Try again !! ')

                 if book ==4:
                     print('### Go to the Fourth floor ###,\n (where there are Political books)')
                     Show=int(input('To view Political books, press 1.\n To return, press 2\n'))
                     if Show ==1:
                           cursor.execute("SELECT Political,Author_Political_book,Number_of_page FROM political ")
                           political=cursor.fetchall()
                           for books in political :
                              print(books)                          
                     elif Show ==2:
                         break
                     else:
                         print('Try again !! ')

                 if book ==5:
                     print('### Go to the Fifth floor ###,\n (where there are Cook books)')
                     Show=int(input('To view Cook books, press 1.\n To return, press 2\n'))
                     if Show ==1:
                           cursor.execute("SELECT Cook_book,Author_Cook_book,Number_of_page FROM cook ")
                           cook=cursor.fetchall()
                           for books in cook :
                              print(books)                          
                     elif Show ==2:
                         break
                     else:
                         print('Try again !! ')

                 if book ==6:
                     print('### Go to the Sixth floor ###,\n (where there are Arts books)')
                     Show=int(input('To view Arts books, press 1.\n To return, press 2\n'))
                     if Show ==1:
                           cursor.execute("SELECT Arts_book ,Author_Arts_book,Number_of_page FROM arts ")
                           arts=cursor.fetchall()
                           for books in arts :
                              print(books)
                          
                     elif Show ==2:
                         break
                     else:
                         print('Try again !! ')

            elif ans==2:
                break  
            else :
                print ('Try again !! ')

        # uuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuu
        # vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv
        # cccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccc
   elif frist_ask==6:

    import mysql.connector as MYSQL
    conn=MYSQL.connect(
    host='localhost',
    user='root',
    password='root',
    database='German' )
   
    cursor=conn.cursor()
    cursor.execute('CREATE DATABASE IF NOT EXISTS German ')
    cursor.execute('CREATE TABLE IF NOT EXISTS Scientific (id INT PRIMARY KEY AUTO_INCREMENT,Scientific_book VARCHAR(50),Author_Scientific_book VARCHAR(50),Number_of_page INT)')
    cursor.execute('CREATE TABLE IF NOT EXISTS Historical (id INT PRIMARY KEY AUTO_INCREMENT,Historical_book VARCHAR(50),Author_Historical_book VARCHAR(50),Number_of_page INT)')
    cursor.execute('CREATE TABLE IF NOT EXISTS philosophical (id INT PRIMARY KEY AUTO_INCREMENT, Philosophical_book VARCHAR(50),Author_Philosophical_book VARCHAR(50),Number_of_page INT)')
    cursor.execute('CREATE TABLE IF NOT EXISTS political (id INT PRIMARY KEY AUTO_INCREMENT,Political VARCHAR(50),Author_Political_book VARCHAR(50),Number_of_page INT)')
    cursor.execute('CREATE TABLE IF NOT EXISTS cook (id INT PRIMARY KEY AUTO_INCREMENT,Cook_book VARCHAR(50),Author_Cook_book VARCHAR(50),Number_of_page INT)')
    cursor.execute('CREATE TABLE IF NOT EXISTS arts (id INT PRIMARY KEY AUTO_INCREMENT,Arts_book VARCHAR(50),Author_Arts_book VARCHAR(50),Number_of_page INT)')
    while True:
        print ("You chouse German language books.")
        ask1=int(input("If you are worker choose (1)\nIf you are user choose (2)\n"))
        if ask1==1:
           passwor=1234
           askpassword=int(input("Enter your password\n"))
           if askpassword == passwor:
                     book=int (input('''What kind of book do you want?\n
                       Scientific books click   (1)
                       Historical books click   (2)
                       Philosophical books click(3)
                       Political books click    (4)
                       Cook books click         (5)
                       Arts books click         (6)\n
'''))
                     if book ==1:

                        ask=int(input("Enter (1) if you want add new book \nEnter (2) to view all books\nEnter (3) to remove book\n"))
                        if ask ==1:
                            name_book=input("Enter name of the book\n")
                            name_Author_book=input("Enter name of the Author\n ")
                            Number_of_page=int(input("How many pages :\n"))

                            add="INSERT INTO Scientific (Scientific_book,Author_Scientific_book,Number_of_page) VALUES (%s,%s,%s)"
                            cursor.execute(add,(name_book,name_Author_book,Number_of_page,))
                            conn.commit()
                            print ("Book added successfully!")
                        elif ask==2:
                           cursor.execute("SELECT Scientific_book,Author_Scientific_book,Number_of_page FROM Scientific ")
                           Scientific=cursor.fetchall()
                           for books in Scientific :
                              print(books)
                        elif ask==3:
                             aask=input("Name of the book you want to delete \n")
                             delete="DELETE FROM Scientific WHERE Scientific_book =%s"
                             cursor.execute(delete,(aask,))
                             print(f"{aask} is deleted ..")
                             conn.commit()

                     if book ==2:


                        ask=int(input("Enter (1) if you want add new book \nEnter (2) to view all books\nEnter (3) to remove book\n"))
                        if ask ==1:
                            name_book=input("Enter name of the book\n")
                            name_Author_book=input("Enter name of the Author\n ")
                            Number_of_page=int(input("How many pages :\n"))

                            add="INSERT INTO Historical (Historical_book,Author_Historical_book,Number_of_page) VALUES (%s,%s,%s)"
                            cursor.execute(add,(name_book,name_Author_book,Number_of_page,))
                            conn.commit()
                        elif ask==2:
                           cursor.execute("SELECT Historical_book,Author_Historical_book,Number_of_page FROM historical ")
                           Historical=cursor.fetchall()
                           for books in Historical :
                              print(books)
                        elif ask==3:
                             aask=input("Name of the book you want to delete \n")
                             delete="DELETE FROM Historical WHERE Historical_book =%s"
                             cursor.execute(delete,(aask,))
                             print(f"{aask} is deleted ..")
                             conn.commit()

                     if book ==3:


                        ask=int(input("Enter (1) if you want add new book \nEnter (2) to view all books\nEnter (3) to remove book\n"))
                        if ask ==1:
                            name_book=input("Enter name of the book\n")
                            name_Author_book=input("Enter name of the Author\n ")
                            Number_of_page=int(input("How many pages :\n"))

                            add="INSERT INTO philosophical (Philosophical_book,Author_Philosophical_book,Number_of_page) VALUES (%s,%s,%s)"
                            cursor.execute(add,(name_book,name_Author_book,Number_of_page,))
                            conn.commit()
                            print ("Book added successfully!")
                        elif ask==2:
                           cursor.execute("SELECT Philosophical_book,Author_Philosophical_book,Number_of_page FROM philosophical ")
                           Philosophical=cursor.fetchall()
                           for books in Philosophical :
                              print(books)
                        elif ask==3:
                             aask=input("Name of the book you want to delete \n")
                             delete="DELETE FROM philosophical WHERE Philosophical_book =%s"
                             cursor.execute(delete,(aask,))
                             print(f"{aask} is deleted ..")
                             conn.commit()



                     if book ==4:


                        ask=int(input("Enter (1) if you want add new book \nEnter (2) to view all books\nEnter (3) to remove book\n"))
                        if ask ==1:
                            name_book=input("Enter name of the book\n")
                            name_Author_book=input("Enter name of the Author\n ")
                            Number_of_page=int(input("How many pages :\n"))

                            add="INSERT INTO political (Political,Author_Political_book,Number_of_page) VALUES (%s,%s,%s)"
                            cursor.execute(add,(name_book,name_Author_book,Number_of_page,))
                            conn.commit()
                            print ("Book added successfully!")
                        elif ask==2:
                           cursor.execute("SELECT Political,Author_Political_book,Number_of_page FROM political ")
                           political=cursor.fetchall()
                           for books in political :
                              print(books)
                        elif ask==3:
                             aask=input("Name of the book you want to delete \n")
                             delete="DELETE FROM political WHERE Political =%s"
                             cursor.execute(delete,(aask,))
                             print(f"{aask} is deleted ..")
                             conn.commit()


                     if book ==5:


                        ask=int(input("Enter (1) if you want add new book \nEnter (2) to view all books\nEnter (3) to remove book\n"))
                        if ask ==1:
                            name_book=input("Enter name of the book\n")
                            name_Author_book=input("Enter name of the Author\n ")
                            Number_of_page=int(input("How many pages :\n"))

                            add="INSERT INTO cook (Cook_book,Author_Cook_book,Number_of_page) VALUES (%s,%s,%s)"
                            cursor.execute(add,(name_book,name_Author_book,Number_of_page,))
                            conn.commit()
                            print ("Book added successfully!")
                        elif ask==2:
                           cursor.execute("SELECT Cook_book,Author_Cook_book,Number_of_page FROM cook ")
                           cook=cursor.fetchall()
                           for books in cook :
                              print(books)
                        elif ask==3:
                             aask=input("Name of the book you want to delete \n")
                             delete="DELETE FROM cook WHERE Cook_book =%s"
                             cursor.execute(delete,(aask,))
                             print(f"{aask} is deleted ..")
                             conn.commit()

                     if book ==6:

                        ask=int(input("Enter (1) if you want add new book \nEnter (2) to view all books\nEnter (3) to remove book\n"))
                        if ask ==1:
                            name_book=input("Enter name of the book\n")
                            name_Author_book=input("Enter name of the Author\n ")
                            Number_of_page=int(input("How many pages :\n"))

                            add="INSERT INTO arts (Arts_book,Author_Arts_book,Number_of_page) VALUES (%s,%s,%s)"
                            cursor.execute(add,(name_book,name_Author_book,Number_of_page,))
                            conn.commit()
                            print ("Book added successfully!")
                        elif ask==2:
                           cursor.execute("SELECT Arts_book ,Author_Arts_book,Number_of_page FROM arts ")
                           arts=cursor.fetchall()
                           for books in arts :
                              print(books)
                        elif ask==3:
                             aask=input("Name of the book you want to delete \n")
                             delete="DELETE FROM arts WHERE Arts_book =%s"
                             cursor.execute(delete,(aask,))
                             print(f"{aask} is deleted ..")
                             conn.commit()



           elif askpassword !=passwor:
               print ("The password is wrong please Try agane ...")
# 88888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888

        elif ask1==2:
            namew=input("Please enter your name :\n")
            print(f'Welcome {namew} In my library \nYou chose books in German')
            ans=int(input('To continue, press 1.\n To return, press 2\n'))
            if ans==1:
                 print ("#### First, go to Building 4 ####")
                 book=int (input('''What kind of book do you want?\n
Scientific books click   (1)
Historical books click   (2)
Philosophical books click(3)
Political books click    (4)
Cook books click         (5)
Arts books click         (6)
\n'''))
                 if book ==1:
                     print('### Go to the first floor ###,\n (where there are scientific books)')
                     Show=int(input('To view scientific books, press 1.\n To return, press 2\n'))
                     if Show ==1:
                          cursor.execute("SELECT ID,Scientific_book,Author_Scientific_book,Number_of_page FROM Scientific ")
                          Scientific=cursor.fetchall()
                          for books in Scientific :
                              print(books) 
                          
                                                 
                     elif Show ==2:
                         break
                     else:
                         print('Try again !! ')


                 if book ==2:
                     print('### Go to the second floor ###,\n (where there are Historical books)')
                     Show=int(input('To view Historical books, press 1.\n To return, press 2\n'))
                     if Show ==1:
                          cursor.execute("SELECT Historical_book,Author_Historical_book,Number_of_page FROM historical ")
                          Historical=cursor.fetchall()
                          for books in Historical :
                              print(books)                          
                     elif Show ==2:
                         break
                     else:
                         print('Try again !! ')

                 if book ==3:
                     print('### Go to the third floor ###,\n (where there are Philosophical books)')
                     Show=int(input('To view Philosophical books, press 1.\n To return, press 2\n'))
                     if Show ==1:
                           cursor.execute("SELECT Philosophical_book,Author_Philosophical_book,Number_of_page FROM philosophical ")
                           Philosophical=cursor.fetchall()
                           for books in Philosophical :
                              print(books)                          
                     elif Show ==2:
                         break
                     else:
                         print('Try again !! ')

                 if book ==4:
                     print('### Go to the Fourth floor ###,\n (where there are Political books)')
                     Show=int(input('To view Political books, press 1.\n To return, press 2\n'))
                     if Show ==1:
                           cursor.execute("SELECT Political,Author_Political_book,Number_of_page FROM political ")
                           political=cursor.fetchall()
                           for books in political :
                              print(books)                          
                     elif Show ==2:
                         break
                     else:
                         print('Try again !! ')

                 if book ==5:
                     print('### Go to the Fifth floor ###,\n (where there are Cook books)')
                     Show=int(input('To view Cook books, press 1.\n To return, press 2\n'))
                     if Show ==1:
                           cursor.execute("SELECT Cook_book,Author_Cook_book,Number_of_page FROM cook ")
                           cook=cursor.fetchall()
                           for books in cook :
                              print(books)                          
                     elif Show ==2:
                         break
                     else:
                         print('Try again !! ')

                 if book ==6:
                     print('### Go to the Sixth floor ###,\n (where there are Arts books)')
                     Show=int(input('To view Arts books, press 1.\n To return, press 2\n'))
                     if Show ==1:
                           cursor.execute("SELECT Arts_book ,Author_Arts_book,Number_of_page FROM arts ")
                           arts=cursor.fetchall()
                           for books in arts :
                              print(books)
                          
                     elif Show ==2:
                         break
                     else:
                         print('Try again !! ')

            elif ans==2:
                break  
            else :
                print ('Try again !! ')
   elif frist_ask==7:
       break
