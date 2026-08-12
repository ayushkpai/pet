import tkinter as tk
import random

WIDTH = 900
HEIGHT = 650

root = tk.Tk()
root.title("Virtual Pet")
root.geometry(f"{WIDTH}x{HEIGHT}")
root.resizable(False, False)
root.configure(bg="#F4EDFF")

pets = {
    "Cat": {
        "body": "#8BD3FF",
        "dark": "#55B5E8",
        "belly": "#D5F3FF",
        "inner": "#FF9FC8"
    },
    "Dog": {
        "body": "#D99A6C",
        "dark": "#A96F48",
        "belly": "#F4C9A3",
        "inner": "#C9825B"
    }
}

outfits = [
    "None",
    "Bow",
    "Crown",
    "Glasses",
    "Scarf"
]

selected_pet = "Cat"
pet_name = "Pet"
outfit = "None"

hunger = 75
happiness = 75
energy = 75

current_screen = "selection"

canvas = tk.Canvas(
    root,
    width=WIDTH,
    height=HEIGHT,
    bg="#F4EDFF",
    highlightthickness=0
)

canvas.pack()


def clear_screen():
    canvas.delete("all")

    for widget in root.winfo_children():
        if isinstance(widget, tk.Button):
            widget.destroy()

def make_button(
    text,
    x,
    y,
    command,
    color="#8D72E1"
):
    button = tk.Button(
        root,
        text=text,
        command=command,
        font=("Arial", 13, "bold"),
        bg=color,
        fg="white",
        activebackground="#6E55C7",
        activeforeground="white",
        relief="flat",
        bd=0,
        padx=16,
        pady=8,
        cursor="hand2"
    )

    button.place(
        x=x,
        y=y
    )

    return button


def show_message(
    text,
    color="#5D4E78"
):
    canvas.delete("message")

    canvas.create_text(
        WIDTH // 2,
        105,
        text=text,
        font=("Arial", 20, "bold"),
        fill=color,
        tags="message"
    )

    root.after(
        1800,
        lambda: canvas.delete("message")
    )

def draw_pet(
    cx=450,
    cy=350,
    scale=1.0
):
    canvas.delete("pet")

    pet = pets[selected_pet]

    body = pet["body"]
    dark = pet["dark"]
    belly = pet["belly"]
    inner = pet["inner"]

    def s(number):
        return number * scale

    canvas.create_oval(
        cx - s(145),
        cy + s(125),
        cx + s(145),
        cy + s(160),
        fill="#C7BED5",
        outline="",
        tags="pet"
    )

    if selected_pet == "Cat":
        canvas.create_polygon(
            cx - s(110),
            cy - s(100),
            cx - s(125),
            cy - s(205),
            cx - s(30),
            cy - s(135),
            fill=body,
            outline=dark,
            width=4,
            tags="pet"
        )

        canvas.create_polygon(
            cx + s(30),
            cy - s(135),
            cx + s(125),
            cy - s(205),
            cx + s(110),
            cy - s(100),
            fill=body,
            outline=dark,
            width=4,
            tags="pet"
        )

        canvas.create_polygon(
            cx - s(100),
            cy - s(130),
            cx - s(107),
            cy - s(177),
            cx - s(53),
            cy - s(140),
            fill=inner,
            outline="",
            tags="pet"
        )

        canvas.create_polygon(
            cx + s(53),
            cy - s(140),
            cx + s(107),
            cy - s(177),
            cx + s(100),
            cy - s(130),
            fill=inner,
            outline="",
            tags="pet"
        )
    else:
        canvas.create_oval(
            cx - s(140),
            cy - s(130),
            cx - s(45),
            cy + s(30),
            fill=dark,
            outline=dark,
            width=3,
            tags="pet"
        )

        canvas.create_oval(
            cx + s(45),
            cy - s(130),
            cx + s(140),
            cy + s(30),
            fill=dark,
            outline=dark,
            width=3,
            tags="pet"
        )

    canvas.create_oval(
        cx - s(145),
        cy - s(120),
        cx + s(145),
        cy + s(155),
        fill=body,
        outline=dark,
        width=5,
        tags="pet"
    )

    canvas.create_oval(
        cx - s(80),
        cy + s(25),
        cx + s(80),
        cy + s(145),
        fill=belly,
        outline="",
        tags="pet"
    )

    canvas.create_oval(
        cx - s(130),
        cy + s(110),
        cx - s(35),
        cy + s(175),
        fill=dark,
        outline="",
        tags="pet"
    )

    canvas.create_oval(
        cx + s(35),
        cy + s(110),
        cx + s(130),
        cy + s(175),
        fill=dark,
        outline="",
        tags="pet"
    )

    canvas.create_oval(
        cx - s(90),
        cy - s(65),
        cx - s(35),
        cy + s(10),
        fill="white",
        outline="#24212B",
        width=3,
        tags="pet"
    )

    canvas.create_oval(
        cx + s(35),
        cy - s(65),
        cx + s(90),
        cy + s(10),
        fill="white",
        outline="#24212B",
        width=3,
        tags="pet"
    )

    canvas.create_oval(
        cx - s(70),
        cy - s(25),
        cx - s(45),
        cy + s(8),
        fill="#24212B",
        outline="",
        tags="pet"
    )

    canvas.create_oval(
        cx + s(45),
        cy - s(25),
        cx + s(70),
        cy + s(8),
        fill="#24212B",
        outline="",
        tags="pet"
    )

    canvas.create_oval(
        cx - s(65),
        cy - s(22),
        cx - s(57),
        cy - s(14),
        fill="white",
        outline="",
        tags="pet"
    )

    canvas.create_oval(
        cx + s(50),
        cy - s(22),
        cx + s(58),
        cy - s(14),
        fill="white",
        outline="",
        tags="pet"
    )

    canvas.create_oval(
        cx - s(112),
        cy + s(38),
        cx - s(65),
        cy + s(65),
        fill="#FF82B2",
        outline="",
        tags="pet"
    )

    canvas.create_oval(
        cx + s(65),
        cy + s(38),
        cx + s(112),
        cy + s(65),
        fill="#FF82B2",
        outline="",
        tags="pet"
    )

    canvas.create_arc(
        cx - s(38),
        cy + s(25),
        cx + s(38),
        cy + s(82),
        start=200,
        extent=140,
        style=tk.ARC,
        outline="#24212B",
        width=5,
        tags="pet"
    )

    if selected_pet == "Dog":
        canvas.create_oval(
            cx - s(15),
            cy + s(18),
            cx + s(15),
            cy + s(42),
            fill="#24212B",
            outline="",
            tags="pet"
        )

    draw_outfit(cx, cy, scale)

