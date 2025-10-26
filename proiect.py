import qrcode
from tkinter import *
from tkinter import messagebox, filedialog
from PIL import Image, ImageTk


# Funcție pentru generarea codului QR
def genereaza_qr():
    global qr_img_tk  # păstrăm referința pentru imagine
    data = entry.get().strip()

    if not data:
        messagebox.showwarning("Eroare", "Te rog introdu un text sau link!")
        return

    # Generăm codul QR
    img = qrcode.make(data)
    img = img.resize((200, 200))  # redimensionăm pentru afișare
    qr_img_tk = ImageTk.PhotoImage(img)

    # Afișăm codul QR
    qr_label.config(image=qr_img_tk)
    qr_label.image = qr_img_tk
    messagebox.showinfo("Succes", "Codul QR a fost generat!")


# Funcție pentru salvarea codului QR
def salveaza_qr():
    data = entry.get().strip()
    if not data:
        messagebox.showwarning("Eroare", "Generează mai întâi un cod QR!")
        return

    # Alegem locația unde se salvează fișierul
    file_path = filedialog.asksaveasfilename(defaultextension=".png", filetypes=[("PNG files", "*.png")])
    if file_path:
        img = qrcode.make(data)
        img.save(file_path)
        messagebox.showinfo("Salvat", f"Codul QR a fost salvat la:\n{file_path}")


# Configurare fereastră principală
root = Tk()
root.title("QR Code Generator")
root.geometry("400x400")
root.config(bg="#f2f2f2")

# Titlu
Label(root, text="QR Code Generator", font=("Arial", 16, "bold"), bg="#f2f2f2").pack(pady=10)

# Câmp pentru text/link
entry = Entry(root, width=40, font=("Arial", 12))
entry.pack(pady=10)

# Butoane
Button(root, text="Generează QR", command=genereaza_qr, bg="#4CAF50", fg="white", font=("Arial", 11), width=20).pack(
    pady=5)
Button(root, text="Salvează QR", command=salveaza_qr, bg="#2196F3", fg="white", font=("Arial", 11), width=20).pack(
    pady=5)

# Zonă pentru afișarea codului QR
qr_label = Label(root, bg="#f2f2f2")
qr_label.pack(pady=20)

root.mainloop()