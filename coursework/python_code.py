from datetime import date
import sqlite3
conn = sqlite3.connect("cinema.db")
import os
print("Database location:", os.path.abspath("cinema.db"))
cursor = conn.cursor()
available_tickets= 100
ticket_price = 10.99
tickets_remaining = 0 
tickets_Sold = 0 

# defines the sign_up function
def sign_up():
    # Repeats the registration process until the user successfully creates an account
    while True:
        # request the customer's username and password
        username = input("Enter a username: ")
        password = input("Enter a password: ")
        confirm_password = input("Confirm your password: ")
        # checks if the username and password fields are incomplete and prompts the user to fill them in if they are
        if username == "" or password == "":
            print("Please complete all fields.\n")
            continue

        # checks if the confirm password  and password field matches
        if password != confirm_password:
            print("Passwords do not match.\n")
            continue

        # Uses an SQL query to check if the username already exists in the customers table.
        # for an existing account with the entered username.
        cursor.execute(
            "SELECT * FROM Customers WHERE username = ?",
            (username,)
        )
        result = cursor.fetchone()
        # checks whether the matching username record exists in the database.
        #  if the username already exists, the registration is rejected and the user must try again.
        if result:
            print("Username already exists.\n")
            continue

        # executes an insert statement to add the new user's details to the customers to the relevant fields.
        # username and passoword into the corresponding fields in the customer's table.
        cursor.execute(
            "INSERT INTO Customers (username, password) VALUES (?, ?)",
            (username, password)
        )
        
        # commits the transcation to the database to save the new user's credentails.
        conn.commit()
        # displays a confirmation message to the user indicating that the account has been created.
        print("Account created successfully!")
        # exist the registration loop and proceeed to the next step in the program
        break
# sign_up()
# defining the log in function
def log_in():
    # repeat the login process until the user successfully logins with valid details 
    while True:
        # request username and passoword input from the user so that they can be checked against the database.
        username = input("Enter your username: ")
        password = input("Enter your password: ")
        # executs an select SQL query to search the customer table for a record that matches the users input above.
        cursor.execute(
            "SELECT * FROM Customers WHERE username = ? AND password = ?",
            (username, password)
        )
        # checks whether the sql query returned a matching customer record
        if cursor.fetchone():
            print("Login successful!")
            return username
        # if no matching customer record is found,the user will be informed to reenter their details again 
        else:
            print("Invalid username or password. Please try again.\n")
# calls the log_in function and stores the username returned aftr a successfull login in the logged_in_user variable.
logged_in_user = log_in()
# defining the movie selection with a parameter of the variable username 
def choose_movie(username):
    while True:
        try:
            # requests the customer's preferred genre of movie and converts in the input to lowercase.
            genre = input("Enter genre (comedy, action, horror, sci-fi, thriller): ").lower()
            # checks whether the input of the entered genre matches one of the  available movie genres.
            if genre in ["comedy", "action", "horror", "sci-fi", "thriller"]:
                    break
            # if the entered genre does not match any of the available five genres, the  user will be asked to reenter the genre again
            else:   
                    print("Invalid genre. Try again.")
        # handles a ValueError if  the customer enters an invalid data type  and displays an error message asking them to try again.
        except ValueError:
            print("Invalid input. Please enter a valid genre.")
    # executes an SQL query to retrieve he movie details from the movies table by using the selected genre 
    cursor.execute("""
        SELECT Title, Genre, AgeRating, Duration, Description, FilmID
        FROM Films
        WHERE Genre = ?
    """, (genre.title(),))
    # retrieves all the movie records returned by the SQL query  and stores them in the movies variable.
    movies = cursor.fetchall()
    # loops through the retrieved movie records and assigns each move an index number
    for i, movie in enumerate(movies):
        print()
        # displays each movie's index number,title,genre, age rating,duration and description
        print("Movie number:", i)
        print("Title:", movie[0])
        print("Genre:", movie[1])
        print("Rating:", movie[2])
        print("Duration:", movie[3], "minutes")
        print("Description:", movie[4])
    
    # repeats the movie selection process until the customer enters a valid movie number
    while True:
        try:
            movie_selection = int(input("Select movie number: "))
            # checks whether the selected movie number is within the  range of available movie indexes 
            if 0 <= movie_selection < len(movies):
                break
            # displays an error message if the customer enters invalid movie outside the available range.
            print("Invalid selection.")
        # handles non-numeric input asks the user to enter a valid movie number
        except ValueError:
            print("Please enter a valid movie number.")
    # retrieves the selected movie's title and FilmID using the customer's chosen movie index
    selected_movie = movies[movie_selection][0]
    film_id = movies[movie_selection][5]
    #  displays a confirmation message using teh customer's username and  selected movie title.
    print(f"Thank you {username} for selecting {selected_movie}.")
    # returns the selected movie's  FilmID and title to the main program
    return film_id,selected_movie
