import tkinter as tk
from gpiozero import LED

# These LEDs are connected to the Raspberry Pi GPIO pins
living_room_led = LED(17)
bathroom_led = LED(27)
closet_led = LED(22)

# This function turns all the LEDs off
def turn_off_all_lights():
    living_room_led.off()
    bathroom_led.off()
    closet_led.off()

# This function runs when a radio button is selected
def room_selected():
    selected_room = room_choice.get()

    # Turn all lights off first so only one LED is on
    turn_off_all_lights()

    if selected_room == "Living Room":
        living_room_led.on()
        status_label.config(text="Living Room light is ON")

    elif selected_room == "Bathroom":
        bathroom_led.on()
        status_label.config(text="Bathroom light is ON")

    elif selected_room == "Closet":
        closet_led.on()
        status_label.config(text="Closet light is ON")

# This function closes the GUI safely
def exit_program():
    turn_off_all_lights()
    window.destroy()

# Create the main GUI window
window = tk.Tk()
window.title("Home Light Control")
window.geometry("350x250")

# Heading label
heading_label = tk.Label(window, text="Linda's Home Light Control", font=("Arial", 15))
heading_label.pack(pady=10)

# Instruction label
instruction_label = tk.Label(window, text="Choose a room to switch on its light:")
instruction_label.pack(pady=5)

# This variable stores the selected radio button value
room_choice = tk.StringVar()
room_choice.set("None")

# Radio buttons for each room
living_room_button = tk.Radiobutton(
    window,
    text="Living Room",
    variable=room_choice,
    value="Living Room",
    command=room_selected
)
living_room_button.pack()

bathroom_button = tk.Radiobutton(
    window,
    text="Bathroom",
    variable=room_choice,
    value="Bathroom",
    command=room_selected
)
bathroom_button.pack()

closet_button = tk.Radiobutton(
    window,
    text="Closet",
    variable=room_choice,
    value="Closet",
    command=room_selected
)
closet_button.pack()

# Status label to show which light is on
status_label = tk.Label(window, text="No light is currently ON")
status_label.pack(pady=15)

# Exit button
exit_button = tk.Button(window, text="Exit", command=exit_program)
exit_button.pack()

# If the window is closed using X, turn off LEDs first
window.protocol("WM_DELETE_WINDOW", exit_program)

# Start the GUI
window.mainloop()
