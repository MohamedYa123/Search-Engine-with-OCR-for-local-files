import customtkinter as ctk
import pickle
Settings={"Mode":"light","SearchByTitle":True,"SearchByContent":True,"Directory":"D:\All Projects\AI\Built models\Read scanned images\Lookup"}
avmodes=["light", "dark"]#, "blue"]
truefalse=[True,False]
tr=[]
text_var=[]
entry=None
def GetSettings():
    global Settings
    try:
        with open('Settings.pkl', 'rb') as file:
            Settings=pickle.load(file)
    except:
        []
    SaveSettings()
    return Settings
def SaveSettings():
    with open('Settings.pkl', 'wb') as file:
        pickle.dump(Settings, file)  # Save the dictionary to the file
        #Apply Settings
        ctk.set_appearance_mode(Settings["Mode"])
        if entry!=None and entry.winfo_exists():
            if Settings["Mode"]=="dark":
                entry.configure(text_color="white")
            else :
                entry.configure(text_color="black")
def on_combobox_selectMode(choice):
    Settings["Mode"]=choice#avmodes[choice]
    SaveSettings()
   # []
def on_combobox_searchbytitle(choice):
    Settings["SearchByTitle"]=choice=="True"#truefalse[choice]
   # []
def on_combobox_searchbycontent(choice):
    Settings["SearchByContent"]=choice=="True"#truefalse[choice]
   # []
def block_typing(event):
    return "break"  # Prevents any key input
def remove_focus(event):
    tr.focus()
  # Block all key presses
def on_text_change(*args):
    Settings["Directory"]=text_var.get()
    #print("Text modified:", text_var.get())
def launchSettingsForm(root):
    global tr
    global text_var
    global entry
    new_window = ctk.CTkToplevel(root)  # Create a new top-level window
    tr=new_window
    #new_window.geometry(f"300x200")
    new_window.title("Settings")
    pos_x2 = (new_window.winfo_screenwidth()-700) // 2
    pos_y2 = (new_window.winfo_screenheight()-400) // 2
    new_window.geometry(f"700x400+{pos_x2}+{pos_y2}")
    #label = ctk.CTkLabel(new_window, text="This is a new window")
    #label.pack(pady=20)
    frame = ctk.CTkFrame(new_window,fg_color="transparent")
    frame.pack(pady=20, padx=20, fill="x")
    LabelMODE = ctk.CTkLabel(frame,text="Mode:", font=("Arial", 18))
    LabelMODE.pack(side="left", padx=15)
    Combo = ctk.CTkComboBox(frame,values=avmodes,command=on_combobox_selectMode)#,variable=Settings["Mode"])
    Combo.bind("<Key>", block_typing)
    Combo.bind("<FocusIn>", remove_focus)
    Combo.set(Settings["Mode"])#avmodes.index(Settings["Mode"]))
    #Combo._text_variable.set(Settings["Mode"])
    Combo.pack(side="left", padx=15,fill="x", expand=True)
    frame = ctk.CTkFrame(new_window,fg_color="transparent")
    frame.pack(pady=20, padx=20, fill="x")
    LabelMODE = ctk.CTkLabel(frame,text="Search by Title:", font=("Arial", 18))
    LabelMODE.pack(side="left", padx=15)
    Combo = ctk.CTkComboBox(frame,values=["True","False"],command=on_combobox_searchbytitle)
    Combo.bind("<Key>", block_typing)
    Combo.bind("<FocusIn>", remove_focus)
    Combo.set(str(Settings["SearchByTitle"]))
    Combo.pack(side="left", padx=15,fill="x", expand=True)
    LabelMODE = ctk.CTkLabel(frame,text="Search by Content:", font=("Arial", 18))
    LabelMODE.pack(side="left", padx=15)
    Combo = ctk.CTkComboBox(frame,values=["True","False"],command=on_combobox_searchbycontent)
    Combo.bind("<Key>", block_typing)
    Combo.bind("<FocusIn>", remove_focus)  # Completely disable text input
    Combo.set(str(Settings["SearchByContent"]))
    Combo.pack(side="left", padx=15,fill="x", expand=True)
    frame = ctk.CTkFrame(new_window,fg_color="transparent")
    frame.pack(pady=20, padx=20, fill="x")
    LabelMODE = ctk.CTkLabel(frame,text="Directory Look up:", font=("Arial", 18))
    LabelMODE.pack(side="left", padx=15)
    entry = ctk.CTkEntry(frame, width=250,height=30, font=("Arial", 14))
      # Placeholder text
    text_var = ctk.StringVar()
    text_var.trace_add("write", on_text_change)
    entry.configure(text_color="yellow",textvariable=text_var)
    if Settings["Mode"]=="dark":
            entry.configure(text_color="white")
    else :
            entry.configure(text_color="black")
    entry.insert(0, Settings["Directory"])
    entry.pack(side="left", padx=15,fill="x", expand=True)
    new_window.grab_set()  # Prevent interaction with other windows
    root.wait_window(new_window)  # Pause execution until modal is closed
    SaveSettings()