import tkinter as tk
import random
import math

WIDTH = 420
HEIGHT = 500

BODY = "#8BD3FF"
BODY_DARK = "#55B5E8"
BELLY = "#D5F3FF"
INNER_EAR = "#FF9FC8"
BLACK = "#24212B"
WHITE = "#FFFFFF"
PINK = "#FF82B2"
RED = "#FF607A"
YELLOW = "#FFE477"
SHADOW = "#111111"
TRANSPARENT = "#101010"

root = tk.Tk()
root.title("Mochi")
root.geometry(f"{WIDTH}x{HEIGHT}+800+400")
root.overrideredirect(True)
root.attributes("-topmost", True)

try:
    root.wm_attributes("-transparentcolor", TRANSPARENT)
except tk.TclError:
    pass

root.configure(bg=TRANSPARENT)

canvas = tk.Canvas(
    root,
    width=WIDTH,
    height=HEIGHT,
    bg=TRANSPARENT,
    highlightthickness=0
)

canvas.pack()

pet_x = 210
pet_y = 245

drag_x = 0
drag_y = 0

eyes_closed = False
sleeping = False
happy = False
tongue_out = False
jumping = False

blink_job = None
behavior_job = None

tail_phase = 0
idle_phase = 0
jump_phase = 0

shadow = canvas.create_oval(
    80, 430,
    340, 470,
    fill=SHADOW,
    outline=""
)

tail = canvas.create_line(
    320, 350,
    370, 320,
    385, 270,
    365, 235,
    fill=BODY_DARK,
    width=25,
    smooth=True,
    capstyle=tk.ROUND
)

tail_tip = canvas.create_oval(
    350, 220,
    385, 255,
    fill=BODY,
    outline=""
)

ear_left = canvas.create_polygon(
    105, 150,
    95, 65,
    190, 120,
    fill=BODY,
    outline=BODY_DARK,
    width=4
)

ear_right = canvas.create_polygon(
    230, 120,
    325, 65,
    315, 155,
    fill=BODY,
    outline=BODY_DARK,
    width=4
)

inner_left = canvas.create_polygon(
    110, 125,
    108, 88,
    160, 120,
    fill=INNER_EAR,
    outline=""
)

inner_right = canvas.create_polygon(
    255, 120,
    310, 88,
    305, 130,
    fill=INNER_EAR,
    outline=""
)

body = canvas.create_oval(
    75, 100,
    345, 425,
    fill=BODY,
    outline=BODY_DARK,
    width=4
)

belly = canvas.create_oval(
    135, 285,
    285, 420,
    fill=BELLY,
    outline=""
)

foot_left = canvas.create_oval(
    85, 380,
    175, 450,
    fill=BODY_DARK,
    outline=""
)

foot_right = canvas.create_oval(
    245, 380,
    335, 450,
    fill=BODY_DARK,
    outline=""
)

paw_left = canvas.create_oval(
    100, 395,
    165, 435,
    fill=BODY,
    outline=""
)

paw_right = canvas.create_oval(
    255, 395,
    320, 435,
    fill=BODY,
    outline=""
)

eye_left = canvas.create_oval(
    125, 185,
    180, 260,
    fill=WHITE,
    outline=BLACK,
    width=3
)

eye_right = canvas.create_oval(
    240, 185,
    295, 260,
    fill=WHITE,
    outline=BLACK,
    width=3
)

pupil_left = canvas.create_oval(
    143, 215,
    166, 247,
    fill=BLACK,
    outline=""
)

pupil_right = canvas.create_oval(
    258, 215,
    281, 247,
    fill=BLACK,
    outline=""
)

highlight_left = canvas.create_oval(
    149, 219,
    157, 227,
    fill=WHITE,
    outline=""
)

highlight_right = canvas.create_oval(
    264, 219,
    272, 227,
    fill=WHITE,
    outline=""
)

cheek_left = canvas.create_oval(
    90, 275,
    135, 300,
    fill=PINK,
    outline=""
)

cheek_right = canvas.create_oval(
    285, 275,
    330, 300,
    fill=PINK,
    outline=""
)

mouth_normal = canvas.create_arc(
    175, 270,
    245, 325,
    start=205,
    extent=130,
    style=tk.ARC,
    outline=BLACK,
    width=4
)

mouth_happy = canvas.create_arc(
    170, 265,
    250, 330,
    start=200,
    extent=140,
    style=tk.ARC,
    outline=BLACK,
    width=5,
    state=tk.HIDDEN
)

mouth_sad = canvas.create_arc(
    175, 290,
    245, 335,
    start=20,
    extent=140,
    style=tk.ARC,
    outline=BLACK,
    width=4,
    state=tk.HIDDEN
)

