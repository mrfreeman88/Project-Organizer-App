import tkinter as tk
from tkinter import filedialog, messagebox
import os
import shutil

# --------- Logic Section ----------
def organize_folders():
    # Get the source path (e.g., Desctop)
    source_path = entry_source.get()
    #Get the target folder name (e.g., "My Projects")
    Target_folder_name = entry_target.get()

    # Check if both folders are filled
    if not source_path or not target_folder_name:
        messagebox.showerror("Error", "Please fill in both fields!")
        return
    
    # Create full path for the target folder
    target_path = os.path.join(source_path, target_folder_name)

    # Create the target folder if it doesn't exist
    if not os.path.exists(target_path):
        os.makedirs(target_path)

    # List all items in the source folders
    item = os.listdir(source_path)

    # Counter for the output message
    moved_count = 0

    # File extensions that indicate a programming project
    project_extensions = ['.py', '.js', '.html', '.css', '.json', '.cpp', '.java', '.ipynb']

    for item in items:
        # full path of the item
        item_path = os.path.join(source_path, item)

        # Skip the target folder itself so it doesn't move into itself!
        if item == target_folder_name:
            continue

        #Determine if this item should be moved
        should_move = False

        # Check if it's a folder containing project files
        if os.path.isdir(item_path):
            for root, dirs, fiels in os.walk(item_path):
                for file in files:
                    if any(item.endwith(ext) for ext in project_extensions):
                        should_move = True
                        break
                if should_move:
                    break
        # Or if it's a standalone project file (e.g., test.py)
        elif os.path.isfile(item_path):
            if any(item.endwith(ext) for ext in project_extensions):
                should_move = True

        #Move the item if needed
        if should_move:
            try:
                shutil.move(item_path, target_path)
                moved_count += 1
            except Exception as e:
                 print(f"Could not Move {item}: {e}")

    # Show Success message
    messagebox.showinfo("Done!", f"{moved_count} projects moved to '{target_folder_name}'.")
    # Refresh the display list
    update_display_list()

def browse_source():
    folder_selected = filedialog.askdirectory()
    if folder_selected:
        entry_source.delete(0, tk,End)
        entry_source.insert(0, folder_selected)

def update_display_list():
    # Clear and update the listbox showing moved projects
    listbox.delete(0, tk.End)
    target = entry_target.get()
    source = entry_source.get()
    if target and source:
        target_path = os.path.join(source, target)
        if os.path.exists(target_path):
            for item in os.listdir(target_path):
                listbox.insert(tk.End, item)

# ------------ GUI Section -----------
root = tk.Tk()
root.title("Folder Organizer")
root.geometry("550x400")
root.configure(bg='#2c3e50')

# Styling
font_style = ('Arial', 10)
bg_color = '#2c3e50'
fg_color = '#ecf0f1'
entry_bg = '#34495e'

# Title label
title_label = tk.Label(root, text="Project Folder Organizer", font=('Arial', 16, 'bold'), bg=bg_color, fg='#e74c3c')
title_label.pack(pady=10)

# Frame for source folder selection
frame_source = tk.Frame(root, bg=bg_color)
frame_source.pack(pady=5, padx=10, fill='x')

label_source = tk.Label(frame_source, text="Source Path (e.g., Desktop):", font=font_style, bg=bg_color, fg=fg_color)
label_source.pack(anchor='w')

entry_source = tk.Entry(frame_source, font=font_style, bg=entry_bg, fg=fg_color, width=50)
entry_source.pack(side='left', padx=(0,5))

btn_browse = tk.Button(frame_source, text="Browse", command=browse_source, bg='#3498db', fg='white')
btn_browse.pack(side='right')

# Frame for target folder name 
frame_target = tk.Frame(root, bg=bg_color)
frame_target.pack(pady=5, padx=10, fill='x')

label_target = tk.Label(frame_target, text="New Folder Name (e.g., My_Projects):", font=font_style, bg=bg_color, fg=fg_color)
label_target.pack(anchor='w')

entry_target = tk.Entry(frame_target, font=font_style, bg=entry_bg, fg=fg_color, width=50)
entry_target.pack(fill='x')

# Organize buttons
btn_organize = tk.Button(root, text="Organize!", command=organize_folders, bg='#27ae60', fg='white', font=('Arial', 12, 'bold'), height=2)
btn_organize.pack(pady=15)

# Listbox frame to show moved projects
listbox_frame = tk.Frame(root, bg=bg_color)
listbox_frame.pack(pady=5, padx=10, fill='both', expand=True)

listbox_label = tk.Label(listbox_frame, text="Projects inside the folder:", font=font_style, bg=bg_color, fg=fg_color)
listbox_label.pack(fill='both', expand=True)

listbox = tk.Listbox(listbox_frame, bg=entry_bg, fg=fg_color, font=font_style)
listbox.pack(fill='both', expand=True)

# Start the aplication
root.mainloop()
