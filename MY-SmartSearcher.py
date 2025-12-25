import os
from PIL import Image
import io
import fitz
from PIL import Image
import pytesseract
from random import randint as rnd
import customtkinter as ctk
from PIL import Image, ImageTk
from SearchFunctions import *
from SettingsForm import *
import os
import subprocess
import sys
#Variables
current_dir = os.path.dirname(os.path.abspath(__file__))
DirectorytoIndex="D:\\All Projects\\AI\\Built models\\Read scanned images\\Lookup"
IndexDirectory='D:\\All Projects\\AI\\Built models\\Read scanned images\\IndexDirectory'
IndexDirectory=os.path.join(current_dir,"IndexDirectory")
if not os.path.exists(IndexDirectory):  # Check if directory exists
    os.makedirs(IndexDirectory)
Settings=GetSettings()
# Setup the main window
ctk.set_appearance_mode(Settings["Mode"])  # Modes: "light", "dark", "system"
ctk.set_default_color_theme("blue")  # Themes: "blue", "green", "dark-blue"
root = ctk.CTk()  # Use customtkinter window instead of Tk()
root.geometry("400x300")
root.title("MY-SmartSearcher")
screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()
window_width = int(screen_width * 5/12)
window_height = int(screen_height * 5/12)
pos_x = (screen_width - window_width) // 2
pos_y = (screen_height - window_height) // 2
# Create a modern label
#frame = ctk.CTkFrame(root)
#frame.pack(pady=20, padx=20, fill="x")
def getsettings():
    launchSettingsForm(root)
    on_entry_click(None)
frame = ctk.CTkFrame(root,fg_color="transparent")
frame.pack(pady=20, padx=20, fill="x")
SettingsBTN = ctk.CTkButton(frame, text="Settings",command=getsettings, width=40)
SettingsBTN.pack(side="left", padx=15,fill="x", expand=False)
label = ctk.CTkLabel(frame, text="Welcome !", font=("Arial", 18))
label.pack(side="left", padx=205)
items_list = []
button_references = [] 
def open_file(file_path):
    try:
        if sys.platform.startswith("win"):  # Windows
            os.startfile(file_path)
        elif sys.platform.startswith("darwin"):  # macOS
            subprocess.run(["open", file_path])
        elif sys.platform.startswith("linux"):  # Linux
            subprocess.run(["xdg-open", file_path])
        else:
            print("Unsupported OS")
    except Exception as e:
        print(f"Error opening file: {e}")

def on_item_click(item):
    open_file(str(item))
    #label.configure(text=f"You selected: {item}")
def remove_buttons():
    for btn in button_references:
        btn.destroy()  # Remove button from UI
    button_references.clear()  # Clear the list
    items_list.clear()
def loadItems():
    for item in items_list:
        btn = ctk.CTkButton(scroll_frame, text=item, command=lambda i=item: on_item_click(i))
        btn.pack(pady=3, fill="x", padx=10)
        button_references.append(btn)  # Store reference
# Create a modern button
#button = ctk.CTkButton(root, text="Click Me")
#button.pack()
#Search
def on_entry_click(event):
    if entry.get() == "Look for a word" and event!=None:
        entry.delete(0, "end")  # Clear text
    if Settings["Mode"]=="dark":
            entry.configure(text_color="white")
    else :
            entry.configure(text_color="black")

def on_focus_out(event):
    if not entry.get():
        entry.insert(0, "Look for a word")
        entry.configure(text_color="gray")
def SearchForWord():
   # launchSettingsForm(root)
   # return
    word=entry.get()
    global label2
    #if len(word)<1:
        #on_focus_out(None)
    #    return
    doEverthing(DirectorytoIndex,IndexDirectory)
    #print(Settings.keys())
    #value = Settings.get('SearchByContent', "Key not found!")
    #print(value)
    #print(word)
    results,bk= Search(IndexDirectory,word,fromname=Settings["SearchByTitle"],fromcontent=Settings["SearchByContent"])
    label2.configure(text=f"Results({len(results)}):")
    if bk:
        remove_buttons()
        for res in results:
            items_list.append(res)
        loadItems()
       # textres=f"Results for {word}:"
       # for rs in results:
       #     textres+='\n'+rs
       # label2.configure(text=f"{textres}")

frame = ctk.CTkFrame(root,fg_color="transparent")
frame.pack(pady=20, padx=20, fill="x")

# Search Entry (Text Box)
entry = ctk.CTkEntry(frame, width=250,height=30, font=("Arial", 22))
entry.insert(0, "Look for a word")  # Placeholder text
entry.configure(text_color="gray")
entry.bind("<FocusIn>", on_entry_click)
entry.bind("<FocusOut>", on_focus_out)
entry.pack(side="left", padx=15,fill="x", expand=True)

# Load Search Icon
search_icon = Image.open(os.path.join(current_dir,"search_icon.png"))  # Use any search icon
search_icon = search_icon.resize((20, 20))
search_icon = ImageTk.PhotoImage(search_icon)

# Search Button with Icon
search_button = ctk.CTkButton(frame, image=search_icon, text="",command=SearchForWord, width=40)
search_button.pack(side="left", padx=15)

label2 = ctk.CTkLabel(root, text="Results:", font=("Arial", 18))
label2.pack(pady=20)
scroll_frame = ctk.CTkScrollableFrame(root, width=380, height=250)
scroll_frame.pack(pady=10, padx=10, fill="both", expand=True)    
#root.wm_attributes("-zoomed", True)  # Alternative zoomed mode
#print(root.winfo_screenheight()*1/2)
root.geometry(f"{window_width}x{window_height}+{pos_x}+{pos_y}")
on_focus_out(None)
#root.attributes("-fullscreen", True)
# Run the app
root.mainloop()