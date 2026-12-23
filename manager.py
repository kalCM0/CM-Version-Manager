#CM Version Manager v1.1 — Madden NFL 08 PC created by kalCM.
#Decode and export main-menu version branding (ver.dat) using the
#CRC32-derived XOR key from the active DB_TEMPLATES.dat.
#Existing files are never overwritten.

import tkinter as tk
import customtkinter as ctk
from tkinter import filedialog, messagebox
from pathlib import Path
import zlib

# --- Version file encoding and decoding ---

def key_for(path, allow_custom_name=False):
    path = Path(path)
    if not allow_custom_name and path.name.lower() != "db_templates.dat":
        raise ValueError('Please select DB_TEMPLATES.dat or allow non-standard database filenames.')
    if path.stat().st_size == 0:
        raise ValueError('The selected database file is empty.')
    # Madden uses CRC32 initialized with 0xFFFFFFFF, not the default seed.
    crc = 0xffffffff
    with open(path,'rb') as f:
        for chunk in iter(lambda:f.read(1024*1024),b''):
            crc = zlib.crc32(chunk,crc)
    # The four-byte key is applied in big-endian order.
    return crc.to_bytes(4,'big')

def transform(data,key):
    # Repeating XOR is symmetric: the same operation encodes and decodes.
    return bytes(b ^ key[i%4] for i,b in enumerate(data))

def encode(version,key):
    # The 31-character limit reflects observed in-game tested behavior.
    if not 1 <= len(version) <= 31:
        raise ValueError('Version text must contain 1–31 characters.')
    if any(not 32 <= ord(c) <= 126 for c in version):
        raise ValueError('Version text must contain only printable ASCII characters.')
    data = version.encode('ascii')
    return transform(data,key)

def decode(data,key):
    if not 1 <= len(data) <= 31:
        raise ValueError('Unsupported ver.dat length (expected 1–31 bytes).')
    raw=transform(data,key)
    if any(not 32 <= b <= 126 for b in raw):
        raise ValueError('Invalid decoded text. Check that DB_TEMPLATES.dat matches this ver.dat.')
    return raw.decode('ascii')

# --- Graphical interface ---

def main():
    ctk.set_appearance_mode("dark")
    ctk.set_default_color_theme("blue")
    root=ctk.CTk()
    root.title('CM Version Manager v1.1') 
    icon_path = Path(__file__).resolve().parent / "CMVER.ico"
    if icon_path.is_file():
        root.iconbitmap(str(icon_path))     
    root.geometry('720x405')
    root.minsize(580,405) 
    frame=ctk.CTkFrame(root)
    frame.pack(fill='both', expand=True, padx=5, pady=5)
    frame.columnconfigure(0,weight=1)
    db=tk.StringVar()
    db_valid = False
    # Keep separate dialog locations for this session only.
    last_db_dir = str(Path.home())
    last_open_dir = str(Path.home())
    last_export_dir = str(Path.home())
    allow_custom_name = tk.BooleanVar(value=False)
    status=tk.StringVar(value='Select the active DB_TEMPLATES.dat to begin.')
    keylabel=tk.StringVar(value='XOR key: —')

    # --- Database and file operations ---

    def choose():
        nonlocal db_valid, last_db_dir
        p = filedialog.askopenfilename(
            title='Select active DB_TEMPLATES.dat',
            filetypes=[('DAT files','*.dat'),('All files','*')],
            initialdir=last_db_dir
        )
        if p:
            last_db_dir = str(Path(p).parent)
            db.set(p)
            db_valid = False
            try:
                keylabel.set('XOR key: ' + key_for(p, allow_custom_name.get()).hex(' ').upper())
                status.set('Database selected. Open a version file or enter new text.')
                db_valid = True
            except Exception as e:
                keylabel.set('XOR key: —')
                status.set(str(e))
                messagebox.showerror('Invalid database', str(e))
            update_export_state()

    def getkey():
        if not db.get(): 
            raise ValueError('Select the active DB_TEMPLATES.dat first.')
        return key_for(db.get(), allow_custom_name.get())
    
    def load():
        nonlocal last_open_dir
        try:
            k=getkey(); p=filedialog.askopenfilename(
                title='Open ver.dat',
                filetypes=[('DAT files','*.dat'),('All files','*')],
                initialdir=last_open_dir
            );
            if p:
                last_open_dir = str(Path(p).parent)
                decoded_text = decode(Path(p).read_bytes(), k)
                version_entry.delete(0, tk.END)
                version_entry.insert(0, decoded_text)
                update_counter()
                status.set('Decoded: ' + p)
        except Exception as e: 
            messagebox.showerror('Cannot decode',str(e))
        
    def save():
        nonlocal last_export_dir
        try:
            k=getkey()
            data = encode(version_entry.get(), k)
            keylabel.set('XOR key: '+k.hex(' ').upper())
            p=filedialog.asksaveasfilename(
                title='Export to a staging folder',
                initialfile='ver.dat',
                defaultextension='.dat',
                filetypes=[('DAT files','*.dat')],
                initialdir=last_export_dir,
                )
            if not p:
                return
            last_export_dir = str(Path(p).parent)
            target=Path(p)
            if target.name.lower()!='ver.dat': 
                raise ValueError('Export filename must be ver.dat.')
            if target.exists(): 
                raise ValueError('File already exists. Choose an empty staging folder to preserve existing files.')
            # Protects existing files even after check above.
            with target.open('xb') as f:
                f.write(data)
            status.set('Exported: '+str(target))
            messagebox.showinfo('Export complete','Copy the exported ver.dat into Documents\\Madden NFL 08 after backing up any existing version file. Restart Madden.')
        except Exception as e:
            messagebox.showerror('Cannot export',str(e))

    def revalidate_database():
        nonlocal db_valid
        if db.get():
            try:
                key = key_for(db.get(), allow_custom_name.get())
                keylabel.set('XOR key: ' + key.hex(' ').upper())
                db_valid = True
                status.set('Database selected.')
            except Exception as e:
                db_valid = False
                keylabel.set('XOR key: —')
                status.set(str(e))
        else:
            db_valid = False
        update_export_state()

    def copy_key():
        try:
            key = getkey().hex(' ').upper()
            root.clipboard_clear()
            root.clipboard_append(key)
            status.set('XOR key copied to clipboard: ' + key)
        except Exception as e:
            messagebox.showerror('Cannot copy key', str(e))

