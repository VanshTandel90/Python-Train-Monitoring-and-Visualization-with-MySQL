# import datetime
# import calendar
import mysql.connector
import matplotlib.pyplot as plt
from mysql.connector import Error
# ###############
def database():
    connection=None
    try:
        connection=mysql.connector.connect(host='localhost',user='root',passwd='1234',
                                           database='railway_network')
        # print('Sucessfull')
    except Error as e:
        print(e)
        return
    return connection
db=database()

def get_dates(query):
    cursor=db.cursor()
    try:
        cursor.execute(query)
        # result=cursor.fetchall()
        for i in cursor:
            print(i[0])
        #print(result)
    except Error as e:
        print(e)

def  get_trains(query):
    print('---Trains Available---')
    cursor = db.cursor()
    try:
        cursor.execute(query)
        # result = cursor.fetchall()
        for i in cursor:
            print(i[0],i[1].replace(' ','_'))
    except Error as e:
        print(e)

def get_avaiable_dates(query):
    print('---Dates Available---')
    cursor = db.cursor()
    try:
        cursor.execute(query)
        # result = cursor.fetchall()
        for i in cursor:
            print(i[0],i[1],i[2])
    except Error as e:
        print(e)

def check_seats_availability(query):
    cursor = db.cursor()
    try:
        cursor.execute(query)
        # result = cursor.fetchall()
        for i in cursor:
            #print(i[0], i[1], i[2])
            print('Seats Available for train {0} on {1}: '.format(i[0],i[1]),i[2])
            if i[2]==0:
                return None
            else:
                return i[2]
    except Error as e:
        print(e)

def update_booked_tickets(trainNumber,trainDate,category):
    query='update train_status set {0}_seats_Available={0}_seats_Available-1 where trainNumber="{1}" and train_date="{2}"'.format(category,trainNumber,trainDate)
    query2='update train_status set {0}_seats_booked={0}_seats_booked+1 where trainNumber="{1}" and train_date="{2}"'.format(category,trainNumber,trainDate)
    cursor = db.cursor()
    try:
        cursor.execute(query)
        cursor.execute(query2)
        db.commit()
    except Error as e:
        print(e)

def confirmTicket(query):
    cursor = db.cursor()
    try:
        cursor.execute(query)
        db.commit()
    except Error as e:
        print(e)

def put_into_waitingList(query):
    cursor=db.cursor()
    try:
        cursor.execute(query)
        db.commit()
    except Error as e:
        print(e)

def get_waiting_list_number(query):
    cursor = db.cursor()
    try:
        cursor.execute(query)
        waiting_list_number=cursor.fetchall()
        # print(waiting_list_number)
        try:
            if waiting_list_number[0][0]>=2:
                return False
            elif waiting_list_number==[]:
                return True
            else:
                return True
        except Exception as f:
            return True
    except Error as e:
        print(e)


def book_a_ticket():
    get_trains_query = 'select tl.trainNumber, tl.trainName from trainList tl;'
    get_trains(get_trains_query)
    train_number = int(input('Train Number: '))
    get_train_dates_query = 'select * from available_days where trainNumber={0}'.format(train_number)
    get_avaiable_dates(get_train_dates_query)
    booking_date = input('Please enter the booking date in the format shown above: ')
    category = input('AC or GEN: ')
    if category.upper() == 'AC':
        category = 'AC'
        book_tickets(category, booking_date, train_number)
    elif category.upper() == 'GEN':
        category = 'GEN'
        book_tickets(category, booking_date, train_number)


    

