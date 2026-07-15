from movies import *
from ticket_printer import *



movie_dict={}
movie_list=[]
def movie_list_c():
    for movie in movies_db:
        movie_list.append(movie)





def display_movies():
    for i in movie_list:
        print(f"{movie_list.index(i)+1}. {i} : {movies_db[i]['price']}")
        
        
def book_movie(requested_movie,requested_seats,customer_name):
    update_seats(requested_movie=requested_movie,requested_seats=requested_seats)
    update_database(movies_db)
    generate_ticket(customer_name=customer_name,movie_name=requested_movie,requested_seats=requested_seats,total_cost=calculate_price(requested_movie,requested_seats))
    show_ticket(filename=f"Coding/Tickets/{customer_name}.txt")
    


def movie_input():
    while True:
        display_movies()
        try:
            choice=int(input("Enter your choice: "))
        except:
            print("Invalid Input")
            continue
        if choice in [i for i in range(1,len(movie_list)+1)]:
            requested_movie=movie_list[choice-1]
            movie_av=check_movie(requested_movie=requested_movie)
            if movie_av:
                seats_input(requested_movie)
                break
            else:
                print("Invalid Input")
        else:
            print("Invalid Input")
            
  
def seats_input(requested_movie):
    while True:
        try:
            requested_seats=int(input("Enter the number of seats: "))
        except:
            print("Invalid Input")
            continue
        seats_av=check_seats(requested_movie,requested_seats)
        if seats_av:
            book_movie(requested_movie,requested_seats,customer_name)
            break
        else:
            print("Not Available")
        
        


def main():
    print("CLI : MOVIE TICKET BOOKING SYSTEM\n")
    global customer_name
    customer_name=str(input("Enter your name: "))
    movie_input()
                
if __name__=="__main__":
    movie_list_c()
    main()