tongue = canvas.create_oval(
    195, 305,
    225, 345,
    fill=RED,
    outline="#D94D67",
    width=2,
    state=tk.HIDDEN
)

tongue_line = canvas.create_line(
    210, 315,
    210, 340,
    fill="#C83F59",
    width=2,
    state=tk.HIDDEN
)

collar = canvas.create_arc(
    140, 335,
    280, 415,
    start=205,
    extent=130,
    style=tk.ARC,
    outline="#FF5795",
    width=8
)

bell = canvas.create_oval(
    200, 380,
    220, 400,
    fill=YELLOW,
    outline="#D5B946",
    width=2
)

zzz = canvas.create_text(
    310,
    145,
    text="Z",
    fill="#C9C2FF",
    font=("Arial", 20, "bold"),
    state=tk.HIDDEN
)

def show(item):
    canvas.itemconfigure(item, state=tk.NORMAL)

def hide(item):
    canvas.itemconfigure(item, state=tk.HIDDEN)

def expression_normal():
    global happy

    happy = False

    hide(mouth_happy)
    hide(mouth_sad)
    show(mouth_normal)

    hide(cheek_left)
    hide(cheek_right)

def expression_happy():
    global happy

    happy = True

    hide(mouth_normal)
    hide(mouth_sad)
    show(mouth_happy)

    show(cheek_left)
    show(cheek_right)

def close_eyes():
    global eyes_closed

    if eyes_closed:
        return

    eyes_closed = True

    hide(eye_left)
    hide(eye_right)
    hide(pupil_left)
    hide(pupil_right)
    hide(highlight_left)
    hide(highlight_right)

def open_eyes():
    global eyes_closed

    eyes_closed = False

    show(eye_left)
    show(eye_right)
    show(pupil_left)
    show(pupil_right)
    show(highlight_left)
    show(highlight_right)

def blink():
    if sleeping:
        schedule_blink()
        return

    close_eyes()

    root.after(
        random.randint(100, 180),
        open_eyes
    )

    schedule_blink()

def schedule_blink():
    global blink_job

    blink_job = root.after(
        random.randint(2200, 5000),
        blink
    )

def follow_mouse(event):
    if sleeping:
        return

    mouse_x = event.x
    mouse_y = event.y

    eyes = [
        (pupil_left, 154, 231),
        (pupil_right, 270, 231)
    ]

    for pupil, base_x, base_y in eyes:
        dx = mouse_x - base_x
        dy = mouse_y - base_y

        distance = math.sqrt(
            dx * dx + dy * dy
        )

        if distance > 1:
            dx /= distance
            dy /= distance

        max_move = 8

        target_x = base_x + dx * max_move
        target_y = base_y + dy * max_move

        coords = canvas.coords(pupil)

        current_x = (coords[0] + coords[2]) / 2
        current_y = (coords[1] + coords[3]) / 2

        canvas.move(
            pupil,
            target_x - current_x,
            target_y - current_y
        )

def mouse_enter(event):
    if sleeping:
        return

    expression_happy()
    follow_mouse(event)

def mouse_leave(event):
    if not sleeping:
        expression_normal()

    reset_pupils()

def reset_pupils():
    canvas.coords(
        pupil_left,
        143, 215,
        166, 247
    )

    canvas.coords(
        pupil_right,
        258, 215,
        281, 247
    )

def tongue_animation():
    global tongue_out

    tongue_out = True

    show(tongue)
    show(tongue_line)

    root.after(
        900,
        hide_tongue
    )

def hide_tongue():
    global tongue_out

    tongue_out = False

    hide(tongue)
    hide(tongue_line)

def heart(x, y):
    item = canvas.create_text(
        x,
        y,
        text="♥",
        fill=random.choice([
            PINK,
            RED,
            "#C49BFF"
        ]),
        font=(
            "Arial",
            random.randint(16, 24),
            "bold"
        )
    )

    animate_heart(item, 0)

def animate_heart(item, step):
    if step >= 35:
        canvas.delete(item)
        return

    canvas.move(
        item,
        random.uniform(-0.4, 0.4),
        -1.7
    )

    root.after(
        40,
        lambda: animate_heart(item, step + 1)
    )

def special_reaction(event=None):
    expression_happy()
    tongue_animation()

    reset_pupils()

    canvas.move(
        pupil_left,
        15,
        0
    )

    canvas.move(
        pupil_right,
        -15,
        0
    )

    heart(130, 180)
    heart(290, 170)
    heart(210, 130)

    root.after(
        900,
        finish_special_reaction
    )

def finish_special_reaction():
    reset_pupils()
    expression_normal()

def animate_tail():
    global tail_phase

    tail_phase += 0.15

    wag = math.sin(tail_phase) * 18

    canvas.coords(
        tail,
        320, 350,
        370 + wag, 315,
        385 + wag, 270,
        365 + wag, 235
    )

    canvas.coords(
        tail_tip,
        350 + wag,
        220,
        385 + wag,
        255
    )

    root.after(
        35,
        animate_tail
    )

