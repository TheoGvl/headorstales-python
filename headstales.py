import tkinter as tk
import random

def rixe_nomisma():
    # Διαλέγει στην τύχη ένα από τα δύο
    apotelesma = random.choice(["Κορώνα!!!", "Γράμματα!!!"])
    
    # Αλλάζει το κείμενο στην οθόνη
    krimeno_label.config(text=apotelesma)

# --- Στήσιμο Παραθύρου ---
root = tk.Tk()
root.title("Κορώνα ή Γράμματα")
root.geometry("250x200") # Πολύ μικρό παραθυράκι
root.configure(bg="#f0f0f0")

# Ετικέτα (Το κείμενο που θα αλλάζει)
krimeno_label = tk.Label(root, text="Ρίξε το νόμισμα!", font=("Arial", 18, "bold"), bg="#f0f0f0")
krimeno_label.pack(pady=40) # Το pady αφήνει κενό από πάνω

# Κουμπί
btn = tk.Button(root, text="Πάτα με", font=("Arial", 14), bg="#ffc107", cursor="hand2", command=rixe_nomisma)
btn.pack()

root.mainloop()