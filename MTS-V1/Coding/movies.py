
movies_db={}

with open("MTS-V1/Coding/movies.txt","r") as f:
    for line in f:
        data=line.strip().split(',')
        name=data[0]
        price=int(data[1])
        seats=int(data[2])
        movies_db[name]={"price":price,"seats":seats}

def check_movie(requested_movie):
    if requested_movie in movies_db:
        return True
    else:
        return False

def check_seats(requested_movie,requested_seats):
    if requested_seats<=int(movies_db[requested_movie]["seats"]):
        return True
    else:
        return False

def calculate_price(requested_movie,requested_seats):
    cost=movies_db[requested_movie]["price"]*requested_seats
    return cost

def update_seats(requested_movie,requested_seats):
    movies_db[requested_movie]["seats"]-=requested_seats
    return "Done"

def update_database(movies_db):
    try:
        with open("MTS-V1/Coding/movies.txt","w") as f:
            for movie in movies_db:
                f.write(f"{movie},{str(movies_db[movie]['price'])},{str(movies_db[movie]['seats'])}\n")
        return "Done"
    except:
        return "Error"