def draw_outfit(
    cx,
    cy,
    scale=1.0
):
    if outfit == "None":
        return

    if outfit == "Bow":
        canvas.create_oval(
            cx - 55 * scale,
            cy + 70 * scale,
            cx - 5 * scale,
            cy + 115 * scale,
            fill="#FF82B2",
            outline="",
            tags="pet"
        )

        canvas.create_oval(
            cx + 5 * scale,
            cy + 70 * scale,
            cx + 55 * scale,
            cy + 115 * scale,
            fill="#FF82B2",
            outline="",
            tags="pet"
        )

        canvas.create_oval(
            cx - 12 * scale,
            cy + 80 * scale,
            cx + 12 * scale,
            cy + 105 * scale,
            fill="#FF607A",
            outline="",
            tags="pet"
        )
    elif outfit == "Crown":
        canvas.create_polygon(
            cx - 70 * scale,
            cy - 130 * scale,
            cx - 48 * scale,
            cy - 180 * scale,
            cx - 18 * scale,
            cy - 140 * scale,
            cx,
            cy - 190 * scale,
            cx + 25 * scale,
            cy - 140 * scale,
            cx + 55 * scale,
            cy - 180 * scale,
            cx + 75 * scale,
            cy - 125 * scale,
            fill="#FFE477",
            outline="#D5B946",
            width=4,
            tags="pet"
        )
    elif outfit == "Glasses":
        canvas.create_oval(
            cx - 105 * scale,
            cy - 70 * scale,
            cx - 20 * scale,
            cy - 15 * scale,
            fill="#24212B",
            outline="",
            tags="pet"
        )

        canvas.create_oval(
            cx + 20 * scale,
            cy - 70 * scale,
            cx + 105 * scale,
            cy - 15 * scale,
            fill="#24212B",
            outline="",
            tags="pet"
        )

        canvas.create_line(
            cx - 20 * scale,
            cy - 42 * scale,
            cx + 20 * scale,
            cy - 42 * scale,
            fill="#24212B",
            width=max(1, int(7 * scale)),
            tags="pet"
        )
    elif outfit == "Scarf":
        canvas.create_arc(
            cx - 105 * scale,
            cy + 50 * scale,
            cx + 105 * scale,
            cy + 140 * scale,
            start=190,
            extent=160,
            style=tk.ARC,
            outline="#FF607A",
            width=max(1, int(18 * scale)),
            tags="pet"
        )

def choose_pet(name):
    global selected_pet
    global outfit

    selected_pet = name
    outfit = "None"

    name_screen()

