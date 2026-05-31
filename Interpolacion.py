import tkinter as tk
from tkinter import messagebox
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import numpy as np
from datetime import date


ESTUDIANTES = [
    ("Mynor Alexander Gomez Pedro",     "7691-24-3815"),
    ("Piero Alexandree García Méndez",  "7691-24-121"),
    ("Bryan Daniel Echeverría Pérez",   "7691-23-8227"),
    ("Aron Gudiel Tec Monterroso",      "7691-19-16658"),
]


COLOR_BG       = "#F0F4F8"
COLOR_BTN      = "#4A90D9"
COLOR_CLR      = "#E74C3C"
COLOR_FICHA    = "#7D3C98"
COLOR_VALIDO   = "#EAFAF1"
COLOR_INVALIDO = "#FDEDEC"

FONT_LABEL = ("Segoe UI", 10)
FONT_TITLE = ("Segoe UI", 13, "bold")


def interpolacion_lineal(x0, x1, f_x0, f_x1, x):
    if x0 == x1:
        raise ValueError("x0 y x1 no pueden ser iguales (causaría división por cero).")

    pendiente = (f_x1 - f_x0) / (x1 - x0)
    resultado = f_x0 + pendiente * (x - x0)
    return resultado, pendiente


def estado_numero(texto):
    texto = texto.strip()

    if not texto or texto == ".":
        return None

    if texto.startswith("-"):
        return False

    try:
        valor = float(texto)
        return valor >= 0
    except ValueError:
        return False


def refrescar_indicador(entry, indicador, texto):
    estado = estado_numero(texto)

    if not texto.strip() or estado is None:
        entry.config(bg="white")
        indicador.config(text="", fg=COLOR_BG)

    elif estado:
        entry.config(bg=COLOR_VALIDO)
        indicador.config(text="✔", fg="#27AE60")

    else:
        entry.config(bg=COLOR_INVALIDO)
        indicador.config(text="✘", fg="#E74C3C")


def mostrar_login():
    login = tk.Tk()
    login.title("Métodos Numéricos — Interpolación Lineal")
    login.configure(bg="#1B2631")
    login.resizable(False, False)

    w, h = 480, 400
    login.update_idletasks()
    px = (login.winfo_screenwidth()  - w) // 2
    py = (login.winfo_screenheight() - h) // 2
    login.geometry(f"{w}x{h}+{px}+{py}")

    tk.Label(login, text="Métodos Numéricos",
             font=("Segoe UI", 16, "bold"), bg="#1B2631", fg="#AED6F1").pack(pady=(28, 2))

    tk.Label(login, text="Interpolación Lineal",
             font=("Segoe UI", 12), bg="#1B2631", fg="#85C1E9").pack()

    tk.Frame(login, bg="#2E86C1", height=2).pack(fill="x", padx=40, pady=16)

    tk.Label(login, text="Integrantes del grupo",
             font=("Segoe UI", 10, "bold"), bg="#1B2631", fg="#BDC3C7").pack(pady=(0, 8))

    tabla = tk.Frame(login, bg="#1B2631")
    tabla.pack(padx=40)

    tk.Label(tabla, text="Nombre", font=("Segoe UI", 9, "bold"),
             bg="#2E86C1", fg="white", width=32, anchor="w",
             padx=8, pady=4).grid(row=0, column=0, sticky="ew")
    tk.Label(tabla, text="Carnet", font=("Segoe UI", 9, "bold"),
             bg="#2E86C1", fg="white", width=16, anchor="center",
             padx=8, pady=4).grid(row=0, column=1, sticky="ew")

    for i, (nombre, carnet) in enumerate(ESTUDIANTES):
        bg_fila = "#1F3448" if i % 2 == 0 else "#1B2631"

        tk.Label(tabla, text=nombre, font=("Segoe UI", 9),
                 bg=bg_fila, fg="#ECF0F1", width=32, anchor="w",
                 padx=8, pady=5).grid(row=i+1, column=0, sticky="ew")

        tk.Label(tabla, text=carnet, font=("Consolas", 9),
                 bg=bg_fila, fg="#AED6F1", width=16, anchor="center",
                 padx=8, pady=5).grid(row=i+1, column=1, sticky="ew")

    def iniciar():
        login.destroy()
        mostrar_app()

    tk.Button(login, text="  Iniciar programa  ",
              font=("Segoe UI", 11, "bold"), bg="#2E86C1", fg="white",
              activebackground="#1A5276", cursor="hand2", relief="flat",
              padx=20, pady=8, command=iniciar).pack(pady=24)

    login.mainloop()