def book_tickets(categoryy,booking_date,train_number):
    check_seat_availability_query = 'select ts.trainNumber,ts.train_date,ts.{0}_seats_AVAILABLE from train_status ts where ts.train_date="{1}" and ts.trainNumber={2}'.format(
        categoryy,booking_date, train_number)
    GEN_SEATS_AVAILABLE = check_seats_availability(check_seat_availability_query)
    name = input('Name: ')
    Age = int(input('Age: '))
    Gender = input('Gender: ')
    Address = input('Address: ')
    if GEN_SEATS_AVAILABLE:
        # No_of_tickets = 1
        ticket_status = 'Confirmed'
        booking_details_query = 'insert into passenger(trainNumber,Booking_Date,passenger_name,age,sex,address,ticket_status,category) values({0},"{1}","{2}",{3},"{4}","{5}","{6}","{7}")'.format(
            train_number, booking_date, name, Age, Gender, Address, ticket_status, categoryy)
        confirmTicket(booking_details_query)
        update_booked_tickets(train_number, booking_date, categoryy)
        print('-----------------')
        print('Ticket Confirmed.')
        print('-----------------')
    else:
        get_waiting_list_number_query = 'select count(ticket_id) from passenger where trainNumber="{0}" and booking_date="{1}" and category="{2}" and ticket_status="waiting list" group by ticket_status;'.format(
            train_number, booking_date, categoryy)
        if get_waiting_list_number(get_waiting_list_number_query):
            ticket_status = 'waiting List'
            query = 'insert into passenger(trainNumber,Booking_Date,passenger_name,age,sex,address,ticket_status,category) values({0},"{1}","{2}",{3},"{4}","{5}","{6}","{7}")'.format(
                train_number, booking_date, name, Age, Gender, Address, ticket_status, categoryy)
            put_into_waitingList(query)
            print('------------------')
            print('Ticket in Waiting.')
            print('------------------')
        else:
            print("--------------------------------------------------")
            print('Waiting List is full. So, ticket cannot be booked.')
            print("--------------------------------------------------")

def update_canceld_tickets(trainNumber,train_date,category):
    cursor=db.cursor()
    query1='update train_status set {0}_seats_booked={0}_seats_booked-1 where trainNumber="{1}" and train_date="{2}"'.format(category,trainNumber,train_date)
    query2='update train_status set {0}_seats_available={0}_seats_available+1 where trainNumber="{1}" and train_date="{2}"'.format(category,trainNumber,train_date)
    try:
        cursor.execute(query1)
        cursor.execute(query2)
        db.commit()
        return
    except Error as e:
        print(e)

def check_for_wintingList_candidates(query):
    cursor=db.cursor()
    try:
        cursor.execute(query)
        result=cursor.fetchall()
        if result[0][0]:
            return True
        else:
            return False
    except Error as E:
        print(E)

def change_from_waiting_status_to_confirm(query):
    cursor=db.cursor()
    try:
        cursor.execute(query)
        return
    except Error as E:
        pass

def cancel_tickets(ticket_id):
    cancel_ticket_query='delete from passenger where ticket_id={0};'.format(ticket_id)
    cursor=db.cursor()
    try:
        train_and_category_query='select * from passenger where ticket_id={0};'.format(ticket_id)
        cursor.execute(train_and_category_query)
        result=cursor.fetchall()
        update_canceld_tickets(result[0][1],result[0][2],result[0][8])
        cursor.execute(cancel_ticket_query)
        check_for_wintingList_candidates_query='select count(ticket_id) from passenger where ticket_status="waiting list" and trainNumber="{0}" and booking_date="{1}" and category="{2}"'.format(result[0][1],result[0][2],result[0][8])
        if check_for_wintingList_candidates(check_for_wintingList_candidates_query):
            change_from_waiting_status_to_confirm_query='update passenger p set p.ticket_status="Confirmed" where p.ticket_id=(select p.ticket_id where p.ticket_status="waiting list" and p.trainNumber="{0}" and p.booking_date="{1}" and p.category="{2}" limit 1)'.format(result[0][1],result[0][2],result[0][8])
            change_from_waiting_status_to_confirm(change_from_waiting_status_to_confirm_query)
        else:
            pass
        db.commit()
        print('-----------------------------')
        print('Ticket Cancelled Succesfully.')
        print('-----------------------------')
    except Error as e:
        print(e)