# calls the choose_movie() and passes  the logged-in customer's  username into the function.
movie_id, selected_movie = choose_movie(logged_in_user)
print(movie_id)
# defines a function that allows the customer to select a screening for their chosen movie 
def choose_screening(movie_id):
    # Executes an SQL query to retrieve screening details with the selected movie's FilmID.
    cursor.execute("""
        SELECT ScreeningID, ScreeningDate, ScreeningTime, ScreenNumber
        FROM Screenings
        WHERE FilmID = ?
    """, (movie_id,))
    # retrieves all screening records returned by the SQL query and stores them in the screening variable
    screenings = cursor.fetchall()
    #  checks whether any screenings  are available for the selected movie.
    if len(screenings) == 0:
        print("No screenings available.")
    # returns None to indicated that no screenings are available for the selected movie.
        return None
    # loops through the available screenings and assigns each screening an index number
    for i, screening in enumerate(screenings):
        # prints each screening's index number,date,time and screen number
        print(f"\n{i}")

        print("Date:", screening[1])
        print("Time:", screening[2])
        print("Screen:", screening[3])
    # repeats the screening selection process until the customer enters a valid screening number
    while True:
        try:
            # request the customer to enter the index number
            choice = int(input("Select a screening: "))
            # check whether the selected screening number is within the range of available screening indexes
            if 0 <= choice < len(screenings):
                # returns the actual ScreeningID of the selected screening to main program.
                return int(screenings[choice][0])
                # Displays an error message if the customer selects an unavailable screening number.
            else:
                print("Invalid selection.")
        # handles non-numeric input and asks the customer to enter a valid screening number
        except ValueError:
            print("Please enter a number.")
            
screen_id = choose_screening(movie_id)

if screen_id is None:
    conn.close()
    raise SystemExit
