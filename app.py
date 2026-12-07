
import tkinter as tk
from tkinter import messagebox
import mysql.connector
import hashlib

# ---------------------------------
# DATABASE CONNECTION
# ---------------------------------

def connect_database():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="root",
        database="disasterready"
    )


# Password protection
def hash_password(password):
    return hashlib.sha256(
        password.encode()
    ).hexdigest()


# ---------------------------------
# MAIN WINDOW
# ---------------------------------

root = tk.Tk()
root.title("DisasterReady")
root.geometry("850x650")
root.configure(bg="#EAF4FC")

# Main heading
heading = tk.Label(
    root,
    text="DISASTER READY",
    font=("Arial", 28, "bold"),
    bg="#EAF4FC",
    fg="#174A75"
)
heading.pack(pady=15)

subtitle = tk.Label(
    root,
    text="Community Disaster Preparedness Platform",
    font=("Arial", 13),
    bg="#EAF4FC"
)
subtitle.pack()

# Frame for changing screens
main_frame = tk.Frame(root, bg="#EAF4FC")
main_frame.pack(pady=15)


# ---------------------------------
# LOGIN SCREEN
# ---------------------------------


def show_login():

    for widget in main_frame.winfo_children():
        widget.destroy()

    main_frame.configure(bg="#EAF1F8")

    # Header
    header = tk.Frame(main_frame, bg="#12345A", height=110)
    header.pack(fill="x")
    header.pack_propagate(False)

    tk.Label(
        header,
        text="DISASTERREADY",
        font=("Arial", 27, "bold"),
        bg="#12345A",
        fg="white"
    ).pack(pady=(18, 2))

    tk.Label(
        header,
        text="COMMUNITY DISASTER PREPAREDNESS PLATFORM",
        font=("Arial", 10, "bold"),
        bg="#12345A",
        fg="#C7DDF5"
    ).pack()

    # Login card
    card = tk.Frame(
        main_frame,
        bg="white",
        padx=45,
        pady=25
    )
    card.pack(pady=35)

    tk.Label(
        card,
        text="Welcome Back!",
        font=("Arial", 23, "bold"),
        bg="white",
        fg="#12345A"
    ).pack(pady=(5, 3))

    tk.Label(
        card,
        text="Login to access your dashboard",
        font=("Arial", 10),
        bg="white",
        fg="#64748B"
    ).pack(pady=(0, 22))

    tk.Label(
        card,
        text="EMAIL ADDRESS",
        font=("Arial", 10, "bold"),
        bg="white",
        fg="#334155"
    ).pack(anchor="w")

    email_entry = tk.Entry(
        card,
        width=38,
        font=("Arial", 12),
        relief="solid",
        bd=1
    )
    email_entry.pack(pady=(7, 17), ipady=7)

    tk.Label(
        card,
        text="PASSWORD",
        font=("Arial", 10, "bold"),
        bg="white",
        fg="#334155"
    ).pack(anchor="w")

    password_entry = tk.Entry(
        card,
        width=38,
        font=("Arial", 12),
        show="*",
        relief="solid",
        bd=1
    )
    password_entry.pack(pady=(7, 20), ipady=7)

    def login_user():

        email = email_entry.get().strip()
        password = password_entry.get()

        if not email or not password:
            messagebox.showwarning(
                "Missing Details",
                "Please enter email and password."
            )
            return

        try:
            connection = connect_database()
            cursor = connection.cursor()

            query = """
            SELECT name, password
            FROM users
            WHERE email = %s
            """

            cursor.execute(query, (email,))
            user = cursor.fetchone()

            cursor.close()
            connection.close()

            if user and user[1] == hash_password(password):
                show_dashboard()
            else:
                messagebox.showerror(
                    "Login Failed",
                    "Incorrect email or password."
                )

        except mysql.connector.Error as error:
            messagebox.showerror(
                "Database Error",
                str(error)
            )

    tk.Button(
        card,
        text="LOGIN",
        font=("Arial", 12, "bold"),
        width=32,
        bg="#1976D2",
        fg="white",
        relief="flat",
        cursor="hand2",
        command=login_user
    ).pack(pady=(5, 12), ipady=7)

    tk.Label(
        card,
        text="New to DisasterReady?",
        font=("Arial", 10),
        bg="white",
        fg="#64748B"
    ).pack(pady=(5, 7))

    tk.Button(
        card,
        text="CREATE NEW ACCOUNT",
        font=("Arial", 10, "bold"),
        width=32,
        bg="#21865B",
        fg="white",
        relief="flat",
        cursor="hand2",
        command=show_register
    ).pack(ipady=6)

    tk.Label(
        main_frame,
        text="Stay Prepared. Stay Safe.",
        font=("Arial", 11, "italic"),
        bg="#EAF1F8",
        fg="#52677F"
    ).pack(pady=5)