def idle_animation():
    global idle_phase

    idle_phase += 0.055

    bounce = math.sin(idle_phase) * 1.2

    for item in [
        body,
        belly,
        ear_left,
        ear_right,
        inner_left,
        inner_right,
        foot_left,
        foot_right,
        paw_left,
        paw_right,
        eye_left,
        eye_right,
        pupil_left,
        pupil_right,
        highlight_left,
        highlight_right,
        cheek_left,
        cheek_right,
        mouth_normal,
        mouth_happy,
        mouth_sad,
        tongue,
        tongue_line,
        collar,
        bell
    ]:
        canvas.move(
            item,
            0,
            bounce * 0.04
        )

    root.after(
        50,
        idle_animation
    )

def jump():
    global jumping

    if jumping or sleeping:
        return

    jumping = True

    animate_jump(0)

def animate_jump(frame):
    global jumping

    if frame >= 30:
        jumping = False
        return

    if frame < 15:
        movement = -4
    else:
        movement = 4

    pet_parts = [
        body,
        belly,
        ear_left,
        ear_right,
        inner_left,
        inner_right,
        foot_left,
        foot_right,
        paw_left,
        paw_right,
        eye_left,
        eye_right,
        pupil_left,
        pupil_right,
        highlight_left,
        highlight_right,
        cheek_left,
        cheek_right,
        mouth_normal,
        mouth_happy,
        mouth_sad,
        tongue,
        tongue_line,
        collar,
        bell,
        tail,
        tail_tip
    ]

    for item in pet_parts:
        canvas.move(
            item,
            0,
            movement
        )

    root.after(
        30,
        lambda: animate_jump(frame + 1)
    )

def sleep():
    global sleeping

    if sleeping:
        return

    sleeping = True

    expression_normal()
    close_eyes()

    canvas.itemconfigure(
        zzz,
        state=tk.NORMAL
    )

    sleep_animation(0)

def sleep_animation(frame):
    if not sleeping:
        return

    y = 145 - math.sin(frame * 0.08) * 10

    canvas.coords(
        zzz,
        310,
        y
    )

    root.after(
        80,
        lambda: sleep_animation(frame + 1)
    )

def wake():
    global sleeping

    sleeping = False

    open_eyes()
    hide(zzz)
    expression_happy()

    root.after(
        1000,
        expression_normal
    )

def random_behavior():
    if sleeping:
        root.after(
            random.randint(5000, 9000),
            random_behavior
        )
        return

    action = random.choice([
        "heart",
        "heart",
        "jump",
        "happy",
        "tongue",
        "nothing",
        "nothing"
    ])

    if action == "heart":
        heart(
            random.randint(140, 280),
            random.randint(120, 220)
        )

    elif action == "jump":
        jump()

    elif action == "happy":
        expression_happy()

        root.after(
            1000,
            expression_normal
        )

    elif action == "tongue":
        tongue_animation()

    root.after(
        random.randint(4000, 9000),
        random_behavior
    )

def start_drag(event):
    global drag_x, drag_y

    drag_x = event.x
    drag_y = event.y

def drag(event):
    x = root.winfo_x() + event.x - drag_x
    y = root.winfo_y() + event.y - drag_y

    root.geometry(
        f"+{x}+{y}"
    )

menu = tk.Menu(
    root,
    tearoff=False,
    bg="#272139",
    fg="white",
    activebackground="#7058D9",
    activeforeground="white"
)

menu.add_command(
    label="❤️ Give Mochi Love",
    command=lambda: (
        heart(210, 180),
        expression_happy()
    )
)

menu.add_command(
    label="🦘 Make Mochi Jump",
    command=jump
)

menu.add_command(
    label="😛 Cheeky Mode",
    command=special_reaction
)

menu.add_separator()

menu.add_command(
    label="😴 Sleep",
    command=sleep
)

menu.add_command(
    label="☀ Wake Up",
    command=wake
)

def show_menu(event):
    try:
        menu.tk_popup(
            event.x_root,
            event.y_root
        )
    finally:
        menu.grab_release()

canvas.bind(
    "<Motion>",
    follow_mouse
)

canvas.bind(
    "<Enter>",
    mouse_enter
)

canvas.bind(
    "<Leave>",
    mouse_leave
)

canvas.bind(
    "<Double-Button-1>",
    special_reaction
)

canvas.bind(
    "<ButtonPress-1>",
    start_drag
)

canvas.bind(
    "<B1-Motion>",
    drag
)

canvas.bind(
    "<Button-3>",
    show_menu
)

schedule_blink()
animate_tail()
idle_animation()
random_behavior()

root.mainloop()