def choose_seats(screen_id):
    global tickets_Sold 




    # Retrieve all available seats for the selected screening.
    # ordering them by seat number.
    cursor.execute("""
        SELECT seatnumber
        FROM Seats
        WHERE screeningID = ?
        AND isavailable = TRUE
        ORDER BY seatnumber ASC
    """, (screen_id,))
    # retreve all available  seats and store them in a variable 
    available_seats = cursor.fetchall()
    # Check whether any seats are available for the selected screening.
    #  If no seats are available,display a message and exit the function 
    if not available_seats:
        print("There are no seats available for this screening.")
        return None
    # display all available seats so the customer can select
    # which seats they want to book
    print("\nAvailable seats:")
    print(available_seats)
    # Repeat until the correct number of tickets has been inputted
    # Ask the customer how many tickets they want and validate each selection 
    # The number of tickets should not exceed available seats and is positive and numeric.
    while True:
        try:
            number_of_tickets = int(input("How many tickets would you like? "))

            if 0 < number_of_tickets <= len(available_seats):
                break

            print(f"Please enter a number between 1 and {len(available_seats)}.")

        except ValueError:
            print("Please enter a valid number.")
    # calcualte the total booking price using the ticket price
    # and the number of tickets required
    # display the price per ticket and and total price.
    total_price = ticket_price * number_of_tickets
    tickets_remaining = available_tickets - number_of_tickets
    tickets_Sold = tickets_Sold + number_of_tickets
    print(tickets_Sold)
    print(f"\nPrice per ticket: £{ticket_price:.2f}")
    print(f"Total price: £{total_price:.2f}")
    # creating an empty list to store the seats selected by the customer
    selected_seats = []
    # repeat the selection process for the number of tickets requested 
    for i in range(number_of_tickets):
        while True:
            # ask the customer to select a seat and convert the input to uppercase.
            # Check whether the seat selected is unavailable to prevent double booking
            seat_choice = input(f"Choose seat {i+1}: ").upper()

            if seat_choice in [seat[1] for seat in selected_seats]:
                print("You have already selected that seat.")
                continue
            # check the database to verify that the selected seats exists
            # for the selected screening is available
            cursor.execute("""
                SELECT seatID, isavailable
                FROM Seats
                WHERE screeningID = ?
                AND seatnumber = ?
                AND isavailable = TRUE
            """, (screen_id, seat_choice))
            # retrieve the seat ID  the availiability and store in a variable
            seat = cursor.fetchone()
            # Check whether the selected seat was found in the databse 
            # if it was not found,ask the customer to choose again.
            # Store the seat ID and seat number once a valid seat is selected.
            if seat is None:
                print("Seat does not exist.")
                continue

            if not seat[1]:
                print("That seat is already booked.")
                continue

            selected_seats.append((seat[0], seat_choice))
            break
    # asking the customer to confirm to confirm their selected seats.
    # Convert the response to uppercase and advance with the booking only if the customer enters Y
    confirm = input("Confirm booking? (Y/N): ").upper()

    if confirm == "Y":
        # Recheck the availaibility of every selected seat in the database 
        # before confirming the booking
        # This helps detect seats that have become unavailable.
        for seat in selected_seats:
                cursor.execute("""
                SELECT isavailable
                FROM Seats
                WHERE seatID = ?
                """, (seat[0],))
                result = cursor.fetchone()
                # check whether the selected seat still exists and remains available
                # If it has become unavailable,inform the customer and cancel the current booking attempt
                if result is None:
                    print("Seat not found.")
                    return None
        
                if result[0] == False:
                    print(f"Seat {seat[1]} has just been booked by another customer.")
                    print("Please choose your seats again.")
                    return None 
        # Update the database to mark all selected seats as unavaialble
        # Commit the changes to save the updated seat availability
        for seat in selected_seats:

            cursor.execute("""
                UPDATE Seats
                SET isavailable = FALSE
                WHERE seatID = ?
            """, (seat[0],))

        conn.commit()
        # return the selected seats,number of tickets and total price  
        # so they can be used by the booking process
        return selected_seats, number_of_tickets, total_price
    # If the customer doesn't confirm the booking, display a cancellation message.
    else: 
        print("Booking cancelled.")


Seats_choosen = choose_seats(screen_id)
if Seats_choosen is None:
    conn.close()
    raise SystemExit
booking_details = {
            "customer": logged_in_user,
            "movie": selected_movie,
            "screening": screen_id,
            "number_of_tickets": Seats_choosen[1],
            "seats": [seat[1] for seat in Seats_choosen[0]],
            "total_price": Seats_choosen[2]
        }

    
print("Booking confirmed!")
print("Customer:", booking_details["customer"])
print("Movie:", booking_details["movie"])
print("Screening:", booking_details["screening"])
print("Number of tickets:", booking_details["number_of_tickets"])
print("Seats:", ", ".join(booking_details["seats"]))
print(f"Total price: £{booking_details['total_price']:.2f}")



def make_booking(customerID, screen_ID, number_of_tickets, total_price):
    # Get the current date for the booking 
    booking_date = date.today()
    # Insert the customer's booking details into the Bookings table
    cursor.execute("""
        INSERT INTO bookings
        (customerID, screeningID, bookingDate,
         NumberOfTickets, TotalPrice)
        VALUES (?, ?, ?, ?, ?)
    """, (
        customerID,
        screen_ID,
        booking_date,
        number_of_tickets,
        total_price
    ))
    # save the new booking record to the database
    conn.commit()
    # Retrieve and return the ID of the newly created booking
    booking_id = cursor.lastrowid
    return booking_id
