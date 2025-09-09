
import tkinter as tk
from tkinter import END, scrolledtext
from PIL import Image, ImageTk, ImageEnhance, ImageDraw

# Only import Action function
from action import Action

def ask():
    import speechtotext
    user_val = speechtotext.speaktotext()
    bot_val = Action(user_val)
    chat_bubble.config(state=tk.NORMAL)
    chat_bubble.insert(END, 'User: ' + str(user_val) + '\n')
    if bot_val:
        chat_bubble.insert(END, 'Bot: ' + str(bot_val) + '\n')
        try:
            import texttospeech
            texttospeech.text_to_speech(bot_val)
        except Exception as e:
            print('TTS error:', e)
    chat_bubble.config(state=tk.DISABLED)

def delete():
    chat_bubble.config(state=tk.NORMAL)
    chat_bubble.delete('1.0', END)
    chat_bubble.config(state=tk.DISABLED)

def send():
    send = input_box.get()
    bot = Action(send)
    chat_bubble.config(state=tk.NORMAL)
    chat_bubble.insert(END, 'User: ' + str(send) + '\n')
    if bot:
        chat_bubble.insert(END, 'Bot: ' + str(bot) + '\n')
        try:
            import texttospeech
            texttospeech.text_to_speech(bot)
        except Exception as e:
            print('TTS error:', e)
    chat_bubble.config(state=tk.DISABLED)

# After the UI loads, play a welcome message
def play_welcome():
    try:
        import texttospeech
        texttospeech.text_to_speech('Hello! I am your AI assistant. How can I help you today?')
    except Exception as e:
        print('TTS error:', e)

# Modern color palette
BG_GRADIENT = "#f0f4fd"
HEADER_BG = "#e3eafc"
ACCENT = "#3a5ba0"
BUTTON_BG = "#3a5ba0"
BUTTON_HOVER = "#27496d"
DELETE_BG = "#e74c3c"
SEND_BG = "#27ae60"
CHAT_BG = "#ffffff"
CHAT_BORDER = "#e3eafc"
FONT = ("Segoe UI", 13)
TITLE_FONT = ("Segoe UI", 24, "bold")

root = tk.Tk()
root.title("Personal AI Assistant")
root.geometry("520x550")
root.config(bg=BG_GRADIENT)
root.resizable(False, False)
root.after(500, play_welcome)

# Header with shadow effect
header = tk.Canvas(root, bg=BG_GRADIENT, highlightthickness=0, height=80)
header.pack(fill='x')
header.create_rectangle(20, 20, 500, 80, fill=HEADER_BG, outline=HEADER_BG, width=0)
header.create_text(260, 50, text="Personal AI Assistant", font=TITLE_FONT, fill=ACCENT)

# Animated GIF or image placeholder (center) with circle mask
image_frame = tk.Frame(root, bg=BG_GRADIENT)
image_frame.pack(pady=(10, 20))
def circle_crop(img, size):
    img = img.resize((size, size), Image.LANCZOS)
    mask = Image.new('L', (size, size), 0)
    draw = ImageDraw.Draw(mask)
    draw.ellipse((0, 0, size, size), fill=255)
    img.putalpha(mask)
    return img
try:
    gif_image = Image.open("paimage.png")
    gif_image = circle_crop(gif_image, 140)
    gif_photo = ImageTk.PhotoImage(gif_image)
    gif_label = tk.Label(image_frame, image=gif_photo, bg=BG_GRADIENT, bd=0, highlightthickness=0)
    gif_label.image = gif_photo
    gif_label.pack()
except Exception:
    gif_label = tk.Label(image_frame, text="[GIF/Video Here]", bg=BG_GRADIENT, fg="#888", width=20, height=7)
    gif_label.pack()

# Conversation area (chat bubble style)
chat_frame = tk.Frame(root, bg=BG_GRADIENT)
chat_frame.pack(padx=24, pady=(0, 10))
# Set height to 5 for a horizontal rectangle look, and width to 56 for a wide box
chat_bubble = scrolledtext.ScrolledText(chat_frame, wrap=tk.WORD, height=5, width=56, font=("Segoe UI", 12), bg=CHAT_BG, fg="#222", bd=0, relief='flat', padx=10, pady=10, highlightbackground=CHAT_BORDER, highlightcolor=CHAT_BORDER, highlightthickness=2)
chat_bubble.pack(fill='x', expand=False)
chat_bubble.config(state=tk.DISABLED)

# Input area with rounded border
input_frame = tk.Frame(root, bg=BG_GRADIENT)
input_frame.pack(pady=(0, 10), padx=24, fill='x')
input_box = tk.Entry(input_frame, font=("Segoe UI", 12), width=32, bd=0, relief='flat', bg="#f7fafd", highlightthickness=2, highlightbackground=ACCENT, highlightcolor=ACCENT)
input_box.pack(side='left', fill='x', expand=True, ipady=10, padx=(0, 12))

# Button hover effect
def on_enter(e, btn, color):
    btn['background'] = color

def on_leave(e, btn, color):
    btn['background'] = color

# Buttons with icons
button_frame = tk.Frame(root, bg=BG_GRADIENT)
button_frame.pack(pady=(0, 30))

ask_icon = "\U0001F50A"  # Speaker
send_icon = "\u27A4"     # Send arrow
trash_icon = "\U0001F5D1" # Trash bin

ask_button = tk.Button(button_frame, text=f"{ask_icon}  ASK", font=FONT, bg=BUTTON_BG, fg="white", width=12, bd=0, relief='flat', activebackground=BUTTON_HOVER, activeforeground='white', cursor='hand2', command=ask)
ask_button.grid(row=0, column=0, padx=8)
ask_button.bind("<Enter>", lambda e: on_enter(e, ask_button, BUTTON_HOVER))
ask_button.bind("<Leave>", lambda e: on_leave(e, ask_button, BUTTON_BG))

delete_button = tk.Button(button_frame, text=f"{trash_icon}  DELETE", font=FONT, bg=DELETE_BG, fg="white", width=12, bd=0, relief='flat', activebackground="#b52a2a", activeforeground='white', cursor='hand2', command=delete)
delete_button.grid(row=0, column=1, padx=8)
delete_button.bind("<Enter>", lambda e: on_enter(e, delete_button, "#b52a2a"))
delete_button.bind("<Leave>", lambda e: on_leave(e, delete_button, DELETE_BG))

send_button = tk.Button(button_frame, text=f"{send_icon}  SEND", font=FONT, bg=SEND_BG, fg="white", width=12, bd=0, relief='flat', activebackground="#388e3c", activeforeground='white', cursor='hand2', command=send)
send_button.grid(row=0, column=2, padx=8)
send_button.bind("<Enter>", lambda e: on_enter(e, send_button, "#388e3c"))
send_button.bind("<Leave>", lambda e: on_leave(e, send_button, SEND_BG))

root.mainloop()