# --- Input validation and live counter ---

    def update_export_state():
        version = version_entry.get()
        valid_length = 1 <= len(version) <= 31
        valid_ascii = all(32 <= ord(c) <= 126 for c in version)
        if db_valid and valid_length and valid_ascii:
            export_button.configure(state="normal")
        else:
            export_button.configure(state="disabled")

    def update_counter(event=None):
        length = len(version_entry.get())
        counter_label.configure(text=f"{length} / 31 characters")
        if length > 31 : 
            counter_label.configure(text_color="#FF5555")
        else : 
            counter_label.configure(text_color="#A0A0A0")
        update_export_state()

    # --- Widget layout ---

    ctk.CTkLabel(
        frame,
        text='CM Version Manager', 
        font=('Segoe UI', 26, 'bold'),
        ).grid(row=0,column=0,columnspan=2,sticky='w',padx=15,pady=(15,0))
    ctk.CTkLabel(frame,text='Madden NFL 08 • Version branding for main menu text').grid(row=1,column=0,columnspan=2,sticky='w',padx=15,pady=(0,16))
    ctk.CTkLabel(frame,text='Active DB_TEMPLATES.dat').grid(row=2,column=0,sticky='w',padx=15)
    ctk.CTkEntry(
        frame,
        textvariable=db,
        state='readonly',
        corner_radius=20,
        border_width=1,
        ).grid(row=3,column=0,sticky='ew',padx=(15,0))
    ctk.CTkButton(
        frame,
        text='Browse…',
        command=choose,
        corner_radius=20,
        ).grid(row=3,column=1,padx=(8,15))
    ctk.CTkLabel(frame,textvariable=keylabel).grid(row=4,column=0,sticky='w',padx=(15,0),pady=(4,12))
    ctk.CTkButton(
        frame,
        text='Copy key',
        command=copy_key,
        corner_radius=20,
        height=24,
        width=80,
    ).grid(row=4,column=1,sticky='e',padx=(8,15),pady=(4,12))
    ctk.CTkCheckBox(
        frame,
        text="Allow non-standard database filenames",
        variable=allow_custom_name,
        command=revalidate_database,
        checkbox_width=18,
        checkbox_height=18,
        ).grid(row=5,column=0,columnspan=2,sticky='w',padx=15,pady=(0,12))
    ctk.CTkLabel(frame,text='Version text (exactly as displayed)').grid(row=6,column=0,sticky='w',padx=(15,0))
    counter_label = ctk.CTkLabel(frame,text="0 / 31 characters", text_color="#A0A0A0")
    counter_label.grid(row=6,column=0,sticky='e')
    version_entry = ctk.CTkEntry(
        frame,
        placeholder_text='e.g. CM0.1',
        placeholder_text_color="#808080",
        corner_radius=20,
        border_width=1,
        )
    version_entry.grid(row=7,column=0,sticky='ew',padx=(15,0))
    version_entry.bind("<KeyRelease>", update_counter)

    # --- Version entry context menu ---

    context_menu = tk.Menu(
        root,
        tearoff=0,
        bg="#292929",
        fg="#FFFFFF",
        activebackground="#1F6AA5",
        activeforeground="#FFFFFF",
    )

    def cut_text():
        version_entry._entry.event_generate("<<Cut>>")
        update_counter()

    def copy_text():
        version_entry._entry.event_generate("<<Copy>>")

    def paste_text():
        version_entry._entry.event_generate("<<Paste>>")
        update_counter()

    def select_all():
        version_entry.select_range(0, tk.END)
        version_entry.icursor(tk.END)
    context_menu.add_command(
        label="Cut",
        accelerator="Ctrl+X",
        command=cut_text,
    )
    context_menu.add_command(
        label="Copy",
        accelerator="Ctrl+C",
        command=copy_text,
    )
    context_menu.add_command(
        label="Paste",
        accelerator="Ctrl+V",
        command=paste_text,
    )
    context_menu.add_separator()
    context_menu.add_command(
        label="Select All",
        accelerator="Ctrl+A",
        command=select_all,
    )
    
    def show_context_menu(event):
        version_entry.focus_set()
        try:
            context_menu.tk_popup(event.x_root, event.y_root)
        finally:
            context_menu.grab_release()
    version_entry.bind("<Button-3>", show_context_menu)

    # --- File action buttons and status ---

    ctk.CTkButton(
        frame,
        text='Open ver.dat…',
        command=load,
        corner_radius=20,
        ).grid(row=7,column=1,padx=(8,15))
    export_button = ctk.CTkButton(
        frame,
        text='Export ver.dat…',
        command=save,
        corner_radius=20,
        state="disabled",
    )
    export_button.grid(row=8,column=0,sticky='w',padx=15,pady=16)
    ctk.CTkLabel(
        frame,
        textvariable=status,
        wraplength=540,
        ).grid(row=9,column=0,columnspan=2,sticky='w',padx=15)
    root.mainloop()
if __name__=='__main__':
    main()