bookingID = make_booking(logged_in_user, screen_id, Seats_choosen[1], Seats_choosen[2])
def add_booking_seats(bookingID, selected_seats):
    # loop through each seat selected by the customer 
    for seat in selected_seats:
        # insert the booking ID and seat ID into the BookingSeats tab;le
        cursor.execute("""
            INSERT INTO BookingSeats
            (bookingID, seatID)
            VALUES (?, ?)
        """, (bookingID, seat[0]))
        # Saves the changes to the datbase 
        conn.commit()
add_booking_seats (bookingID, Seats_choosen[0])
    # for row in range(10):
    #    for col in range(10):
    #        [row][col] = 0
    # while True:
    #     num_tickets = int(input("Enter number of tickets: "))
    #     sold_tickets = sold_tickets + num_tickets
    #     print(sold_tickets)
    #     if 0 < num_tickets < (max_tickets - sold_tickets):
    #         break
    #     else:
    #         print("Not enough tickets available or invalid.")
    # cost_price = num_tickets * TICKET_PRICE
    # if genre == "comedy":
    #     print(comedy_movies)
    #     while True:
    #         movie_selection = int(input("Select movie (0-3): "))
    #         if 0 <= movie_selection < 4:
    #             break
    #         print("Invalid selection.")
    #     comedy_tickets[movie_selection] = comedy_tickets[movie_selection] + num_tickets
    #     tickets_available = max_tickets - sold_tickets
    #     print(f"Thank you {name} for selecting {comedy_movies[movie_selection]}, total price is £{cost_price:.2f}")
    # elif genre == "action":
    #     print(action_movies)
    #     while True:
    #         movie_selection = int(input("Select movie (0-3): "))
    #         if 0 <= movie_selection < 4:
    #             break
    #         print("Invalid selection.")
    #     action_tickets[movie_selection] = action_tickets[movie_selection] + num_tickets
    #     tickets_available = max_tickets - sold_tickets
    #     print(f"Thank you {name} for selecting {action_movies[movie_selection]}, total price is £{cost_price:.2f}")
    # elif genre == "horror":
    #     print(horror_movies)
    #     while True:
    #         movie_selection = int(input("Select movie (0-3):"))
    #         if 0 <= movie_selection < 4:
    #             break
    #         print("Invalid selection.")
    #     horror_tickets[movie_selection] = horror_tickets[movie_selection] + num_tickets
    #     tickets_available = max_tickets - sold_tickets
    #     print(f"Thank you {name} for selecting {horror_movies[movie_selection]}, total price is £{cost_price:.2f}")
    # elif genre == "sci-fi":
    #     print(sci_fi_movies)
    #     while True:
    #         movie_selection = int(input("Select movie (0-3): "))
    #         if 0 <= movie_selection < 4:
    #             break
    #         print("Invalid selection.")
    #     sci_fi_tickets[movie_selection] = sci_fi_tickets[movie_selection] + num_tickets
    #     tickets_available = max_tickets - sold_tickets
    #     print(f"Thank you {name} for selecting {sci_fi_movies[movie_selection]}, total price is £{cost_price:.2f}")
    # elif genre == "thriller":
    #     print(thriller_movies)
    #     while True:
    #         movie_selection = int(input("Select movie (0-3): "))
    #         if 0 <= movie_selection < 4:
    #             break
    #         print("Invalid selection.")
    #     thriller_tickets[movie_selection] = thriller_tickets[movie_selection] + num_tickets
    #     tickets_available = max_tickets - sold_tickets
    #     print(f"Thank you {name} for selecting {thriller_movies[movie_selection]}, total price is £{cost_price:.2f}")
    #     print(tickets_available)
    # if tickets_available == 0:
    #     print("There are no more tickets available")
    #     break
    # else:
    #     print("There are", tickets_available, "tickets available")