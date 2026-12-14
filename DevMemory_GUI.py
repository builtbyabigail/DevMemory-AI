import tkinter as tk
from tkinter import ttk, simpledialog, messagebox
from datetime import datetime

# ==============================
# MAIN WINDOW
# ==============================

root = tk.Tk()
root.title("DevMemory AI")
root.geometry("850x850")
root.minsize(650, 650)
root.configure(bg="#F3E8FF")

BG = "#F3E8FF"
PURPLE = "#6A1B9A"
DARK_PURPLE = "#542080"
WHITE = "#FFFFFF"

# Scrollable area
main_canvas = tk.Canvas(root, bg=BG, highlightthickness=0)
main_canvas.pack(side="left", fill="both", expand=True)

scrollbar = ttk.Scrollbar(
    root,
    orient="vertical",
    command=main_canvas.yview
)
scrollbar.pack(side="right", fill="y")

main_canvas.configure(yscrollcommand=scrollbar.set)

content_frame = tk.Frame(main_canvas, bg=BG)


window_id = main_canvas.create_window(
    (0, 0),
    window=content_frame,
    anchor="n"
)

def update_scroll(event):
    main_canvas.configure(scrollregion=main_canvas.bbox("all"))

def resize_content(event):
    main_canvas.itemconfig(window_id, width=event.width)

def on_mousewheel(event):
    main_canvas.yview_scroll(
        int(-1 * (event.delta / 120)),
        "units"
    )

content_frame.bind("<Configure>", update_scroll)
main_canvas.bind("<Configure>", resize_content)
main_canvas.bind_all("<MouseWheel>", on_mousewheel)


# ==============================
# HEADER
# ==============================

heading = tk.Label(
    content_frame,
    text="DevMemory AI",
    font=("Segoe UI", 28, "bold"),
    bg=BG,
    fg=PURPLE
)
heading.pack(pady=(25, 5))

subtitle = tk.Label(
    content_frame,
    text="Your Personal Developer Memory Assistant",
    font=("Segoe UI", 12),
    bg=BG,
    fg="#555555"
)
subtitle.pack(pady=(0, 20))


# ==============================
# NEW WORK SESSION FORM
# ==============================

form_frame = tk.Frame(
    content_frame,
    bg=WHITE,
    padx=25,
    pady=20,
    highlightbackground="#D8B4E8",
    highlightthickness=1
)
form_frame.pack(fill="x", padx=35, pady=10)

form_title = tk.Label(
    form_frame,
    text="New Work Session",
    font=("Segoe UI", 19, "bold"),
    bg=WHITE,
    fg=DARK_PURPLE
)
form_title.grid(
    row=0, column=0, columnspan=2,
    sticky="w", pady=(0, 18)
)

def create_label(parent, text, row, column):
    label = tk.Label(
        parent,
        text=text,
        font=("Segoe UI", 11, "bold"),
        bg=WHITE,
        fg="#444444"
    )
    label.grid(
        row=row, column=column,
        sticky="w", padx=10, pady=(8, 3)
    )

def create_entry(parent, row, column):
    entry = tk.Entry(
        parent,
        font=("Segoe UI", 11),
        width=30,
        relief="solid",
        bd=1
    )
    entry.grid(
        row=row, column=column,
        sticky="ew", padx=10, pady=(3, 8),
        ipady=6
    )
    return entry

form_frame.grid_columnconfigure(0, weight=1)
form_frame.grid_columnconfigure(1, weight=1)

create_label(form_frame, "Project Name", 1, 0)
project_entry = create_entry(form_frame, 2, 0)

create_label(form_frame, "Task Name", 1, 1)
task_entry = create_entry(form_frame, 2, 1)

create_label(form_frame, "Problem Faced", 3, 0)
problem_entry = create_entry(form_frame, 4, 0)

create_label(form_frame, "Completed Work", 3, 1)
completed_entry = create_entry(form_frame, 4, 1)

create_label(form_frame, "Task Status", 5, 0)

status_var = tk.StringVar(value="Pending")

