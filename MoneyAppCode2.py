# Project Name   : Money Management App
# Made by           : MS Ananya
# session              : 2021-22

import mysql.connector
import datetime

def database_connect():             # establishes connection to database
  global conn
  global cursor
  conn = mysql.connector.connect(
        host='localhost', database='moneyapp', user='root', password='root')
  cursor = conn.cursor()

def database_close():             # closes connection to database
  conn.close()

def wait_userinput():          # default procedure for awaiting user input, called upon at the end of each major procedure 
  wait = input('\nPress Enter key to continue....')

def invalid_choice(n):
    if choice not in range(1,n+1):
      print("Invalid choice!")
      wait_userinput()
      
def app():          # app details and version 
    print('\n',' '*69, 'MoneyApp: Ver 1.0.0 21 Feb 22','\n',' '*69, '.'*68,'\n',' '*38,"used to analyse one's spending habits over categories and timeline")
    main_menu()
    
def main_menu():         #shows all sub-menus available in MoneyApp 
    global choice
    while True:
        print('\n','_'*120,'\n','#'*35,' Main Menu', '#'*35,'\n','\n','1.  Categories','\n','2.  Transactions','\n','3.  Reports','\n','4.  Exit''\n',)
        choice = int(input('Enter your choice ...: '))
        invalid_choice(5)
        if choice ==1:
          category_menu()
        if choice ==2 :
          transaction_menu()   
        if choice == 3:
          report_menu()
        if choice ==4:
          break

def get_catName(id):            # returns name of category given c_id
  database_connect()  
  sql ='select name from category where c_id = %s;'
  val = (id,)
  cursor.execute(sql, val)
  result = cursor.fetchone()
  database_close()
  if result != None:
    return result[0]
  else:
    return 0

def Cat_id():             #checks if the input category id is valid
  global catID
  global cat
  print()
  catID = input('Enter category ID :')
  cat = get_catName(catID)
  if cat == 0:
    print("Category not found in database")
    print("Would you like to see Category List for category id?")
    confirm_cat()
    if opt=='yes':
      print('\n',"CATEGORY LIST",'\n','_'*15,'\n','\n',)
      category_list()
      print('_'*15,'\n',)
      stack=[]
      catID = input('Enter category ID :')
      stack.append(catID)
      if stack==['']:
        i=1
        while i < 2:
          if stack == [''] :
            print("Category ID cannot be empty!")
            catID = input('Enter Category ID :')
            stack.append(catID)
            i += 1
            if stack == ['', ''] :
              print("Invalid Category ID!")
            else:
               cat = get_catName(catID)
      else:
        cat = get_catName(catID)

def confirm_cat():           # confirms category
  global opt
  opt = input('Want  to proceed (yes/no): ')
  opt=opt.lower()
  if opt == 'no':
    wait_userinput()
  elif opt!= 'yes' and opt!= 'no':
   print("Wrong input")
   wait_userinput()

def category_menu():            # shows all options available to deal with category
  while True:
    print('\n','.'*41,'CATEGORY MENU','.'*41,'\n','\n',"Category List",'\n','_'*62)
    category_list()
    print('_'*62,'\n','\n',"1.  View Category Details",'\n',"2.  Add Category",'\n',"3.  Edit Category ",'\n',"4.  Delete Category",'\n',"5.  Back to Main Menu"'\n',)
    choice = int(input('Enter your choice ...: '))
    invalid_choice(6)
    if choice == 1:
      category_details()
    if choice == 2:
      new_category()
    if choice ==3:
      edit_category()
    if choice ==4 :
      del_category()
    if choice == 5:        
      break

def category_list():             # List of all categories in database
  database_connect()
  sql ='select c_id, name from category;'    
  cursor.execute(sql)
  results = cursor.fetchall()
  database_close()
  for result in results:
    print(str(result[0]) + ".", str(result[1]))
 
def category_details():          # Detailted description of category
  Cat_id()
  if cat != 0:
    database_connect()
    sql ='select description from category where c_id = %s;'
    val = (catID,)
    cursor.execute(sql, val)
    result = cursor.fetchone()
    database_close()
    name = get_catName(catID)
    tup=('',)
    if result != tup:
      for i in result:
        print(name, end='-')
        print(i, sep=',')
    else:
      print("No description for this category")
    wait_userinput()