def add_train():
    # Adding a new train
            print("..................")
            print("Adding a new train")
            print("..................")
            train_number = input("Enter Train Number: ")
            train_name = input("Enter Train Name: ")
            train_source = input("Enter Train Source: ")
            train_destination = input("Enter Train Destination: ")
            ac_ticket_fare = float(input("Enter AC Ticket Fare: "))
            gen_ticket_fare = float(input("Enter General Ticket Fare: "))
            
            # Insert into trainList table
            train_list_query = "INSERT INTO trainList (trainNumber, trainName, train_source, train_destination, AC_ticket_fair, GEN_ticket_fair) VALUES ('{0}', '{1}', '{2}', '{3}', {4}, {5});".format(train_number,train_name,train_source,train_destination,ac_ticket_fare,gen_ticket_fare)
            try:
                cursor = db.cursor()
                cursor.execute(train_list_query)
                db.commit()
                print("Train added successfully to trainList.")
            except Error as e:
                print(f"Error adding train to trainList: {e}")
                return

            # Adding availability days
            print("......................................")
            print("Now, add available days for this train")
            print("......................................")
            while True:
                day_available = input("Enter Day Available: ")
                date_available = input("Enter Date Available (YYYY-MM-DD): ")
                available_days_query = f"""
                    INSERT INTO available_days (trainNumber, day_available, date_available)
                    VALUES ('{train_number}', '{day_available}', '{date_available}');
                """
                try:
                    cursor.execute(available_days_query)
                    db.commit()
                    print("Day added successfully to available_days.")
                except Error as e:
                    print(f"Error adding day to available_days: {e}")
                
                more_days = input("Do you want to add another day? (yes/no): ").strip().lower()
                if more_days != 'yes':
                    break

            # Adding train status
            print("Train status...")
            while True:
                train_date = input("Enter Train Date (YYYY-MM-DD): ")
                total_ac_seats = int(input("Enter Total AC Seats: "))
                total_gen_seats = int(input("Enter Total General Seats: "))
                
                train_status_query = "INSERT INTO train_status (trainNumber, train_date, total_AC_seats, total_GEN_seats, AC_seats_booked, GEN_seats_booked, AC_seats_available, GEN_seats_available) VALUES ('{0}', '{1}', {2}, {3}, 0, 0, {4}, {5});".format(train_number,train_date,total_ac_seats,total_gen_seats,total_ac_seats,total_gen_seats)
                try:
                    cursor.execute(train_status_query)
                    db.commit()
                    print("Train status added.")
                except Error as e:
                    print(f"Error adding train status: {e}")
                
                more_status = input("Do you want to add another status? (yes/no): ").strip().lower()
                if more_status != 'yes':
                    print("........................")
                    print("Train added successfully")
                    print("........................")
                    break


def train_list():
    query = "SELECT * FROM trainList;"
    cursor = db.cursor()
    try:
        cursor.execute(query)
        # results = cursor.fetchall()
        print("Train List Details:")
        print("TrainNumber |      TrainName       |      Source     |      Destination     | AC Fare | General Fare")
        print("-" * 100) 
        for row in cursor:
            print(f"{row[0]:<11} | {row[1]:<20} | {row[2]:<15} | {row[3]:<20} | {row[4]:<7} | {row[5]:<7}")
    except Error as e:
        print(f"Error fetching train list: {e}")

def passenger_list():
    query = "SELECT * FROM passenger;"
    cursor = db.cursor()
    try:
        cursor.execute(query)
        # results = cursor.fetchall()
        print("Passenger Details:")
        print("TicketID | TrainNumber | Name         | Age | Gender   | Address         | Status          | Category")
        print("-" * 110)
        for row in cursor:
            print(f"{row[0]:<8} | {row[1]:<11} | {row[3]:<12} | {row[4]:<3} | {row[5]:<8} | {row[6]:<15} | {row[7]:<15} | {row[8]:<10}")
    except Error as e:
        print(f"Error fetching passenger list: {e}")

def create_gender_chart():
    get_trains_query = 'select tl.trainNumber, tl.trainName from trainList tl;'
    get_trains(get_trains_query)
    train_number = input("Enter Train Number: ")
    get_train_dates_query = r'select * from available_days where trainNumber={0}'.format(train_number)
    get_avaiable_dates(get_train_dates_query)
    booking_date = input("Enter Booking Date (YYYY-MM-DD): ")
    
    gender_query = "SELECT sex, COUNT(*) FROM passenger WHERE trainNumber = '{0}' AND Booking_Date = '{1}' GROUP BY sex;".format(train_number,booking_date)

    cursor = db.cursor()
    try:
        cursor.execute(gender_query)
        results = cursor.fetchall()

        # Prepare data for the pie chart
        genders = [row[0] for row in results]
        counts = [row[1] for row in results]

        # Generate pie chart
        plt.figure(figsize=(6, 6))
        plt.pie(counts, labels=genders, autopct='%1.1f%%', startangle=90)
        plt.title(f"Gender Distribution for Train {train_number} on {booking_date}")
        plt.show()

    except Error as e:
        print(f"Error fetching gender data: {e}")

