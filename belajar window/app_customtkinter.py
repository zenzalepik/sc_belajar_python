import customtkinter as ctk

# Set theme
ctk.set_appearance_mode("System")
ctk.set_default_color_theme("blue")

class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        self.title("Aplikasi Desktop Saya")
        self.geometry("400x300")
        
        # Create widgets
        self.label = ctk.CTkLabel(self, text="Selamat datang di aplikasi desktop!", 
                                 font=("Arial", 16))
        self.label.pack(pady=20)
        
        self.entry = ctk.CTkEntry(self, placeholder_text="Masukkan teks di sini")
        self.entry.pack(pady=10)
        
        self.button = ctk.CTkButton(self, text="Klik Saya", command=self.button_click)
        self.button.pack(pady=10)
        
        self.output_label = ctk.CTkLabel(self, text="")
        self.output_label.pack(pady=10)
    
    def button_click(self):
        text = self.entry.get()
        if text:
            self.output_label.configure(text=f"Anda mengetik: {text}")
        else:
            self.output_label.configure(text="Silakan masukkan teks terlebih dahulu")

if __name__ == "__main__":
    app = App()
    app.mainloop()