# ---------------------------------

# ---------------------------------
# REGISTRATION SCREEN
# ---------------------------------

def show_register():

    for widget in main_frame.winfo_children():
        widget.destroy()

    main_frame.configure(bg="#EAF1F8")

    header = tk.Frame(main_frame, bg="#12345A", height=90)
    header.pack(fill="x")
    header.pack_propagate(False)

    tk.Label(
        header,
        text="DISASTERREADY",
        font=("Arial", 24, "bold"),
        bg="#12345A",
        fg="white"
    ).pack(pady=(12, 2))

    tk.Label(
        header,
        text="COMMUNITY DISASTER PREPAREDNESS PLATFORM",
        font=("Arial", 9, "bold"),
        bg="#12345A",
        fg="#C7DDF5"
    ).pack()

    frame = tk.Frame(
        main_frame,
        bg="white",
        padx=35,
        pady=12,
        highlightbackground="#D5E1EF",
        highlightthickness=1
    )
    frame.pack(pady=12)

    tk.Label(
        frame,
        text="CREATE YOUR ACCOUNT",
        font=("Arial", 19, "bold"),
        bg="white",
        fg="#12345A"
    ).pack(pady=5)

    tk.Label(
        frame,
        text="Join DisasterReady and stay prepared",
        font=("Arial", 10),
        bg="white",
        fg="#64748B"
    ).pack(pady=(0, 8))

    tk.Label(frame, text="FULL NAME", bg="white").pack(anchor="w")
    name_entry = tk.Entry(frame, width=38, font=("Arial", 11))
    name_entry.pack(pady=4, ipady=4)

    tk.Label(frame, text="EMAIL ADDRESS", bg="white").pack(anchor="w")
    email_entry = tk.Entry(frame, width=38, font=("Arial", 11))
    email_entry.pack(pady=4, ipady=4)

    tk.Label(frame, text="PHONE NUMBER", bg="white").pack(anchor="w")
    phone_entry = tk.Entry(frame, width=38, font=("Arial", 11))
    phone_entry.pack(pady=4, ipady=4)

    tk.Label(frame, text="CREATE PASSWORD", bg="white").pack(anchor="w")
    password_entry = tk.Entry(
        frame, width=38, font=("Arial", 11), show="*"
    )
    password_entry.pack(pady=4, ipady=4)

    tk.Label(frame, text="CONFIRM PASSWORD", bg="white").pack(anchor="w")
    confirm_entry = tk.Entry(
        frame, width=38, font=("Arial", 11), show="*"
    )
    confirm_entry.pack(pady=4, ipady=4)

    def register_user():

        name = name_entry.get().strip()
        email = email_entry.get().strip()
        phone = phone_entry.get().strip()
        password = password_entry.get()
        confirm = confirm_entry.get()

        if not all([name, email, phone, password, confirm]):
            messagebox.showwarning("Missing Details", "Please fill all fields.")
            return

        if "@" not in email or "." not in email:
            messagebox.showwarning("Invalid Email", "Enter a valid email.")
            return

        if not phone.isdigit() or len(phone) != 10:
            messagebox.showwarning("Invalid Phone", "Enter a 10-digit phone number.")
            return

        if len(password) < 8:
            messagebox.showwarning("Weak Password", "Password must have at least 8 characters.")
            return

        if password != confirm:
            messagebox.showerror("Password Error", "Passwords do not match.")
            return

        connection = None
        cursor = None

        try:
            connection = connect_database()
            cursor = connection.cursor()

            query = """
                INSERT INTO users
                (name, email, phone, password)
                VALUES (%s, %s, %s, %s)
            """

            cursor.execute(
                query,
                (name, email, phone, hash_password(password))
            )

            connection.commit()

            messagebox.showinfo("Success", "Account created successfully!")
            show_login()

        except mysql.connector.IntegrityError:
            messagebox.showerror(
                "Registration Error",
                "This email is already registered."
            )

        except mysql.connector.Error as error:
            messagebox.showerror("Database Error", str(error))

        finally:
            if cursor is not None:
                cursor.close()
            if connection is not None:
                connection.close()

    tk.Button(
        frame,
        text="CREATE ACCOUNT",
        width=32,
        bg="#1976D2",
        fg="white",
        font=("Arial", 11, "bold"),
        command=register_user
    ).pack(pady=8, ipady=5)

    tk.Button(
        frame,
        text="BACK TO LOGIN",
        width=32,
        bg="#21865B",
        fg="white",
        font=("Arial", 10, "bold"),
        command=show_login
    ).pack(ipady=5)