def selection_screen():
    global current_screen

    current_screen = "selection"

    clear_screen()

    canvas.create_text(
        450,
        70,
        text="🐾 Choose Your Pet!",
        font=("Arial", 34, "bold"),
        fill="#4A3F6B"
    )

    canvas.create_text(
        250,
        140,
        text="🐱 CAT",
        font=("Arial", 22, "bold"),
        fill="#4A3F6B"
    )

    draw_preview(
        250,
        300,
        "Cat"
    )

    make_button(
        "Choose Cat",
        185,
        450,
        lambda: choose_pet("Cat"),
        "#6CA9E8"
    )

    canvas.create_text(
        650,
        140,
        text="🐶 DOG",
        font=("Arial", 22, "bold"),
        fill="#4A3F6B"
    )

    draw_preview(
        650,
        300,
        "Dog"
    )

    make_button(
        "Choose Dog",
        585,
        450,
        lambda: choose_pet("Dog"),
        "#D58A5D"
    )

def draw_preview(
    x,
    y,
    pet
):
    data = pets[pet]

    canvas.create_oval(
        x - 90,
        y - 80,
        x + 90,
        y + 100,
        fill=data["body"],
        outline=data["dark"],
        width=5
    )

    if pet == "Cat":
        canvas.create_polygon(
            x - 65,
            y - 70,
            x - 85,
            y - 155,
            x - 15,
            y - 95,
            fill=data["body"],
            outline=data["dark"],
            width=4
        )

        canvas.create_polygon(
            x + 15,
            y - 95,
            x + 85,
            y - 155,
            x + 65,
            y - 70,
            fill=data["body"],
            outline=data["dark"],
            width=4
        )
    else:
        canvas.create_oval(
            x - 110,
            y - 60,
            x - 45,
            y + 70,
            fill=data["dark"],
            outline=""
        )

        canvas.create_oval(
            x + 45,
            y - 60,
            x + 110,
            y + 70,
            fill=data["dark"],
            outline=""
        )

    canvas.create_oval(
        x - 55,
        y - 20,
        x - 30,
        y + 10,
        fill="#24212B",
        outline=""
    )

    canvas.create_oval(
        x + 30,
        y - 20,
        x + 55,
        y + 10,
        fill="#24212B",
        outline=""
    )

def name_screen():
    global current_screen

    current_screen = "name"

    clear_screen()

    canvas.create_text(
        450,
        70,
        text="✏️ Name Your Pet",
        font=("Arial", 34, "bold"),
        fill="#4A3F6B"
    )

    draw_pet(
        450,
        300,
        0.65
    )

    canvas.create_text(
        450,
        450,
        text="What would you like to call your pet?",
        font=("Arial", 17),
        fill="#5D527A"
    )

    entry = tk.Entry(
        root,
        font=("Arial", 18),
        justify="center"
    )

    entry.place(
        x=300,
        y=480,
        width=300,
        height=40
    )

    entry.insert(
        0,
        pet_name if pet_name != "Pet" else selected_pet
    )

    entry.focus()

    def continue_to_dress():
        global pet_name

        name = entry.get().strip()

        if name:
            pet_name = name
        else:
            pet_name = selected_pet

        entry.destroy()

        dress_screen()

    make_button(
        "Continue →",
        380,
        540,
        continue_to_dress,
        "#8D72E1"
    )

def choose_outfit(value):
    global outfit

    outfit = value

    draw_pet(
        450,
        300,
        0.75
    )

def dress_screen():
    global current_screen

    current_screen = "dress"

    clear_screen()

    canvas.create_text(
        450,
        50,
        text=f"👗 Dress Up {pet_name}",
        font=("Arial", 30, "bold"),
        fill="#4A3F6B"
    )

    draw_pet(
        450,
        300,
        0.75
    )

    canvas.create_text(
        450,
        425,
        text="Choose an outfit:",
        font=("Arial", 17, "bold"),
        fill="#5D527A"
    )

    positions = [
        70,
        235,
        400,
        565,
        730
    ]

    for i, item in enumerate(outfits):
        make_button(
            item,
            positions[i],
            465,
            lambda value=item: choose_outfit(value),
            "#D76BE8"
        )

    make_button(
        "✨ DONE!",
        385,
        555,
        home_screen,
        "#55B5E8"
    )