def plot_train_seat_availability():
    get_trains_query = 'select tl.trainNumber, tl.trainName from trainList tl;'
    get_trains(get_trains_query)
    train_number = input("Enter Train Number: ")
    query = f"SELECT train_date, AC_seats_available, GEN_seats_available FROM train_status WHERE trainNumber = '{train_number}';"
    cursor = db.cursor()
    try:
        cursor.execute(query)
        results = cursor.fetchall()
        
        if not results:
            print(f"No data found for Train Number: {train_number}")
            return
        
        # Prepare data for plotting
        dates = [row[0] for row in results]
        ac_seats = [row[1] for row in results]
        gen_seats = [row[2] for row in results]
        
        # Offset positions for grouped bar chart
        x = range(len(dates))
        x_ac = [pos - 0.2 for pos in x]  # Offset for AC bars
        x_gen = [pos + 0.2 for pos in x]  # Offset for GEN bars
        
        plt.figure(figsize=(6, 6))
        plt.bar(x_ac, ac_seats, width=0.4, label="AC Seats Available", color="orange")
        plt.bar(x_gen, gen_seats, width=0.4, label="GEN Seats Available", color="red")
        plt.xticks(x, dates)
        plt.xlabel("Train Date")
        plt.ylabel("Seats Available")
        plt.title(f"Seat Availability for Train Number: {train_number}")
        plt.legend()
        plt.tight_layout()
        plt.show()
        
    except Error as e:
        print(f"Error fetching seat availability: {e}")

def plot_age_distribution():
    query = "SELECT age FROM passenger;"
    cursor = db.cursor()
    try:
        cursor.execute(query)
        results = cursor.fetchall()
        if not results:
            print("No passenger data found.")
            return
        ages = [row[0] for row in results]
        plt.figure(figsize=(6, 6))
        plt.hist(ages, bins=10, color="skyblue")
        plt.xlabel("Age")
        plt.ylabel("Number of Passengers")
        plt.title("Passenger Age Distribution")
        plt.tight_layout()
        plt.show()
    except Error as e:
        print(f"Error fetching age data: {e}")

def admin():
    password = input("Enter admin password: ")
    if password != '1234':
        print("Incorrect password. Access denied.")
        return
    while True:
        print("--------------------")
        print("1: Add a new train\n2: Train List\n3: Passengers List\n4: Gender Chart\n5: Seat Availability\n6: Age Distribution\n7: Exit admin interface")
        print("--------------------")
        choice = int(input("Enter your choice: "))
        
        if choice == 1:
            add_train()
        elif choice == 2:
            train_list()
        elif choice == 3:
            passenger_list()
        elif choice == 4:
            create_gender_chart()
        elif choice == 5:
            plot_train_seat_availability()
        elif choice == 6:
            plot_age_distribution()
        elif choice == 7:
            print("Exiting admin interface.")
            break
        else:
            print("Invalid choice. Please try again.")


while True:
    Decision = int(input('1: Book a ticket\n2: Cancel Ticket\n3: Admin Interface\n4: Exit\nChoice: '))
    if Decision == 1:
        book_a_ticket()
    elif Decision == 2:
        ticket_id = input('Enter Ticket Id: ')
        cancel_tickets(ticket_id)
    elif Decision == 3:
        admin() 
    elif Decision == 4:
        print("Goodbye!!!")
        break
    else:
        print("Invalid choice. Please try again.")




# while True:
#     Decision = int(input('1: Book a ticket\n2: Cancel Ticket\n3: Exit\nChoice: '))
#     if Decision == 1:
#         get_trains_query = 'select tl.trainNumber, tl.trainName from trainList tl;'
#         get_trains(db_connection, get_trains_query)
#         train_number = int(input('Train Number: '))
#         get_train_dates_query = r'select * from available_days where trainNumber={0}'.format(train_number)
#         get_avaiable_dates(db_connection, get_train_dates_query)
#         # Booking and category
#         booking_date = input('Please enter the booking date in the format shown above: ')
#         category = input('AC or GEN: ')
#         if category.upper() == 'AC':
#             category = 'AC'
#             book_tickets(category)
#         elif category.upper() == 'GEN':
#             category = 'GEN'
#             book_tickets(category)
#         print('-----------------')
#         print('Ticket Confirmed.')
#         print('-----------------')
#     elif Decision == 2:
#         ticket_id = input('Enter Ticket Id: ')
#         cancel_tickets(db_connection, ticket_id)
#     elif Decision == 3:
#         print("Thank you!!! Please do visit again...")
#         break
#     else:
#         print("Invalid choice. Please try again.")



#matplotlib , add a tran , if else loop page at the end
# admin ma tables show karvani methods ne more matplotplib.pyplot