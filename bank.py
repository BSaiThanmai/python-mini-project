import mysql.connector

# DATABASE CONNECTION
con = mysql.connector.connect(
    host='localhost',
    user='root',
    password='12345',
    database='bankdb'
)

crsr = con.cursor()

# CREATE DATABASE IF NOT EXISTS
crsr.execute("CREATE DATABASE IF NOT EXISTS bank_db")

# USE DATABASE
crsr.execute("USE bank_db")

# CREATE TABLE IF NOT EXISTS
create_table_query = """
CREATE TABLE IF NOT EXISTS ACCOUNTS (
    ACC_NO INT AUTO_INCREMENT PRIMARY KEY,
    NAME VARCHAR(100) NOT NULL,
    BALANCE FLOAT NOT NULL
)
"""

crsr.execute(create_table_query)
con.commit()

if con.is_connected():
    print('Connected to MySQL Successfully..!')


# CREATE ACCOUNT
def create_account():
    name = input('Enter your Name: ')
    balance = float(input('Enter Initial Balance: '))

    query = """
                INSERT INTO ACCOUNTS(NAME, BALANCE)
                VALUES(%s, %s)
            """

    crsr.execute(query, (name, balance))
    con.commit()

    print('Account Created Successfully..!')


# DEPOSIT MONEY
def deposit():
    acc_no = int(input('Enter your Account Number: '))
    amount = float(input('Enter Deposit Amount: '))

    if amount <= 0:
        print('Enter Valid Amount!')
        return

    query = """
                UPDATE ACCOUNTS
                SET BALANCE = BALANCE + %s
                WHERE ACC_NO = %s
            """

    crsr.execute(query, (amount, acc_no))

    if crsr.rowcount > 0:
        con.commit()
        print('Amount Credited Successfully..!')
    else:
        print('Account Not Found!')


# WITHDRAW MONEY
def withdraw():
    acc_no = int(input('Enter your Account Number: '))
    amount = float(input('Enter Withdraw Amount: '))

    query = """
                SELECT BALANCE
                FROM ACCOUNTS
                WHERE ACC_NO = %s
            """

    crsr.execute(query, (acc_no,))
    result = crsr.fetchone()

    if result is not None:
        balance = result[0]

        if amount <= 0:
            print('Enter Valid Amount!')

        elif balance >= amount:
            query1 = """
                        UPDATE ACCOUNTS
                        SET BALANCE = BALANCE - %s
                        WHERE ACC_NO = %s
                     """

            crsr.execute(query1, (amount, acc_no))
            con.commit()

            print('Amount Debited Successfully..!')

        else:
            print('Insufficient Balance!')

    else:
        print('Account Not Found!')


# CHECK BALANCE
def check_balance():
    acc_no = int(input('Enter your Account Number: '))

    query = """
                SELECT *
                FROM ACCOUNTS
                WHERE ACC_NO = %s
            """

    crsr.execute(query, (acc_no,))
    result = crsr.fetchone()

    if result is not None:
        print('\n------- ACCOUNT DETAILS -------')
        print('Account Number :', result[0])
        print('Customer Name  :', result[1])
        print('Balance        :', result[2])
        print('-------------------------------')

    else:
        print('Account Not Found!')


# MONEY TRANSFER
def money_transfer():
    sender = int(input("Enter Sender's Account Number: "))
    receiver = int(input("Enter Receiver's Account Number: "))
    amount = float(input('Enter Amount: '))

    if amount <= 0:
        print('Enter Valid Amount!')
        return

    # CHECK SENDER ACCOUNT
    sender_query = """
                        SELECT BALANCE
                        FROM ACCOUNTS
                        WHERE ACC_NO = %s
                   """

    crsr.execute(sender_query, (sender,))
    sender_data = crsr.fetchone()

    if sender_data is None:
        print('Sender Account Not Found!')
        return

    # CHECK RECEIVER ACCOUNT
    receiver_query = """
                        SELECT *
                        FROM ACCOUNTS
                        WHERE ACC_NO = %s
                     """

    crsr.execute(receiver_query, (receiver,))
    receiver_data = crsr.fetchone()

    if receiver_data is None:
        print('Receiver Account Not Found!')
        return

    sender_balance = sender_data[0]

    if sender_balance < amount:
        print('Insufficient Balance!')
        return

    try:
        # DEBIT SENDER
        query1 = """
                    UPDATE ACCOUNTS
                    SET BALANCE = BALANCE - %s
                    WHERE ACC_NO = %s
                 """

        crsr.execute(query1, (amount, sender))

        # CREDIT RECEIVER
        query2 = """
                    UPDATE ACCOUNTS
                    SET BALANCE = BALANCE + %s
                    WHERE ACC_NO = %s
                 """

        crsr.execute(query2, (amount, receiver))

        con.commit()

        print('Money Transferred Successfully..!')

    except Exception as e:
        con.rollback()
        print('Transaction Failed!')
        print(e)


# DELETE ACCOUNT
def delete_account():
    acc_no = int(input('Enter your Account Number: '))

    query = """
                DELETE FROM ACCOUNTS
                WHERE ACC_NO = %s
            """

    crsr.execute(query, (acc_no,))

    if crsr.rowcount > 0:
        con.commit()
        print('Account Deleted Successfully..!')

    else:
        print('Account Not Found!')


# VIEW ALL ACCOUNTS
def view_all_accounts():
    query = "SELECT * FROM ACCOUNTS"

    crsr.execute(query)
    rows = crsr.fetchall()

    if len(rows) == 0:
        print('No Accounts Found!')
        return

    print('\n<----- ALL ACCOUNT DETAILS ----->')

    for row in rows:
        print('\nAccount Number :', row[0])
        print('Customer Name  :', row[1])
        print('Balance        :', row[2])
        print('-------------------------------')


# MAIN PROGRAM
print('\n<========== BANK MANAGEMENT SYSTEM ==========>')

while True:

    print('\n1. CREATE ACCOUNT')
    print('2. DEPOSIT AMOUNT')
    print('3. WITHDRAW AMOUNT')
    print('4. CHECK BALANCE')
    print('5. MONEY TRANSFER')
    print('6. DELETE ACCOUNT')
    print('7. VIEW ALL ACCOUNTS')
    print('8. EXIT FROM APP')

    try:
        choice = int(input('\nEnter your Choice: '))

        match choice:

            case 1:
                create_account()

            case 2:
                deposit()

            case 3:
                withdraw()

            case 4:
                check_balance()

            case 5:
                money_transfer()

            case 6:
                delete_account()

            case 7:
                view_all_accounts()

            case 8:
                print('\nTHANK YOU, VISIT AGAIN..!')
                break

            case _:
                print('Invalid Choice!')

    except ValueError:
        print('Please Enter Numbers Only!')

    except Exception as e:
        print('Error:', e)

# CLOSE CONNECTION
crsr.close()
con.close()

print('Database Connection Closed!')