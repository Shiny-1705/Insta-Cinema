import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import pywhatkit
import datetime
import time

movie_details = {
    "Maa": {"rating": "4.5", "duration": "2h 20m", "price": 180},
    "Kannappa": {"rating": "4.4", "duration": "2h 15m", "price": 200},
    "F1:The movie": {"rating": "4.3", "duration": "2h 10m", "price": 220},
    "Nafratein": {"rating": "4.2", "duration": "2h", "price": 150},
    "Housefull 5": {"rating": "3.8", "duration": "2h 20m", "price": 170},
    "Materialists": {"rating": "4.1", "duration": "2h 18m", "price": 210},
    "Final Destination": {"rating": "3.9", "duration": "1h 45m", "price": 160},
    "28 years later": {"rating": "4.0", "duration": "2h 5m", "price": 190},
    "Kuberaa": {"rating": "4.2", "duration": "2h 30m", "price": 250},
    "Elio": {"rating": "4.1", "duration": "2h", "price": 200},
    "Raid 2": {"rating": "3.7", "duration": "2h 15m", "price": 170},
    "War": {"rating": "4.0", "duration": "2h 10m", "price": 180},
    "Maargan": {"rating": "4.3", "duration": "2h 8m", "price": 210}
}

theatres_by_city = {
    "Delhi": ["PVR Anupam", "Delite Cinema", "Satyam"],
    "Chennai": ["Sathyam", "Escape", "PVR Grand Mall"],
    "Mumbai": ["PVR Juhu", "Carnival Cinemas", "INOX R-City"],
    "Bangalore": ["PVR Orion", "INOX Garuda", "Cinepolis Royal Meenakshi"],
    "Hyderabad": ["Prasads", "PVR Panjagutta", "Asian M Cube"],
    "Kolkata": ["Navina Cinema", "INOX Quest", "Carnival Diamond"],
    "Ahmedabad": ["City Gold", "Wide Angle", "PVR Acropolis"]
}

bg_path = "C:/Users/Jenifer/Downloads/photo-1489599849927-2ee91cede3ba.jpeg"

def set_background(win):
    try:
        img = Image.open(bg_path)
        img = img.resize((1000, 800))
        bg = ImageTk.PhotoImage(img)
        label = tk.Label(win, image=bg)
        label.place(x=0, y=0, relwidth=1, relheight=1)
        win.bg_img = bg
    except Exception as e:
        messagebox.showerror("Image Error", f"Could not load background:\n{e}")
        win.config(bg="lightgray")

def show_bill(username, movie, city, theatre, seats, total):
    win = tk.Tk()
    win.title("Booking Confirmation")
    win.geometry("500x400")
    win.config(bg="black")

    tk.Label(win, text="🎟️ Booking Confirmed!", font=("Arial", 24, "bold"), fg="white", bg="black").pack(pady=20)
    tk.Label(win, text=f"Name: {username}", font=("Arial", 18), fg="lightgreen", bg="black").pack(pady=5)
    tk.Label(win, text=f"Movie: {movie}", font=("Arial", 18), fg="white", bg="black").pack(pady=5)
    tk.Label(win, text=f"City: {city}", font=("Arial", 18), fg="white", bg="black").pack(pady=5)
    tk.Label(win, text=f"Theatre: {theatre}", font=("Arial", 18), fg="white", bg="black").pack(pady=5)
    tk.Label(win, text=f"Seats: {seats}", font=("Arial", 18), fg="white", bg="black").pack(pady=5)
    tk.Label(win, text=f"Total Paid: ₹{total}", font=("Arial", 18), fg="yellow", bg="black").pack(pady=20)

    tk.Button(win, text="Exit", command=win.destroy, font=("Arial", 16), bg="red", fg="white").pack(pady=10)
    win.mainloop()