def new_category():          # adds new category to database
  print()
  stack=[]
  catID = input('Enter Name :')
  stack.append(catID)
  if stack == [''] :
    i = 1
    while i < 2:
      if stack == [''] :
        print("Category name cannot be empty!")
        catID = input('Enter Category Name :')
        stack.append(catID)
        i += 1
        if stack == ['', ''] :
          print("Invalid Category Name!")
        else:
            continue
  if stack != [''] and stack !=['', '']:
    desc = input('Enter description : ')
    database_connect()        
    sql = 'insert into category(name,description) values ( "' + catID +'","'+ desc+'");'    
    cursor.execute(sql)
    database_close()
    print('\nNew category added successfully')
    wait_userinput()
          
def edit_category():        # edits category in database
  Cat_id()
  if cat != 0:
    print('Editing for category: ' + cat + '\n')
    confirm_cat()
    if opt=='yes':
      newname = input('Enter New Name :')
      newdesc = input('Enter New Description : ')
      sql= 'Update category set name = %s, description = %s where c_id = %s;'
      val= (newname, newdesc, catID)
      database_connect()
      cursor.execute(sql, val)
      database_close()
      print('\nCategory edited successfully')
      wait_userinput()

def del_category():            # deletes category in database
  Cat_id()
  if cat != 0:
    print('deleting category: ' + cat + '\n')  
    confirm_cat()
    if opt=='yes':
      database_connect()         
      sql = "DELETE from category WHERE c_id = %s;"
      val = (catID,)   
      cursor.execute(sql, val)
      database_close()
      print('\nCategory deleted successfully')
      wait_userinput()

def trans_id():          # input correction
    global t_id
    t_id= input("Enter transaction id  : ")
    l=list(t_id)
    if l==[]:
      i=1
      while i < 2:
        if l== [] :
            print("Transaction id cannot be empty!")
            t_id = input('Enter transaction id :')
            l.append(amt)
            i += 1
            if l== [''] :
              print("Invalid Transaction id!")
        else:
            continue
      if l !=[] and l != ['']:
        database_connect()

def tid_NotFound():             # checks if input t_id is valid
      global resultt
      database_connect()
      sql ='select amount from transaction where tid = %s;'
      val = (t_id,)
      cursor.execute(sql, val)
      resultt = cursor.fetchone()
      if resultt != None:
          database_connect()
      else:
          print("Invalid transaction id")
          wait_userinput()

def amt():                         # input correction
    global amount
    amount = input('Enter amount :')
    l=list(amount)
    if l==[]:
      i=1
      while i < 2:
        if l== [] :
          print("amount cannot be empty!")
          amt = input('Enter Amount :')
          l.append(amt)
          i += 1
          if l== [''] :
            print("Invalid Amount!")
          else:
             continue
    if l !=[] and l != ['']:
        database_connect()
        sql ='select amount from transaction where tid = %s;'
        val = (t_id,)
        cursor.execute(sql, val)
        result = cursor.fetchone()
        if result != None:
            database_connect()
        else:
          print("Invalid transaction id")
          wait_userinput()

def transaction_menu():           #shows options available to deal with transactions
  while True:
    print('\n','.'*41,'TRANSACTION MENU','.'*41,'\n','\n',"1.  Add Transaction",'\n',"2.  Edit Transaction",'\n',"3.  Delete Transaction",'\n','4.  Back to Main Menu','\n','\n',)
    choice = int(input('Enter your choice ...: '))
    invalid_choice(5)
    if choice == 1:
      new_transaction()
    elif choice == 2:
      edit_transaction()
    elif choice == 3:
      del_transaction()
    elif choice == 4:
      break 

def new_transaction():            # adds new transaction to database  
    Cat_id()
    if cat != 0:
        print('Enter new transaction for category: ' + cat + '\n')
        confirm_cat()
        if opt=='yes':
            dt = input('Enter Date of Transaction (in YYYY-MM-DD) :')
            amt()
            sql = 'insert into transaction(amount,c_id,dot) values(' + \
                  amount + ','+catID+',"'+str(dt)+'");'
            database_connect()
            cursor.execute(sql)
            database_close()
            print('\nNew transaction added')
            wait_userinput()