status_menu = ttk.Combobox(
    form_frame,
    textvariable=status_var,
    values=["Pending", "In Progress", "Completed"],
    state="readonly",
    font=("Segoe UI", 11),
    width=27
)
status_menu.grid(
    row=6, column=0,
    sticky="w", padx=10, pady=(3, 12)
)


# ==============================
# SAVE SESSION
# ==============================

def save_session():
    project = project_entry.get().strip()
    task = task_entry.get().strip()
    problem = problem_entry.get().strip()
    completed = completed_entry.get().strip()
    status = status_var.get()

    if not project or not task or not problem or not completed:
        messagebox.showwarning(
            "Missing Information",
            "Please fill in all fields!"
        )
        return

    date_time = datetime.now().strftime("%d-%m-%Y %I:%M %p")

    with open("sessions.txt", "a", encoding="utf-8") as file:
        file.write("\n--- NEW WORK SESSION ---\n")
        file.write("Project: " + project + "\n")
        file.write("Date & Time: " + date_time + "\n")
        file.write("Task: " + task + "\n")
        file.write("Problem: " + problem + "\n")
        file.write("Completed: " + completed + "\n")
        file.write("Status: " + status + "\n")

    messagebox.showinfo(
        "Success",
        "Work session saved successfully!"
    )

    project_entry.delete(0, tk.END)
    task_entry.delete(0, tk.END)
    problem_entry.delete(0, tk.END)
    completed_entry.delete(0, tk.END)
    status_var.set("Pending")


save_button = tk.Button(
    form_frame,
    text="＋ Save Work Session",
    font=("Segoe UI", 12, "bold"),
    bg=PURPLE,
    fg=WHITE,
    activebackground="#7D3C98",
    activeforeground=WHITE,
    relief="flat",
    cursor="hand2",
    padx=20,
    pady=12,
    command=save_session
)
save_button.grid(
    row=7, column=0, columnspan=2,
    pady=(10, 5)
)


# ==============================
# SESSION DATA HELPER
# ==============================

def read_sessions():
    with open("sessions.txt", "r", encoding="utf-8") as file:
        content = file.read()

    return [
        session.strip()
        for session in content.split("--- NEW WORK SESSION ---")
        if session.strip()
    ]


def get_field(session, field_name):
    for line in session.splitlines():
        if line.startswith(field_name + ":"):
            return line.split(":", 1)[1].strip()
    return ""


# ==============================
# VIEW SESSIONS
# ==============================

def view_sessions():
    try:
        sessions = read_sessions()

        if not sessions:
            messagebox.showinfo(
                "Work Sessions",
                "No sessions found!"
            )
            return

        result = "\n\n--------------------\n\n".join(sessions)

        show_sessions_window("Previous Work Sessions", sessions)

    except FileNotFoundError:
        messagebox.showwarning(
            "Not Found",
            "No session file found!"
        )


# ==============================
# SEARCH SESSIONS
# ==============================

def search_sessions():
    search_name = simpledialog.askstring(
        "Search Work Sessions",
        "Enter Project Name:",
        parent=root
    )

    if not search_name:
        return

    try:
        sessions = read_sessions()

        matching = [
            session for session in sessions
            if search_name.lower() in get_field(
                session, "Project"
            ).lower()
        ]

        if matching:
         show_sessions_window("Project Search Results", matching)
        else:
            messagebox.showinfo(
                "No Results",
                "No matching work sessions found!"
            )

    except FileNotFoundError:
        messagebox.showwarning(
            "Not Found",
            "No session file found!"
        )
        # SEARCH BY TASK OR PROBLEM

def search_task_problem():
    keyword = simpledialog.askstring(
        "Search by Task or Problem",
        "Enter a Task or Problem keyword:",
        parent=root
    )

    if not keyword or not keyword.strip():
        return

    try:
        sessions = read_sessions()

        matching = [
            session for session in sessions
            if keyword.strip().lower() in (
                get_field(session, "Task") + " " +
                get_field(session, "Problem")
            ).lower()
        ]

        if matching:
         show_sessions_window("Task / Problem Search Results", matching)
        else:
            messagebox.showinfo(
                "No Results",
                "No matching tasks or problems found!"
            )

    except FileNotFoundError:
        messagebox.showwarning(
            "Not Found",
            "No session file found!"
        )