def send_ticket(number, username, movie, city, theatre, seats, total):
    message = f"\U0001F39F️ INSTACINEMA TICKET \U0001F3AC\nName: {username}\nMovie: {movie}\nCity: {city}\nTheatre: {theatre}\nSeats: {seats}\nTotal Paid: ₹{total}"
    try:
        now = datetime.datetime.now()
        hour = now.hour
        minute = now.minute + 1
        if minute >= 60:
            minute -= 60
            hour = (hour + 1) % 24
        wait_time = 10
        pywhatkit.sendwhatmsg(f"+91{number}", message, hour, minute, wait_time=wait_time, tab_close=True, close_time=3)
        print("Message sent via WhatsApp")
        time.sleep(wait_time)
    except Exception as e:
        messagebox.showerror("WhatsApp Error", f"Failed to send message: {e}")
    finally:
        show_bill(username, movie, city, theatre, seats, total)

def start_app():
    pass
    win = tk.Tk()
    win.title("INSTACINEMA Login")
    win.geometry("1000x800")
    set_background(win)

    tk.Label(win, text="Welcome to INSTACINEMA", font=("Nexa Serif", 26, "bold"), bg="black", fg="white").pack(pady=20)

    tk.Label(win, text="Enter your Name:", font=("Nexa Serif", 18), bg="black", fg="white").pack(pady=10)
    name_var = tk.StringVar()
    tk.Entry(win, textvariable=name_var, font=("Nexa Serif", 16)).pack()

    tk.Label(win, text="Select City:", font=("Nexa Serif", 18), bg="black", fg="white").pack(pady=10)
    city_var = tk.StringVar()
    tk.OptionMenu(win, city_var, "Delhi", "Chennai", "Mumbai", "Bangalore", "Hyderabad", "Kolkata","Ahmedabad","Chandigarh","Pune","Salem","Kochi","Gujarat",
              "Khowai","Coimbatore","Katwa","Karur","Bhopal","Attur").pack()

    tk.Label(win, text="Select Movie:", font=("Nexa Serif", 18), bg="black", fg="white").pack(pady=10)
    movie_var = tk.StringVar()
    tk.OptionMenu(win, movie_var, *movie_details.keys()).pack()

    def proceed():
        name = name_var.get()
        city = city_var.get()
        movie = movie_var.get()
        if name and city and movie:
            win.destroy()
            open_movie_info_page(name, city, movie)
        else:
            messagebox.showerror("Missing Info", "Please fill all fields")

    tk.Button(win, text="Continue", command=proceed, font=("Nexa Serif", 18), bg="green", fg="white").pack(pady=30)
    win.mainloop()

def open_movie_info_page(username, city, movie):
    win = tk.Tk()
    win.title("Movie Info")
    win.geometry("800x700")
    set_background(win)

    details = movie_details[movie]

    tk.Label(win, text=f"{movie}", font=("Nexa Serif", 26, "bold"), bg="black", fg="white").pack(pady=20)
    tk.Label(win, text=f"Rating: {details['rating']}", font=("Nexa Serif", 20), bg="black", fg="white").pack(pady=5)
    tk.Label(win, text=f"Duration: {details['duration']}", font=("Nexa Serif", 20), bg="black", fg="white").pack(pady=5)
    tk.Label(win, text=f"Price per Ticket: ₹{details['price']}", font=("Nexa Serif", 20), bg="black", fg="green").pack(pady=10)

    tk.Label(win, text="Select Theatre", font=("Nexa Serif", 22, "bold"), bg="black", fg="white").pack(pady=10)
    theatre_var = tk.StringVar()
    theatres = ["INOX", "PVR", "Cinepolis", "Sathyam", "AGS"]
    for t in theatres:
        tk.Radiobutton(win, text=t, variable=theatre_var, value=t, font=("Nexa Serif", 18), bg="black", fg="white", selectcolor="black").pack(anchor="w", padx=100)

    def next_page():
        if theatre_var.get():
            win.destroy()
            open_seat_selection_page(username, city, movie, theatre_var.get(), details['price'])
        else:
            messagebox.showerror("Missing", "Please select a theatre")

    tk.Button(win, text="Continue", font=("Nexa Serif", 18), bg="blue", fg="white", command=next_page).pack(pady=30)
    win.mainloop()