def mostrar_app():
    root = tk.Tk()
    root.title("Interpolación Lineal")
    root.configure(bg=COLOR_BG)
    root.resizable(False, False)

    W, H = 940, 560

    root.update_idletasks()
    px = (root.winfo_screenwidth()  - W) // 2
    py = (root.winfo_screenheight() - H) // 2
    root.geometry(f"{W}x{H}+{px}+{py}")

    root._datos_ficha = None

    left = tk.Frame(root, bg=COLOR_BG, padx=14, pady=16)
    left.grid(row=0, column=0, sticky="nsew")

    tk.Label(left, text="Interpolación Lineal",
             font=FONT_TITLE, bg=COLOR_BG, fg="#2C3E50").grid(
        row=0, column=0, columnspan=3, pady=(0, 10))

    definicion_campos = [
        ("x0",    "Primer punto en x"),
        ("x1",    "Segundo punto en x"),
        ("F(x0)", "Valor de la función en x0"),
        ("F(x1)", "Valor de la función en x1"),
        ("x",     "Punto a interpolar"),
    ]

    entries     = {}
    indicadores = {}

    for i, (nombre, _) in enumerate(definicion_campos, start=1):

        tk.Label(left, text=nombre + ":", font=FONT_LABEL,
                 bg=COLOR_BG, anchor="w", width=7).grid(row=i, column=0, sticky="w", pady=3)

        entry = tk.Entry(left, width=14, font=FONT_LABEL, relief="solid", bd=1)
        entry.grid(row=i, column=1, sticky="w", pady=3, padx=(0, 4))

        indicador = tk.Label(left, text="", font=("Segoe UI", 10, "bold"),
                             bg=COLOR_BG, width=2)
        indicador.grid(row=i, column=2, sticky="w")

        entry.bind("<KeyRelease>",
                   lambda _, e=entry, ind=indicador: refrescar_indicador(e, ind, e.get()))

        entries[nombre]     = entry
        indicadores[nombre] = indicador

    entry_x0  = entries["x0"]
    entry_x1  = entries["x1"]
    entry_fx0 = entries["F(x0)"]
    entry_fx1 = entries["F(x1)"]
    entry_x   = entries["x"]

    right = tk.Frame(root, bg=COLOR_BG)
    right.grid(row=0, column=1, padx=(0, 14), pady=16)

    fig, ax = plt.subplots(figsize=(5.5, 4.5))

    fig.patch.set_facecolor(COLOR_BG)
    ax.set_facecolor("#FDFEFE")

    ax.set_title("Interpolación Lineal", fontsize=12, fontweight="bold")
    ax.grid(True, linestyle="--", alpha=0.5)

    canvas = FigureCanvasTkAgg(fig, master=right)
    canvas.get_tk_widget().pack()
    canvas.draw()


    def mostrar_ficha(x0, x1, f_x0, f_x1, x, resultado, pendiente):
        ficha = tk.Toplevel(root)
        ficha.title("Ficha de Datos")
        ficha.configure(bg="#FDFEFE")
        ficha.resizable(False, False)

        fw, fh = 430, 530
        fx = root.winfo_x() + (W - fw) // 2
        fy = root.winfo_y() + (H - fh) // 2
        ficha.geometry(f"{fw}x{fh}+{fx}+{fy}")

        def seccion(titulo):
            tk.Label(ficha, text=titulo, font=("Segoe UI", 9, "bold"),
                     bg="#2E86C1", fg="white", anchor="w",
                     padx=8, pady=3).pack(fill="x", padx=12, pady=(8, 1))

        def fila_dato(etiqueta, valor, color_valor="#2C3E50"):
            marco = tk.Frame(ficha, bg="#FDFEFE")
            marco.pack(fill="x", padx=22, pady=1)

            tk.Label(marco, text=etiqueta, font=("Segoe UI", 9),
                     bg="#FDFEFE", fg="#7F8C8D",
                     width=18, anchor="w").pack(side="left")

            tk.Label(marco, text=str(valor), font=("Consolas", 9, "bold"),
                     bg="#FDFEFE", fg=color_valor, anchor="w").pack(side="left")

        tk.Label(ficha, text="FICHA DE DATOS",
                 font=("Segoe UI", 13, "bold"),
                 bg="#1B2631", fg="#AED6F1", pady=10).pack(fill="x")

        seccion("  INFORMACIÓN DEL CURSO")
        fila_dato("Curso:",  "Métodos Numéricos")
        fila_dato("Tema:",   "Interpolación Lineal")
        fila_dato("Fecha:",  date.today().strftime("%d/%m/%Y"))

        seccion("  DATOS DE ENTRADA")
        fila_dato("x₀ =",    x0)
        fila_dato("x₁ =",    x1)
        fila_dato("F(x₀) =", f_x0)
        fila_dato("F(x₁) =", f_x1)
        fila_dato("x =",     x)

        tk.Label(ficha,
                 text="  ★ Solo acepta enteros y decimales positivos",
                 font=("Segoe UI", 8, "italic"),
                 bg="#FDFEFE", fg="#95A5A6", anchor="w").pack(fill="x", padx=22)

        seccion("  RESULTADOS")
        fila_dato("Pendiente:",  f"{pendiente:.6f}")
        fila_dato(f"F({x}) =",  f"{resultado:.6f}", color_valor="#27AE60")

        seccion("  INTEGRANTES DEL GRUPO")
        for nombre_est, carnet in ESTUDIANTES:
            marco = tk.Frame(ficha, bg="#FDFEFE")
            marco.pack(fill="x", padx=22, pady=1)
            tk.Label(marco, text=f"• {nombre_est}", font=("Segoe UI", 8),
                     bg="#FDFEFE", fg="#2C3E50", anchor="w").pack(side="left")
            tk.Label(marco, text=carnet, font=("Consolas", 8),
                     bg="#FDFEFE", fg="#2E86C1", anchor="e").pack(side="right")

        tk.Button(ficha, text="Cerrar", font=FONT_LABEL,
                  bg=COLOR_CLR, fg="white", relief="flat",
                  padx=20, pady=5, cursor="hand2",
                  command=ficha.destroy).pack(pady=14)


    def calcular():
        campos_a_validar = [
            (entry_x0,  indicadores["x0"],    "x0"),
            (entry_x1,  indicadores["x1"],    "x1"),
            (entry_fx0, indicadores["F(x0)"], "F(x0)"),
            (entry_fx1, indicadores["F(x1)"], "F(x1)"),
            (entry_x,   indicadores["x"],     "x"),
        ]

        errores = []
        valores = {}

        for entry, indicador, nombre in campos_a_validar:

            texto = entry.get().strip()

            if not texto:
                errores.append(f"• El campo '{nombre}' está vacío.")
                entry.config(bg=COLOR_INVALIDO)
                indicador.config(text="✘", fg="#E74C3C")

            else:
                try:
                    num = float(texto)

                    if num < 0:
                        errores.append(
                            f"• '{nombre}' = {texto}: no se permiten números negativos."
                        )
                        entry.config(bg=COLOR_INVALIDO)
                        indicador.config(text="✘", fg="#E74C3C")
                    else:
                        valores[nombre] = num
                        entry.config(bg=COLOR_VALIDO)
                        indicador.config(text="✔", fg="#27AE60")

                except ValueError:
                    errores.append(
                        f"• '{nombre}' contiene '{texto}', que no es un número válido.\n"
                        f"  Usa enteros (5) o decimales (3.14), sin negativos."
                    )
                    entry.config(bg=COLOR_INVALIDO)
                    indicador.config(text="✘", fg="#E74C3C")

        if errores:
            messagebox.showerror(
                "Errores de validación",
                "Corrige los siguientes campos:\n\n" + "\n".join(errores)
            )
            return

        x0   = valores["x0"]
        x1   = valores["x1"]
        f_x0 = valores["F(x0)"]
        f_x1 = valores["F(x1)"]
        x    = valores["x"]

        x_min = min(x0, x1)
        x_max = max(x0, x1)

        if not (x_min <= x <= x_max):
            messagebox.showwarning(
                "Extrapolación detectada",
                f"El valor x = {x} está fuera del intervalo [{x_min}, {x_max}].\n\n"
                f"Esto se convierte en EXTRAPOLACIÓN, la cual no se aplica\n"
                f"en el método de interpolación lineal.\n\n"
                f"Ingresa un valor de x entre {x_min} y {x_max}."
            )
            entry_x.config(bg=COLOR_INVALIDO)
            indicadores["x"].config(text="✘", fg="#E74C3C")
            return

        try:
            resultado, pendiente = interpolacion_lineal(x0, x1, f_x0, f_x1, x)
        except ValueError as e:
            messagebox.showerror("Error matemático", str(e))
            entry_x0.config(bg=COLOR_INVALIDO)
            entry_x1.config(bg=COLOR_INVALIDO)
            indicadores["x0"].config(text="✘", fg="#E74C3C")
            indicadores["x1"].config(text="✘", fg="#E74C3C")
            return

        texto_resultado.config(state="normal")
        texto_resultado.delete("1.0", tk.END)
        texto_resultado.insert(tk.END, f"Punto 1:           ({x0}, {f_x0})\n")
        texto_resultado.insert(tk.END, f"Punto 2:           ({x1}, {f_x1})\n")
        texto_resultado.insert(tk.END, f"Punto interpolado: x = {x}\n")
        texto_resultado.insert(tk.END, f"Pendiente:         {pendiente:.6f}\n")
        texto_resultado.insert(tk.END, f"F({x}) =           {resultado:.6f}")
        texto_resultado.config(state="disabled")

        ax.clear()

        margen = abs(x1 - x0) * 0.5 or 1

        xs = np.linspace(min(x0, x1, x) - margen, max(x0, x1, x) + margen, 300)

        ys = f_x0 + pendiente * (xs - x0)

        ax.plot(xs, ys, color="#4A90D9", linewidth=2, label="Recta de interpolación")

        ax.scatter([x0, x1], [f_x0, f_x1],
                   color="#E74C3C", zorder=5, s=80, label="Puntos conocidos")

        ax.scatter([x], [resultado],
                   color="#2ECC71", zorder=6, s=100, marker="*",
                   label=f"F({x}) = {resultado:.4f}")

        ax.annotate(f"({x0}, {f_x0})",        (x0, f_x0),
                    textcoords="offset points", xytext=(8,  8), fontsize=8)
        ax.annotate(f"({x1}, {f_x1})",        (x1, f_x1),
                    textcoords="offset points", xytext=(8,  8), fontsize=8)
        ax.annotate(f"({x}, {resultado:.4f})", (x, resultado),
                    textcoords="offset points", xytext=(8, -14), fontsize=8, color="#27AE60")

        ax.set_title("Interpolación Lineal", fontsize=12, fontweight="bold")
        ax.set_xlabel("x")
        ax.set_ylabel("F(x)")
        ax.legend(fontsize=8)
        ax.grid(True, linestyle="--", alpha=0.5)

        canvas.draw()

        root._datos_ficha = (x0, x1, f_x0, f_x1, x, resultado, pendiente)


    def limpiar():
        for entry in (entry_x0, entry_x1, entry_fx0, entry_fx1, entry_x):
            entry.delete(0, tk.END)
            entry.config(bg="white")

        for ind in indicadores.values():
            ind.config(text="", fg=COLOR_BG)

        texto_resultado.config(state="normal")
        texto_resultado.delete("1.0", tk.END)
        texto_resultado.config(state="disabled")

        ax.clear()
        ax.set_title("Interpolación Lineal", fontsize=12, fontweight="bold")
        ax.grid(True, linestyle="--", alpha=0.5)
        canvas.draw()

        root._datos_ficha = None


    def abrir_ficha():
        datos = root._datos_ficha

        if not datos:
            messagebox.showinfo(
                "Ficha de datos",
                "Primero realiza un cálculo para generar la ficha de datos."
            )
            return

        mostrar_ficha(*datos)


    btn_frame = tk.Frame(left, bg=COLOR_BG)
    btn_frame.grid(row=7, column=0, columnspan=3, pady=10)

    tk.Button(btn_frame, text="Calcular", font=FONT_LABEL,
              bg=COLOR_BTN, fg="white", activebackground="#2471A3",
              cursor="hand2", relief="flat", padx=10, pady=5,
              command=calcular).pack(side="left", padx=4)

    tk.Button(btn_frame, text="Limpiar", font=FONT_LABEL,
              bg=COLOR_CLR, fg="white", activebackground="#C0392B",
              cursor="hand2", relief="flat", padx=10, pady=5,
              command=limpiar).pack(side="left", padx=4)

    tk.Button(btn_frame, text="Ficha de datos", font=FONT_LABEL,
              bg=COLOR_FICHA, fg="white", activebackground="#6C3483",
              cursor="hand2", relief="flat", padx=10, pady=5,
              command=abrir_ficha).pack(side="left", padx=4)

    tk.Label(left, text="Resultados:", font=("Segoe UI", 10, "bold"),
             bg=COLOR_BG).grid(row=8, column=0, columnspan=3, sticky="w")

    texto_resultado = tk.Text(left, width=33, height=8, font=("Consolas", 9),
                              bg="#EBF5FB", relief="flat", state="disabled",
                              wrap="word", padx=6, pady=6)
    texto_resultado.grid(row=9, column=0, columnspan=3, pady=4)

    root.mainloop()


if __name__ == "__main__":
    mostrar_login()
