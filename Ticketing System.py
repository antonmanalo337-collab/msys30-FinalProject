import heapq
import tkinter as tk
from tkinter import messagebox, ttk

# ==========================================
# DATA STRUCTURES & CORE VARIABLES
# ==========================================
ticket_queue = [] 
ticket_counter = 1 
resolution_history = [] 

customers = [
    {"id": 105, "name": "Alice Smith", "plan": "Enterprise"},
    {"id": 102, "name": "Bob Jones", "plan": "Basic"},
    {"id": 108, "name": "Charlie Brown", "plan": "Premium"},
    {"id": 101, "name": "Diana Prince", "plan": "Enterprise"}
]

# ==========================================
# ALGORITHMS
# ==========================================
def merge_sort_customers(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort_customers(arr[:mid])
    right = merge_sort_customers(arr[mid:])
    return merge(left, right)

def merge(left, right):
    merged = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i]["id"] <= right[j]["id"]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged

def binary_search_customer(arr, target_id):
    low = 0
    high = len(arr) - 1
    while low <= high:
        mid = (low + high) // 2
        if arr[mid]["id"] == target_id:
            return arr[mid]
        elif arr[mid]["id"] < target_id:
            low = mid + 1
        else:
            high = mid - 1
    return None

# Sort database once at startup
customers = merge_sort_customers(customers)

# ==========================================
# GUI APPLICATION CLASS
# ==========================================
class TicketingApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Priority Support Ticketing System")
        self.root.geometry("600x550")
        self.root.configure(padx=20, pady=20)
        
        # --- UI ELEMENTS ---
        tk.Label(root, text="Customer ID:", font=("Arial", 10, "bold")).grid(row=0, column=0, sticky="w", pady=5)
        self.cust_id_entry = tk.Entry(root, width=30)
        self.cust_id_entry.grid(row=0, column=1, sticky="w", pady=5)
        
        tk.Label(root, text="Issue Description:", font=("Arial", 10, "bold")).grid(row=1, column=0, sticky="w", pady=5)
        self.desc_entry = tk.Entry(root, width=50)
        self.desc_entry.grid(row=1, column=1, sticky="w", pady=5)
        
        tk.Label(root, text="Severity (1=Crit, 5=Low):", font=("Arial", 10, "bold")).grid(row=2, column=0, sticky="w", pady=5)
        self.severity_combo = ttk.Combobox(root, values=[1, 2, 3, 4, 5], width=10, state="readonly")
        self.severity_combo.set(3) 
        self.severity_combo.grid(row=2, column=1, sticky="w", pady=5)
        
        # --- BUTTONS ---
        btn_frame = tk.Frame(root)
        btn_frame.grid(row=3, column=0, columnspan=2, pady=15)
        
        tk.Button(btn_frame, text="Create Ticket", bg="lightblue", width=15, command=self.create_ticket).grid(row=0, column=0, padx=5, pady=5)
        tk.Button(btn_frame, text="View Next Ticket", bg="lightgreen", width=15, command=self.view_next).grid(row=0, column=1, padx=5, pady=5)
        tk.Button(btn_frame, text="Resolve Ticket", bg="lightcoral", width=15, command=self.resolve_ticket).grid(row=0, column=2, padx=5, pady=5)
        tk.Button(btn_frame, text="Undo Resolution", bg="lightgrey", width=15, command=self.undo_resolution).grid(row=1, column=0, padx=5, pady=5)
        tk.Button(btn_frame, text="Search Customer", bg="lightyellow", width=15, command=self.search_customer).grid(row=1, column=1, padx=5, pady=5)
        
        # --- OUTPUT DISPLAY ---
        tk.Label(root, text="System Output:", font=("Arial", 10, "bold")).grid(row=4, column=0, sticky="w", pady=5)
        self.output_text = tk.Text(root, height=12, width=70, state="disabled", bg="#f4f4f4")
        self.output_text.grid(row=5, column=0, columnspan=2)
        
        self.log_message("System Initialized. Customer Database Sorted (O(n log n)).")

    # --- HELPER LOG FUNCTION ---
    def log_message(self, message):
        self.output_text.config(state="normal")
        self.output_text.insert(tk.END, message + "\n")
        self.output_text.see(tk.END)
        self.output_text.config(state="disabled")

    # --- CORE FUNCTIONS ---
    def create_ticket(self):
        global ticket_counter
        try:
            cust_id = int(self.cust_id_entry.get())
            desc = self.desc_entry.get()
            sev = int(self.severity_combo.get())
            
            if not desc:
                messagebox.showwarning("Input Error", "Description cannot be empty.")
                return
                
            ticket = (sev, ticket_counter, cust_id, desc)
            heapq.heappush(ticket_queue, ticket)
            
            self.log_message(f"[CREATED] Ticket #{ticket_counter} | Severity: {sev} | Cust: {cust_id}")
            ticket_counter += 1
            
            # Clear inputs
            self.cust_id_entry.delete(0, tk.END)
            self.desc_entry.delete(0, tk.END)
            self.severity_combo.set(3)
        except ValueError:
            messagebox.showerror("Input Error", "Customer ID must be a number.")

    def view_next(self):
        if not ticket_queue:
            self.log_message("[INFO] The ticket queue is currently empty.")
            return
        
        next_ticket = ticket_queue[0]
        self.log_message(f"[NEXT PENDING] Ticket #{next_ticket[1]} | Severity: {next_ticket[0]} | Cust: {next_ticket[2]} | Issue: {next_ticket[3]}")

    def resolve_ticket(self):
        if not ticket_queue:
            self.log_message("[INFO] No pending tickets to resolve.")
            return
            
        resolved_ticket = heapq.heappop(ticket_queue)
        resolution_history.append(resolved_ticket)
        self.log_message(f"[RESOLVED] Ticket #{resolved_ticket[1]} has been closed.")

    def undo_resolution(self):
        if not resolution_history:
            self.log_message("[INFO] No recent resolutions to undo.")
            return
            
        last_resolved = resolution_history.pop()
        heapq.heappush(ticket_queue, last_resolved)
        self.log_message(f"[UNDO] Ticket #{last_resolved[1]} returned to the active queue.")

    def search_customer(self):
        try:
            target = int(self.cust_id_entry.get())
            result = binary_search_customer(customers, target)
            if result:
                self.log_message(f"[SEARCH SUCCESS] Found: {result['name']} | Plan: {result['plan']}")
            else:
                self.log_message(f"[SEARCH FAILED] No customer found with ID {target}.")
        except ValueError:
            messagebox.showerror("Input Error", "Please enter a numeric Customer ID in the top box to search.")

# ==========================================
# RUN APPLICATION
# ==========================================
if __name__ == "__main__":
    root = tk.Tk()
    app = TicketingApp(root)
    root.mainloop()