# Open login screen first
show_login()




def show_dashboard():
    # Clear previous screen
    for widget in main_frame.winfo_children():
        widget.destroy()

    main_frame.configure(bg="#F1F5F9")

    # Top header
    header = tk.Frame(main_frame, bg="#12345A", height=100)
    header.pack(fill="x")
    header.pack_propagate(False)

    tk.Label(
        header,
        text="DISASTERREADY",
        font=("Arial", 25, "bold"),
        fg="white",
        bg="#12345A"
    ).pack(side="left", padx=30, pady=25)

    tk.Button(
        header,
        text="LOGOUT",
        command=show_login,
        font=("Arial", 10, "bold"),
        bg="#D9534F",
        fg="white",
        relief="flat",
        cursor="hand2"
    ).pack(side="right", padx=25, pady=30)

    # Welcome section
    tk.Label(
        main_frame,
        text="Welcome to your Dashboard!",
        font=("Arial", 22, "bold"),
        fg="#12345A",
        bg="#F1F5F9"
    ).pack(pady=(25, 5))

    tk.Label(
        main_frame,
        text="Community Disaster Preparedness Platform",
        font=("Arial", 11),
        fg="#64748B",
        bg="#F1F5F9"
    ).pack(pady=5)

    tk.Label(
        main_frame,
        text="Select a service to continue",
        font=("Arial", 12, "bold"),
        fg="#334155",
        bg="#F1F5F9"
    ).pack(pady=15)

    # Cards area
    cards_frame = tk.Frame(main_frame, bg="#F1F5F9")
    cards_frame.pack(pady=10)

    services = [
        ("DISASTER ALERTS", "View disaster information",
         "Disaster Alerts"),
        ("EMERGENCY CONTACTS", "Important emergency numbers",
         "Emergency Contacts"),
        ("SAFETY GUIDELINES", "Learn safety precautions",
         "Safety Guidelines"),
        ("EMERGENCY SHELTERS", "Find shelter information",
         "Emergency Shelters"),
        ("PREPAREDNESS CHECKLIST", "Check your preparation",
         "Preparedness Checklist"),
        ("HELP REQUESTS", "View community help requests",
         "Help Requests")
    ]

    for index, (title, description, section) in enumerate(services):
        card = tk.Frame(
            cards_frame,
            bg="white",
            width=290,
            height=115,
            highlightbackground="#D5DFEA",
            highlightthickness=1
        )
        card.grid(
            row=index // 2,
            column=index % 2,
            padx=12,
            pady=10
        )
        card.pack_propagate(False)

        tk.Label(
            card,
            text=title,
            font=("Arial", 11, "bold"),
            fg="#1565C0",
            bg="white"
        ).pack(pady=(17, 5))

        tk.Label(
            card,
            text=description,
            font=("Arial", 9),
            fg="#64748B",
            bg="white"
        ).pack(pady=3)

        tk.Button(
            card,
            text="OPEN",
            command=lambda s=section: open_section(s),
            font=("Arial", 9, "bold"),
            bg="#1976D2",
            fg="white",
            activebackground="#12345A",
            activeforeground="white",
            relief="flat",
            cursor="hand2"
        ).pack(pady=5)




