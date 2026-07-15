


def generate_ticket(customer_name,movie_name,requested_seats,total_cost):
    
    filename=f"MTS-V1/Coding/Tickets/{customer_name}.txt"
    ticket=f"""=======================================
                TERMINALBOX CINEMA         
    =======================================
    Customer : {customer_name.title()}
    Movie    : {movie_name.title()}
    Seats    : {requested_seats}
    ---------------------------------------
    Total Bill : Rs. {total_cost}
    =======================================
            Enjoy your movie!            
    ======================================="""
    try:
        with open(filename,'w') as f:
            f.write(ticket)
        print("Ticket generated successfully\n\n")
        return filename
    except Exception as e:
        return f"Error: {e}"

def show_ticket(filename):
    try:
        with open(filename,'r') as f:
            print(f.read())
    except Exception as e:
        return f"Error: {e}"
    