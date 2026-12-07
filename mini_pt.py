# 1. READ ARTISTS

def artist_unshih():
    artists = []

    file = open("artists.txt", "r")

    for line in file:
        if line.startswith("Artist"):
            continue

        data = line.strip().split(",")

        artist = {
            "name": data[0],
            "stage": data[1],
            "genre": data[2],
            "start": data[3],
            "end": data[4]
        }

        artists.append(artist)

    file.close()
    return artists


# 2. SHOW FESTIVAL LINEUP

def lineup_haruulah(artists):

    print("\n========== FESTIVAL LINEUP ==========")

    stages = ["Main Stage", "Naaglihats", "Bunkr"]

    for stage in stages:
        print("\n---", stage, "---")

        for artist in artists:
            if artist["stage"] == stage:
                print(
                    artist["start"], "-",
                    artist["end"], ":",
                    artist["name"], "|",
                    artist["genre"]
                )


# 3. SEARCH ARTIST

def artist_haih(artists, ner):

    found = False

    for artist in artists:
        if ner.lower() in artist["name"].lower():
            print("\nArtist:", artist["name"])
            print("Stage:", artist["stage"])
            print("Genre:", artist["genre"])
            print("Time:", artist["start"], "-", artist["end"])
            found = True

    if found == False:
        print("\nArtist not found.")


# 4. SEARCH GENRE

def genre_haih(artists, genre):

    found = False

    for artist in artists:
        if genre.lower() == artist["genre"].lower():
            print(
                artist["name"], "-",
                artist["stage"], "-",
                artist["start"], "-", artist["end"]
            )
            found = True

    if found == False:
        print("\nNo artists found in this genre.")


# 5. READ TICKETS

def ticket_unshih():

    tickets = []

    file = open("tickets.txt", "r")

    for line in file:
        if line.startswith("Ticket"):
            continue

        data = line.strip().split(",")

        ticket = {
            "name": data[0],
            "price": int(data[1])
        }

        tickets.append(ticket)

    file.close()
    return tickets


# 6. CHOOSE TICKET

def ticket_songoh(tickets):

    print("\n========== TICKETS ==========")

    for i in range(len(tickets)):
        print(
            i + 1,
            tickets[i]["name"],
            "-",
            tickets[i]["price"],
            "MNT"
        )

    choice = int(input("\nChoose ticket number: "))
    quantity = int(input("How many tickets? "))

    selected = tickets[choice - 1]

    total = selected["price"] * quantity

    print("\nTicket selected:", selected["name"])
    print("Quantity:", quantity)
    print("Ticket total:", total, "MNT")

    return total, quantity


# 7. READ TRANSPORTATION

def transport_unshih():

    transports = []

    file = open("transport.txt", "r")

    for line in file:
        if line.startswith("Transport"):
            continue

        data = line.strip().split(",")

        transport = {
            "name": data[0],
            "price": int(data[1])
        }

        transports.append(transport)

    file.close()
    return transports


# 8. CHOOSE TRANSPORTATION

def transport_songoh(transports, quantity):

    print("\n========== TRANSPORTATION ==========")

    for i in range(len(transports)):
        print(
            i + 1,
            transports[i]["name"],
            "-",
            transports[i]["price"],
            "MNT"
        )

    choice = int(input("\nChoose transportation: "))

    selected = transports[choice - 1]

    if selected["name"] == "Festival bus":
        total = selected["price"] * quantity
    else:
        total = selected["price"]

    print("Transportation:", selected["name"])
    print("Transportation cost:", total, "MNT")

    return total


# 9. CALCULATE

def niit_tulbur(ticket_total, transport_total):

    total = ticket_total + transport_total

    return total


# 10. SAVE

def zahialga_hadgalah(name, phone, total):

    file = open("bookings.txt", "a")

    file.write(
        name + "," +
        phone + "," +
        str(total) + " MNT\n"
    )

    file.close()

    print("\nBooking saved successfully!")


# 11. BOOKING

def zahialga_hii():

    print("\n========== MINI PLAYTIME BOOKING ==========")

    name = input("Enter your name: ")
    phone = input("Enter your phone number: ")

    tickets = ticket_unshih()

    ticket_total, quantity = ticket_songoh(tickets)

    transports = transport_unshih()

    transport_total = transport_songoh(transports, quantity)

    total = niit_tulbur(ticket_total, transport_total)

    print("\n========== BOOKING SUMMARY ==========")
    print("Name:", name)
    print("Phone:", phone)
    print("Ticket cost:", ticket_total, "MNT")
    print("Transportation cost:", transport_total, "MNT")
    print("------------------------------------")
    print("TOTAL:", total, "MNT")

    zahialga_hadgalah(name, phone, total)


# 12. 

def main():

    artists = artist_unshih()

    print("\n========================================")
    print("       WELCOME TO MINI PLAYTIME")
    print("========================================")
    print("       July 2, 2027 | Nalaikh")
    print("       3 Stages | 42 Artists")
    print("========================================")

    while True:

        print("\n============== MAIN MENU ==============")
        print("1. Festival Lineup")
        print("2. Search Artist")
        print("3. Explore Genres")
        print("4. Buy Tickets")
        print("0. Exit")

        choice = input("\nChoose an option: ")

        if choice == "1":
            lineup_haruulah(artists)

        elif choice == "2":
            name = input("Enter artist name: ")
            artist_haih(artists, name)

        elif choice == "3":
            print("\nHouse")
            print("Electro")
            print("Techno")
            print("Rock")

            genre = input("\nChoose a genre: ")
            genre_haih(artists, genre)

        elif choice == "4":
            zahialga_hii()

        elif choice == "0":
            print("\nThank you for visiting Mini Playtime!")
            break

        else:
            print("Invalid choice. Try again.")


main()