# ==============================
# FILTER SESSIONS
# ==============================

def filter_sessions():
    selected_status = simpledialog.askstring(
        "Filter Work Sessions",
        "Enter Status (Pending / In Progress / Completed):",
        parent=root
    )

    if not selected_status:
        return

    selected_status = selected_status.strip().lower()

    if selected_status not in [
        "pending", "in progress", "completed"
    ]:
        messagebox.showwarning(
            "Invalid Status",
            "Please enter Pending, In Progress, or Completed."
        )
        return

    try:
        sessions = read_sessions()

        matching = [
            session for session in sessions
            if get_field(session, "Status").lower()
            == selected_status
        ]

        if matching:
         show_sessions_window("Filtered Work Sessions", matching)
        else:
            messagebox.showinfo(
                "No Results",
                "No sessions found with this status!"
            )

    except FileNotFoundError:
        messagebox.showwarning(
            "Not Found",
            "No session file found!"
        )


# ==============================
# DELETE SESSION
# ==============================

def delete_session():
    project_name = simpledialog.askstring(
        "Delete Work Session",
        "Enter Project Name:",
        parent=root
    )

    if not project_name:
        return

    task_name = simpledialog.askstring(
        "Delete Work Session",
        "Enter the exact Task Name:",
        parent=root
    )

    if not task_name:
        return

    try:
        sessions = read_sessions()
        updated_sessions = []
        found = False

        for session in sessions:
            project = get_field(session, "Project")
            task = get_field(session, "Task")

            if (
                not found
                and project.lower() == project_name.strip().lower()
                and task.lower() == task_name.strip().lower()
            ):
                found = True
                continue

            updated_sessions.append(session)

        if not found:
            messagebox.showinfo(
                "Not Found",
                "Matching session not found!"
            )
            return

        confirm = messagebox.askyesno(
            "Confirm Delete",
            "Are you sure you want to delete this work session?"
        )

        if confirm:
            with open("sessions.txt", "w", encoding="utf-8") as file:
                file.write(
                    "\n--- NEW WORK SESSION ---\n".join(updated_sessions)
                )

            messagebox.showinfo(
                "Success",
                "Work session deleted!"
            )
        else:
            messagebox.showinfo(
                "Cancelled",
                "Deletion cancelled!"
            )

    except FileNotFoundError:
        messagebox.showwarning(
            "Not Found",
            "No session file found!"
        )


# ==============================
# PROJECT SUMMARY
# ==============================

def project_summary():
    project_name = simpledialog.askstring(
        "Project Summary",
        "Enter Project Name:",
        parent=root
    )

    if not project_name:
        return

    try:
        sessions = read_sessions()

        matching = [
            session for session in sessions
            if get_field(session, "Project").lower()
            == project_name.strip().lower()
        ]

        if not matching:
            messagebox.showinfo(
                "Not Found",
                "No work sessions found for this project!"
            )
            return

        pending = 0
        in_progress = 0
        completed = 0
        tasks = []

        for session in matching:
            status = get_field(session, "Status").lower()
            tasks.append(get_field(session, "Task"))

            if status == "pending":
                pending += 1
            elif status == "in progress":
                in_progress += 1
            elif status == "completed":
                completed += 1

        summary = (
            "Project: " + project_name + "\n\n"
            + "Total Work Sessions: " + str(len(matching)) + "\n"
            + "Pending: " + str(pending) + "\n"
            + "In Progress: " + str(in_progress) + "\n"
            + "Completed: " + str(completed) + "\n\n"
            + "Tasks:\n"
            + "\n".join(tasks)
        )

        show_sessions_window("Project Summary", [summary])

    except FileNotFoundError:
        messagebox.showwarning(
            "Not Found",
            "No session file found!"
        )


# ==============================
# RECENT SESSIONS
# ==============================