def open_seat_selection_page(username, city, movie, theatre, ticket_price):
    win = tk.Tk()
    win.title("Select Seats")
    win.geometry("1000x750")
    set_background(win)

    tk.Label(win, text="Select your seats (Max 60)", font=("Nexa Serif", 24, "bold"), bg="black", fg="white").pack(pady=20)

    seat_vars = []
    frame = tk.Frame(win, bg="white")
    frame.pack()

    for i in range(6):
        for j in range(10):
            idx = i * 10 + j
            var = tk.IntVar()
            cb = tk.Checkbutton(frame, text=f"S{idx+1}", variable=var, font=("Arial", 14), bg="Light green", fg="black")
            cb.grid(row=i, column=j, padx=5, pady=5)
            seat_vars.append(var)

    tk.Label(win, text="Select Snacks", font=("Nexa Serif", 22, "bold"), bg="black", fg="white").pack(pady=10)
    snacks = {"Popcorn": 100, "Cola": 50, "Nachos": 80, "Burger": 120,"Cake":100,"Ice cake":200,"Ice cream":50}
    snack_vars = {k: tk.IntVar() for k in snacks}
    for snack, var in snack_vars.items():
        tk.Checkbutton(win, text=f"{snack} - ₹{snacks[snack]}", variable=var, font=("Arial", 18), bg="Light green", fg="black").pack()

    def confirm():
        seats = sum(v.get() for v in seat_vars)
        snack_cost = sum(snacks[k] for k, v in snack_vars.items() if v.get())
        if seats > 0:
            total = seats * ticket_price + snack_cost
            win.destroy()
            open_payment_page(username, city, movie, theatre, seats, total)
        else:
            messagebox.showerror("Missing", "Please select at least one seat")

    tk.Button(win, text="Proceed to Payment", font=("Nexa Serif", 20), bg="blue", fg="white", command=confirm).pack(pady=30)
    win.mainloop()

def open_payment_page(username, city, movie, theatre, seats, total):
    win = tk.Tk()
    win.title("Payment")
    win.geometry("1000x800")
    set_background(win)

    tk.Label(win, text="Choose Payment Mode", font=("Nexa Serif", 24, "bold"), bg="black", fg="white").pack(pady=20)
    payment_var = tk.StringVar(value="UPI")

    tk.Radiobutton(win, text="UPI", variable=payment_var, value="UPI", font=("Arial", 18), bg="black", fg="white", selectcolor="black").pack()
    tk.Radiobutton(win, text="Bank", variable=payment_var, value="Bank", font=("Arial", 18), bg="black", fg="white", selectcolor="black").pack()

    phone_var = tk.StringVar()
    tk.Label(win, text="Enter your WhatsApp number (10-digit only):", font=("Arial", 18), bg="black", fg="white").pack(
    pady=10)
    tk.Entry(win, textvariable=phone_var, font=("Arial", 18)).pack(pady=5)

    def send_ticket(number):
        current_time = datetime.datetime.now()
        hour = current_time.hour
        minute = (current_time.minute + 1) % 60
        if minute == 0:
            hour = (hour + 1) % 24
        message = f"🎟 INSTACINEMA TICKET 🎬\nName: {username}\nMovie: {movie}\nCity: {city}\nTheatre: {theatre}\nSeats: {seats}\nTotal Paid: ₹{total}"
        pywhatkit.sendwhatmsg(f"+91{number}", message, hour, minute)


    def confirm():
        number = phone_var.get().strip()
        if number.isdigit() and len(number) == 10:
            messagebox.showinfo("Payment", f"₹{total} paid successfully via {payment_var.get()}.")
            send_ticket(number)
            win.destroy()
        else:
            messagebox.showerror("Invalid Number", "Please enter a valid 10-digit WhatsApp number")


    tk.Button(win, text=f"Pay ₹{total}", font=("Nexa Serif", 22), bg="green", fg="white", command=confirm).pack(pady=30)
    win.mainloop()

start_app()
