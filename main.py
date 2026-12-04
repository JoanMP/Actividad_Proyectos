from tkinter import ttk, messagebox
import tkinter as tk
import bd
import init_bd
import loginScreenIU


if __name__ == '__main__':
    ventana = tk.Tk()
    loginScreenIU.LoginScreen(ventana)
    ventana.mainloop()