def transaction_list():             # shows  all transactions for given c_id  
    database_connect()      
    sql ='select * from transaction where c_id ='+catID+' order by dot;'
    cursor.execute(sql)
    results = cursor.fetchall()    
    database_close()
    print('\n',' '*25,"CATEGORY", cat.upper(),'\n',' '*23,"TRANSACTION DETAILS",'\n','-'*60,'\n','    t_id    ','|','            Date         ','|', '     Amount     ','\n','-'*60,'\n',)
    for result in results:
      print('     ',result[0],'     ','|','   ',result[1], '    ','|','  ',result[2])
    print('-'*60)

def edit_transaction():                 # edits transaction given c_id  and dot
  Cat_id()
  if cat != 0:
    print('Edit transaction for category: ' + cat + '\n')
    confirm_cat()
    if opt=='yes':
      transaction_list()
      print()
      trans_id()
      tid_NotFound()
      if resultt != None:
          amt()
          database_connect()
          dt = input('Enter Date of Transaction (in YYYY-MM-DD) :')
          sql = ' Update transaction set amount = %s,  dot= %s where (tid=  %s  and c_id= %s) ;'
          val=(amount,dt,t_id,catID,)
          cursor.execute(sql,val)
          database_close()
          print('\n Transaction edited successfully')
          wait_userinput()

def del_transaction():           # deletes transaction given c_id  and dot
  Cat_id()
  if cat != 0:
    print('Delete transaction for category: ' + cat + '\n')
    confirm_cat()
    if opt=='yes':
      transaction_list()
      print()
      trans_id()
      tid_NotFound()
      database_connect()
      if resultt != None:
          sql = ' Delete from transaction where (tid= %s  and c_id= %s) ;'
          val=(t_id,catID,)
          cursor.execute(sql,val)
          database_close()
          print('\n Transaction deleted successfully')
          wait_userinput()

def report_menu():              #shows all options available to analyse spending habits
  while True:
    print('\n','.'*41,'REPORT MENU','.'*41,'\n','\n',"1.  Daily Report",'\n',"2.  Monthly Report",'\n','3.  Back to Main Menu''\n','\n',)
    choice = int(input('Enter your choice ...: '))
    invalid_choice(4)
    if choice == 1:
      daily_report()
    elif choice == 2:
      MonthCat_report()  
    elif choice == 3:        
      break

def daily_report():           # details of daily transactions for selected category
  Cat_id()
  if cat != 0:
    print('Generating report for category: ' + cat + '\n')
    confirm_cat()
    if opt=='yes':
      database_connect()      
      sql ='select * from transaction where c_id ='+catID+' order by dot;'      
      cursor.execute(sql)
      results = cursor.fetchall()    
      database_close()
      print('\n',' '*25,"CATEGORY", cat.upper(),'\n',' '*31,"DAILY REPORT",'\n','-'*60,'\n','            Date         ','|', '     Amount     ','\n','-'*60)
      for result in results:
        print('   ',result[1], '    ','|','  ',result[2])
      print('-'*60)
      wait_userinput()

def MonthCat_report():             # Summary of amount spend for selected category grouped by Month
  Cat_id()
  if cat != 0:
    print('Generating report for category: ' + cat + '\n')
    confirm_cat()
    if opt=='yes':
      database_connect()    
      sql ='select c_id, EXTRACT(month FROM dot) AS month, SUM(amount) as amo from transaction where c_id=%s Group By c_id, \
          EXTRACT(month FROM dot) ORDER BY month;'
      val = (catID,)   
      cursor.execute(sql, val)
      results = cursor.fetchall()
      print('\n',' '*25,"CATEGORY", cat.upper(),'\n',' '*29,"MONTHLY REPORT",'\n','-'*60,'\n','       Month        ','|', '    Amount','\n','-'*60) 
      for result in results:
        month = datetime.date(1900, result[1], 1).strftime('%b')
        print('         ',month,'         ', '        ',result[2])
      print('-'*60)
      wait_userinput()

if __name__ == "__main__":
  app()