def rename_screen():
    global current_screen

    current_screen = "rename"

    clear_screen()

    canvas.create_text(
        450,
        70,
        text="✏️ Rename Your Pet",
        font=("Arial", 34, "bold"),
        fill="#4A3F6B"
    )

    draw_pet(
        450,
        300,
        0.65
    )

    canvas.create_text(
        450,
        450,
        text=f"Current name: {pet_name}",
        font=("Arial", 17, "bold"),
        fill="#5D527A"
    )

    entry = tk.Entry(
        root,
        font=("Arial", 18),
        justify="center"
    )

    entry.place(
        x=300,
        y=480,
        width=300,
        height=40
    )

    entry.insert(
        0,
        pet_name
    )

    entry.focus()

    entry.select_range(
        0,
        tk.END
    )

    def save_name():
        global pet_name

        new_name = entry.get().strip()

        if new_name:
            pet_name = new_name

        entry.destroy()

        home_screen()

    def cancel():
        entry.destroy()
        home_screen()

    make_button(
        "💾 Save Name",
        365,
        540,
        save_name,
        "#E89B5B"
    )

    make_button(
        "← Cancel",
        520,
        540,
        cancel,
        "#8D72E1"
    )

def home_screen():
    global current_screen

    current_screen = "home"

    clear_screen()

    canvas.create_text(
        450,
        35,
        text=f"🏠 {pet_name}'s Home",
        font=("Arial", 28, "bold"),
        fill="#4A3F6B"
    )

    draw_pet()

    draw_stat(
        "🍎 Hunger",
        hunger,
        60,
        150,
        "#69C76B"
    )

    draw_stat(
        "😊 Happiness",
        happiness,
        60,
        240,
        "#FF82B2"
    )

    draw_stat(
        "⚡ Energy",
        energy,
        60,
        330,
        "#FFD75E"
    )

    make_button(
        "🍎 Feed",
        240,
        540,
        feed,
        "#65B96E"
    )

    make_button(
        "🎮 Play",
        355,
        540,
        play,
        "#6099E8"
    )

    make_button(
        "👗 Dress",
        470,
        540,
        dress_screen,
        "#D76BE8"
    )

    make_button(
        "✏️ Rename",
        585,
        540,
        rename_screen,
        "#E89B5B"
    )

    make_button(
        "🔄 Change Pet",
        720,
        540,
        selection_screen,
        "#8D72E1"
    )

def draw_stat(
    label,
    value,
    x,
    y,
    color
):
    canvas.create_text(
        x + 60,
        y,
        text=label,
        font=("Arial", 14, "bold"),
        fill="#4A3F6B"
    )

    canvas.create_rectangle(
        x,
        y + 20,
        x + 140,
        y + 45,
        fill="#DDD5E8",
        outline=""
    )

    canvas.create_rectangle(
        x,
        y + 20,
        x + (1.4 * value),
        y + 45,
        fill=color,
        outline=""
    )

    canvas.create_text(
        x + 70,
        y + 58,
        text=f"{value}/100",
        font=("Arial", 11, "bold"),
        fill="#5D527A"
    )

def feed():
    global hunger
    global happiness

    if hunger >= 100:
        show_message(
            "I'm already full! 😋"
        )
        return

    hunger = min(
        100,
        hunger + 20
    )

    happiness = min(
        100,
        happiness + 5
    )

    show_message(
        f"Yum! {pet_name} loves the food! 🍎",
        "#65A65D"
    )

    food = canvas.create_text(
        450,
        150,
        text=random.choice(
            [
                "🍎",
                "🥕",
                "🍓",
                "🍪",
                "🥩"
            ]
        ),
        font=("Arial", 30),
        tags="food"
    )

    def animate_food(step=0):
        if step >= 15:
            canvas.delete(food)
            return

        canvas.move(
            food,
            0,
            8
        )

        root.after(
            40,
            lambda: animate_food(step + 1)
        )

    animate_food()

def play():
    global happiness
    global energy

    if energy < 15:
        show_message(
            "I'm too tired to play... 😴",
            "#8A719E"
        )
        return

    happiness = min(
        100,
        happiness + 20
    )

    energy = max(
        0,
        energy - 12
    )

    show_message(
        f"{pet_name} is having fun! 🎮",
        "#5A83D6"
    )

    jump(0)

def jump(frame):
    if frame >= 20:
        return

    if frame < 10:
        movement = -7
    else:
        movement = 7

    canvas.move(
        "pet",
        0,
        movement
    )

    root.after(
        35,
        lambda: jump(frame + 1)
    )

def decay():
    global hunger
    global happiness
    global energy

    hunger = max(
        0,
        hunger - 1
    )

    happiness = max(
        0,
        happiness - 1
    )

    energy = min(
        100,
        energy + 1
    )

    if current_screen == "home":
        home_screen()

    root.after(
        7000,
        decay
    )

selection_screen()

root.after(
    7000,
    decay
)

root.mainloop()