def recent_sessions():
    try:
        sessions = read_sessions()

        if not sessions:
            messagebox.showinfo(
                "Recent Sessions",
                "No work sessions found!"
            )
            return

        recent = sessions[-3:][::-1]

        show_sessions_window("Your 3 Most Recent Work Sessions", recent)

    except FileNotFoundError:
        messagebox.showwarning(
            "Not Found",
            "No session file found!"
        )


# ==============================
# EDIT SESSION
# ==============================

def edit_session():
    project_name = simpledialog.askstring(
        "Edit Work Session",
        "Enter Project Name:",
        parent=root
    )

    if not project_name:
        return

    task_name = simpledialog.askstring(
        "Edit Work Session",
        "Enter the exact Task Name:",
        parent=root
    )

    if not task_name:
        return

    try:
        sessions = read_sessions()
        updated_sessions = []
        found = False
        changed = False

        for session in sessions:
            project = get_field(session, "Project")
            task = get_field(session, "Task")

            if (
                not found
                and project.lower() == project_name.strip().lower()
                and task.lower() == task_name.strip().lower()
            ):
                found = True

                new_task = simpledialog.askstring(
                    "Edit Task",
                    "Enter New Task Name:",
                    initialvalue=task,
                    parent=root
                )

                if not new_task or not new_task.strip():
                    updated_sessions.append(session)
                    break

                updated_lines = []

                for line in session.splitlines():
                    if line.startswith("Task: "):
                        updated_lines.append("Task: " + new_task.strip())
                    else:
                        updated_lines.append(line)

                updated_sessions.append("\n".join(updated_lines))
                changed = True

            else:
                updated_sessions.append(session)

        if not found:
            messagebox.showinfo(
                "Not Found",
                "Matching work session not found!"
            )
            return

        if not changed:
            messagebox.showinfo(
                "Cancelled",
                "Edit cancelled. No changes made."
            )
            return

        with open("sessions.txt", "w", encoding="utf-8") as file:
            file.write(
                "\n--- NEW WORK SESSION ---\n".join(updated_sessions)
            )

        messagebox.showinfo(
            "Success",
            "Work session updated successfully!"
        )

    except FileNotFoundError:
        messagebox.showwarning(
            "Not Found",
            "No session file found!"
        )


# ==============================
# WORK SESSION MANAGER
# ==============================

manager_title = tk.Label(
    content_frame,
    text="Work Session Manager",
    font=("Segoe UI", 21, "bold"),
    bg=BG,
    fg=DARK_PURPLE
)
manager_title.pack(pady=(30, 12))

manager_frame = tk.Frame(
    content_frame,
    bg=BG
)
manager_frame.pack(pady=10, padx=25)

manager_frame.grid_columnconfigure(0, weight=1)
manager_frame.grid_columnconfigure(1, weight=1)


def create_manager_button(text, color, command, row, column, columnspan=1):
    card = tk.Frame(
        manager_frame,
        bg=WHITE,
        padx=8,
        pady=8,
        highlightbackground="#D8B4E8",
        highlightthickness=1
    )

    card.grid(
        row=row,
        column=column,
        columnspan=columnspan,
        padx=10,
        pady=10,
        sticky="nsew"
    )

    button = tk.Button(
        card,
        text=text,
        font=("Segoe UI", 11, "bold"),
        bg=color,
        fg=WHITE,
        activebackground=color,
        activeforeground=WHITE,
        relief="flat",
        cursor="hand2",
        width=25,
        height=2,
        command=command
    )
    button.pack(fill="both", expand=True)


create_manager_button(
    "📂 View Previous Work Sessions",
    "#7541A5",
    view_sessions,
    0, 0
)

create_manager_button(
    "🔎 Search Work Sessions",
    "#9D44C0",
    search_sessions,
    0, 1
)

create_manager_button(
    "⚙ Filter Work Sessions",
    "#7D3C98",
    filter_sessions,
    1, 0
)

create_manager_button(
    "📊 Project Summary",
    "#6C5CE7",
    project_summary,
    1, 1
)

create_manager_button(
    "🕒 Recent Work Sessions",
    "#3498DB",
    recent_sessions,
    2, 0
)

