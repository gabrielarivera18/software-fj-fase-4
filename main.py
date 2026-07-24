import tkinter as tk

from interfaz import InterfazSistema


def main():

    root = tk.Tk()

    app = InterfazSistema(
        root
    )

    root.mainloop()


if __name__ == "__main__":
    main()