def open_section(section_name):
    for widget in main_frame.winfo_children():
        widget.destroy()

    tk.Label(
        main_frame,
        text=section_name,
        font=("Arial", 24, "bold"),
        fg="#1565C0"
    ).pack(pady=25)
    
    
    if section_name == "Disaster Alerts":

        conn = None
        cursor = None

        try:
            conn = connect_database()
            cursor = conn.cursor()

            cursor.execute("""
                SELECT disaster_type, location, severity, message
                FROM disaster_alerts
            """)

            alerts = cursor.fetchall()

            if not alerts:
                tk.Label(
                    main_frame,
                    text="NO DISASTER ALERTS AVAILABLE",
                    font=("Arial", 15, "bold"),
                    fg="#12345A"
                ).pack(pady=25)

            else:
                for alert in alerts:

                    alert_frame = tk.Frame(
                        main_frame,
                        bg="white",
                        padx=15,
                        pady=12
                    )
                    alert_frame.pack(
                        fill="x",
                        padx=25,
                        pady=8
                    )

                    tk.Label(
                        alert_frame,
                        text=str(alert[0]),
                        font=("Arial", 14, "bold"),
                        bg="white",
                        fg="#12345A"
                    ).pack(anchor="w")

                    details = (
                        "Location: " + str(alert[1]) +
                        "\nSeverity: " + str(alert[2]) +
                        "\nMessage: " + str(alert[3])
                    )

                    tk.Label(
                        alert_frame,
                        text=details,
                        font=("Arial", 10),
                        bg="white",
                        justify="left",
                        wraplength=550
                    ).pack(anchor="w", pady=6)

        except Exception as e:
            tk.Label(
                main_frame,
                text="Unable to load alerts: " + str(e),
                fg="red",
                wraplength=500
            ).pack(pady=15)

        finally:
            if cursor is not None:
                cursor.close()

            if conn is not None:
                conn.close()


    elif section_name == "Emergency Contacts":

        tk.Label(
            main_frame,
            text="IMPORTANT EMERGENCY CONTACTS",
            font=("Arial", 15, "bold")
        ).pack(pady=15)

        try:
            conn = connect_database()
            cursor = conn.cursor()

            cursor.execute(
                "SELECT service_name, phone_number FROM emergency_contacts"
            )

            contacts = cursor.fetchall()

            for contact in contacts:
                tk.Label(
                    main_frame,
                    text=f"{contact[0]}: {contact[1]}",
                    font=("Arial", 13)
                ).pack(pady=12)

            cursor.close()
            conn.close()

        except Exception as e:
            tk.Label(
                main_frame,
                text="Database Error: " + str(e),
                fg="red"
            ).pack(pady=10)
            
    elif section_name == "Safety Guidelines":

        tk.Label(
            main_frame,
            text="DISASTER SAFETY GUIDELINES",
            font=("Arial", 15, "bold")
        ).pack(pady=15)

        guidelines = [
            "EARTHQUAKE: Drop, Cover and Hold On.",
            "FLOOD: Move to higher ground.",
            "FIRE: Leave the building safely. Do not use lifts.",
            "LANDSLIDE: Move away from affected areas if safe."
        ]

        for guideline in guidelines:
            tk.Label(
                main_frame,
                text=guideline,
                font=("Arial", 12),
                wraplength=450,
                justify="left"
            ).pack(pady=12)
            
    elif section_name == "Emergency Shelters":

        tk.Label(
            main_frame,
            text="EMERGENCY SHELTER INFORMATION",
            font=("Arial", 15, "bold")
        ).pack(pady=15)

        try:
            conn = connect_database()
            cursor = conn.cursor()

            cursor.execute(
                "SELECT shelter_name, address, capacity, contact_number FROM shelters"
            )

            shelters = cursor.fetchall()

            for shelter in shelters:
                shelter_text = (
                    f"Shelter: {shelter[0]}\n"
                    f"Address: {shelter[1]}\n"
                    f"Capacity: {shelter[2]}\n"
                    f"Contact: {shelter[3]}"
                )

                tk.Label(
                    main_frame,
                    text=shelter_text,
                    font=("Arial", 12),
                    wraplength=450,
                    justify="left"
                ).pack(pady=12)

            cursor.close()
            conn.close()

        except Exception as e:
            tk.Label(
                main_frame,
                text="Database Error: " + str(e),
                fg="red"
            ).pack(pady=10)

        tk.Label(
            main_frame,
            text="For verified shelter locations, contact your local District Disaster Management Authority.",
            font=("Arial", 11, "bold"),
            wraplength=450,
            fg="#1565C0"
        ).pack(pady=20)
    elif section_name == "Preparedness Checklist":

        tk.Label(
            main_frame,
            text="MY PREPAREDNESS CHECKLIST",
            font=("Arial", 15, "bold")
        ).pack(pady=15)

        try:
            conn = connect_database()
            cursor = conn.cursor()

            cursor.execute(
                "SELECT item_name, is_completed FROM checklist"
            )

            items = cursor.fetchall()

            for item in items:
                status = "Completed" if item[1] else "Pending"

                tk.Label(
                    main_frame,
                    text=f"{item[0]} - {status}",
                    font=("Arial", 12),
                    wraplength=450
                ).pack(pady=10)

            cursor.close()
            conn.close()

        except Exception as e:
            tk.Label(
                main_frame,
                text="Database Error: " + str(e),
                fg="red"
            ).pack(pady=10)

    elif section_name == "Help Requests":

        tk.Label(
            main_frame,
            text="SUBMIT A HELP REQUEST",
            font=("Arial", 15, "bold")
        ).pack(pady=15)

        tk.Label(main_frame, text="Your Name").pack()
        name_entry = tk.Entry(main_frame, width=35)
        name_entry.pack(pady=5)

        tk.Label(main_frame, text="Your Location").pack()
        location_entry = tk.Entry(main_frame, width=35)
        location_entry.pack(pady=5)

        tk.Label(main_frame, text="Describe the Help Required").pack()
        description_entry = tk.Text(
            main_frame,
            width=35,
            height=4
        )
        description_entry.pack(pady=5)

        message_label = tk.Label(
            main_frame,
            text="",
            font=("Arial", 10)
        )
        message_label.pack(pady=5)

        def submit_help_request():

            name = name_entry.get().strip()
            location = location_entry.get().strip()
            description = description_entry.get("1.0", tk.END).strip()

            if not name or not location or not description:
                message_label.config(
                    text="Please fill in all fields.",
                    fg="red"
                )
                return

            try:
                conn = connect_database()
                cursor = conn.cursor()

                cursor.execute(
                    "INSERT INTO help_requests "
                    "(user_name, location, help_description, status) "
                    "VALUES (%s, %s, %s, %s)",
                    (name, location, description, "Pending")
                )

                conn.commit()

                cursor.close()
                conn.close()

                message_label.config(
                    text="Help request submitted successfully!",
                    fg="green"
                )

                name_entry.delete(0, tk.END)
                location_entry.delete(0, tk.END)
                description_entry.delete("1.0", tk.END)

            except Exception as e:
                message_label.config(
                    text="Database Error: " + str(e),
                    fg="red"
                )

        tk.Button(
            main_frame,
            text="Submit Help Request",
            command=submit_help_request,
            font=("Arial", 12, "bold"),
            bg="#1976D2",
            fg="white"
        ).pack(pady=12)
    else:
        tk.Label(
            main_frame,
            text="Information will be added soon.",
            font=("Arial", 13)
        ).pack(pady=20)

    tk.Button(
        main_frame,
        text="Back to Dashboard",
        command=show_dashboard,
        font=("Arial", 12, "bold"),
        bg="#1976D2",
        fg="white"
    ).pack(pady=30)

    
    # Run application
root.mainloop()