create_manager_button(
    "✏ Edit Work Session",
    "#8E44AD",
    edit_session,
    2, 1
)

create_manager_button(
    "🗑 Delete Work Session",
    "#C0395B",
    delete_session,
    3, 0,
    columnspan=2
)
# PROFESSIONAL SESSION RESULTS WINDOW

def show_sessions_window(title, sessions):
    result_window = tk.Toplevel(root)
    result_window.title(title)
    result_window.geometry("700x600")
    result_window.configure(bg="#F3E8FF")

    heading = tk.Label(
        result_window,
        text=title,
        font=("Segoe UI", 21, "bold"),
        bg="#F3E8FF",
        fg="#542080"
    )
    heading.pack(pady=20)

    main_frame = tk.Frame(
        result_window,
        bg="#F3E8FF"
    )
    main_frame.pack(
        fill="both",
        expand=True,
        padx=20,
        pady=10
    )

    canvas = tk.Canvas(
        main_frame,
        bg="#F3E8FF",
        highlightthickness=0
    )
    canvas.pack(side="left", fill="both", expand=True)

    scrollbar = ttk.Scrollbar(
        main_frame,
        orient="vertical",
        command=canvas.yview
    )
    scrollbar.pack(side="right", fill="y")

    canvas.configure(yscrollcommand=scrollbar.set)

    cards_frame = tk.Frame(canvas, bg="#F3E8FF")

    window_id = canvas.create_window(
        (0, 0),
        window=cards_frame,
        anchor="nw"
    )

    def update_results_scroll(event):
        canvas.configure(scrollregion=canvas.bbox("all"))

    def resize_results(event):
        canvas.itemconfig(window_id, width=event.width)

    cards_frame.bind("<Configure>", update_results_scroll)
    canvas.bind("<Configure>", resize_results)

    for index, session in enumerate(sessions, start=1):
        card = tk.Frame(
            cards_frame,
            bg="white",
            padx=18,
            pady=15,
            highlightbackground="#D8B4E8",
            highlightthickness=1
        )
        card.pack(fill="x", padx=10, pady=10)

        card_title = tk.Label(
            card,
            text=("Project Overview" if title == "Project Summary" else "Work Session " + str(index)),
            font=("Segoe UI", 13, "bold"),
            bg="white",
            fg="#6A1B9A"
        )
        card_title.pack(anchor="w", pady=(0, 8))

        details = tk.Label(
            card,
            text=session,
            font=("Segoe UI", 11),
            bg="white",
            fg="#333333",
            justify="left",
            anchor="w",
            wraplength=580
        )
        details.pack(fill="x", anchor="w")

    close_button = tk.Button(
        result_window,
        text="Close",
        font=("Segoe UI", 11, "bold"),
        bg="#7541A5",
        fg="white",
        relief="flat",
        padx=25,
        pady=8,
        cursor="hand2",
        command=result_window.destroy
    )
    close_button.pack(pady=15)
# SEARCH BY TASK OR PROBLEM BUTTON

create_manager_button(
    "🔍 Search by Task / Problem",
    "#A569BD",
    search_task_problem,
    4, 0,
    columnspan=2
)


# ==============================
# RUN APPLICATION
# ==============================

# BEAUTIFUL LAVENDER FLORAL DECORATIONS

flowers = [
    (0.01, 0.12, "✿", 34, "#D8B4E8"),
    (0.91, 0.10, "❀", 38, "#E6B8D7"),
    (0.04, 0.48, "✾", 30, "#C9A0DC"),
    (0.94, 0.45, "✿", 36, "#D8B4E8"),
    (0.02, 0.82, "❀", 40, "#E6B8D7"),
    (0.91, 0.83, "✾", 34, "#C9A0DC"),
    
]

for x, y, flower, size, color in flowers:
    decoration = tk.Label(
        root,
        text=flower,
        font=("Segoe UI", size),
        bg=BG,
        fg=color
    )
    decoration.place(relx=x, rely=y, anchor="center")
    
root.mainloop()