import tkinter as tk
from tkinter import messagebox
import ipaddress


def check_ip():
    user_input = ip_entry.get().strip()

    if not user_input:
        messagebox.showwarning(
            "Input Required",
            "Please enter an IP address."
        )
        return

    try:
        ip = ipaddress.ip_address(user_input)

        # IP Version
        version = f"IPv{ip.version}"

        # Private / Public
        if ip.is_private:
            ip_type = "Private"
        else:
            ip_type = "Public"

        # Global status
        if ip.is_global:
            global_status = "Global"
        else:
            global_status = "Non-Global"

        # Loopback
        if ip.is_loopback:
            loopback = "Yes"
        else:
            loopback = "No"

        # Reserved
        if ip.is_reserved:
            reserved = "Yes"
        else:
            reserved = "No"

        # Display results
        result_ip.config(text=str(ip))
        result_version.config(text=version)
        result_type.config(text=ip_type)
        result_global.config(text=global_status)
        result_loopback.config(text=loopback)
        result_reserved.config(text=reserved)

        status_label.config(
            text="✓ Valid IP Address"
        )

    except ValueError:
        status_label.config(
            text="✗ Invalid IP Address"
        )

        messagebox.showerror(
            "Invalid IP",
            "Please enter a valid IPv4 or IPv6 address."
        )


def clear_result():
    ip_entry.delete(0, tk.END)

    result_ip.config(text="-")
    result_version.config(text="-")
    result_type.config(text="-")
    result_global.config(text="-")
    result_loopback.config(text="-")
    result_reserved.config(text="-")

    status_label.config(text="Enter an IP address")


def enter_key(event):
    check_ip()


# =========================
# MAIN WINDOW
# =========================

root = tk.Tk()

root.title("IP Address Information Tool")
root.geometry("650x650")
root.resizable(False, False)

# Background
root.configure(bg="#f4f6f8")


# =========================
# TITLE
# =========================

title = tk.Label(
    root,
    text="IP Address Information Tool",
    font=("Arial", 24, "bold"),
    bg="#f4f6f8"
)

title.pack(pady=(25, 5))


subtitle = tk.Label(
    root,
    text="Networking & Cybersecurity Utility",
    font=("Arial", 11),
    bg="#f4f6f8"
)

subtitle.pack(pady=(0, 20))


# =========================
# INPUT SECTION
# =========================

input_frame = tk.Frame(
    root,
    bg="white",
    bd=1,
    relief="solid"
)

input_frame.pack(
    padx=40,
    fill="x"
)


input_label = tk.Label(
    input_frame,
    text="Enter IP Address",
    font=("Arial", 12, "bold"),
    bg="white"
)

input_label.pack(pady=(20, 8))


ip_entry = tk.Entry(
    input_frame,
    width=35,
    font=("Arial", 14),
    justify="center"
)

ip_entry.pack(pady=5)


# =========================
# BUTTONS
# =========================

button_frame = tk.Frame(
    input_frame,
    bg="white"
)

button_frame.pack(pady=15)


check_button = tk.Button(
    button_frame,
    text="Check IP",
    command=check_ip,
    font=("Arial", 11, "bold"),
    width=14,
    padx=10,
    pady=6
)

check_button.grid(row=0, column=0, padx=5)


clear_button = tk.Button(
    button_frame,
    text="Clear",
    command=clear_result,
    font=("Arial", 11),
    width=14,
    padx=10,
    pady=6
)

clear_button.grid(row=0, column=1, padx=5)


# =========================
# STATUS
# =========================

status_label = tk.Label(
    root,
    text="Enter an IP address",
    font=("Arial", 11, "bold"),
    bg="#f4f6f8"
)

status_label.pack(pady=15)


# =========================
# RESULT SECTION
# =========================

result_frame = tk.Frame(
    root,
    bg="white",
    bd=1,
    relief="solid"
)

result_frame.pack(
    padx=40,
    fill="both",
    expand=True
)


result_title = tk.Label(
    result_frame,
    text="IP INFORMATION",
    font=("Arial", 14, "bold"),
    bg="white"
)

result_title.pack(pady=15)


# Function for creating result rows
def create_row(parent, name):
    frame = tk.Frame(
        parent,
        bg="white"
    )

    frame.pack(
        fill="x",
        padx=35,
        pady=6
    )

    label = tk.Label(
        frame,
        text=name,
        font=("Arial", 11, "bold"),
        width=18,
        anchor="w",
        bg="white"
    )

    label.pack(side="left")

    value = tk.Label(
        frame,
        text="-",
        font=("Arial", 11),
        anchor="w",
        bg="white"
    )

    value.pack(side="left")

    return value


result_ip = create_row(
    result_frame,
    "IP Address:"
)

result_version = create_row(
    result_frame,
    "IP Version:"
)

result_type = create_row(
    result_frame,
    "IP Type:"
)

result_global = create_row(
    result_frame,
    "Global Status:"
)

result_loopback = create_row(
    result_frame,
    "Loopback:"
)

result_reserved = create_row(
    result_frame,
    "Reserved:"
)


# =========================
# KEYBOARD SHORTCUT
# =========================

ip_entry.bind(
    "<Return>",
    enter_key
)


# =========================
# START APPLICATION
# =========================

ip_entry.focus()

root.mainloop()