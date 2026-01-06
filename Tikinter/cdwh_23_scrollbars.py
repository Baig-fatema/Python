import tkinter as tk
window=tk.Tk()
window.title("Scroll Bar")
window.geometry("600x400")
# for connecting a scroll bar to widget
# 1. widget(yscrollbar command)=scrollbar.set
# 2.scrollbar.config(command=windget.yview)  horizontal
scrollbar=tk.Scrollbar(window)
scrollbar.pack(fill="y",side="right")
lbx=tk.Listbox(window,yscrollcommand=scrollbar.set)

for i in range(300):
    lbx.insert(1,f"item{i}")

lbx.pack()
scrollbar.config(command=lbx.yview)
# connecting the scroll bar to label text 
scr=tk.Scrollbar(window)
scr.pack(fill="y",side="right")
labl=tk.Text(window,f"(master: Misc | None = None,\n cnf: dict[str, Any] | None = , *, \nactivebackground: str = ..., activeforeground: str = ...,\n anchor: _Anchor = "", background: str = ...,\n bd: _ScreenUnits = ...,\n bg: str = ..., bitmap: str = "", \nborder: _ScreenUnits = ...,\n borderwidth: _ScreenUnits = ..., compound: _Compound = "",\n cursor: _Cursor = "",\n disabledforeground: str = ...,\n fg: str = ..., font: _FontDescription = "",\n foreground: str = ..., height: _ScreenUnits = 0, highlightbackground: str = ..., highlightcolor: str = ..., highlightthickness: _ScreenUnits = 0, image: _ImageSpec = "",\n (master: Misc | None = None,\n cnf: dict[str, Any] | None = , *, \nactivebackground: str = ..., activeforeground: str = ...,\n anchor: _Anchor = "", background: str = ...,\n bd: _ScreenUnits = ...,\n bg: str = ..., bitmap: str = "", \nborder: _ScreenUnits = ...,\n borderwidth: _ScreenUnits = ..., compound: _Compound = "",\n cursor: _Cursor = "",\n disabledforeground: str = ...,\n fg: str = ..., font: _FontDescription = "",\n foreground: str = ..., height: _ScreenUnits = 0, highlightbackground: str = ..., highlightcolor: str = ..., highlightthickness: _ScreenUnits = 0, image: _ImageSpec = "",\n(master: Misc | None = None,\n cnf: dict[str, Any] | None = , *, \nactivebackground: str = ..., activeforeground: str = ...,\n anchor: _Anchor = "", background: str = ...,\n bd: _ScreenUnits = ...,\n bg: str = ..., bitmap: str = "", \nborder: _ScreenUnits = ...,\n borderwidth: _ScreenUnits = ..., compound: _Compound = "",\n cursor: _Cursor = "",\n disabledforeground: str = ...,\n fg: str = ..., font: _FontDescription = "",\n foreground: str = ..., height: _ScreenUnits = 0, highlightbackground: str = ..., highlightcolor: str = ..., highlightthickness: _ScreenUnits = 0, image: _ImageSpec = "",\n(master: Misc | None = None,\n cnf: dict[str, Any] | None = , *, \nactivebackground: str = ..., activeforeground: str = ...,\n anchor: _Anchor = "", background: str = ...,\n bd: _ScreenUnits = ...,\n bg: str = ..., bitmap: str = "", \nborder: _ScreenUnits = ...,\n borderwidth: _ScreenUnits = ..., compound: _Compound = "",\n cursor: _Cursor = "",\n disabledforeground: str = ...,\n fg: str = ..., font: _FontDescription = "",\n foreground: str = ..., height: _ScreenUnits = 0, highlightbackground: str = ..., highlightcolor: str = ..., highlightthickness: _ScreenUnits = 0, image: _ImageSpec = "",\n(master: Misc | None = None,\n cnf: dict[str, Any] | None = , *, \nactivebackground: str = ..., activeforeground: str = ...,\n anchor: _Anchor = "", background: str = ...,\n bd: _ScreenUnits = ...,\n bg: str = ..., bitmap: str = "", \nborder: _ScreenUnits = ...,\n borderwidth: _ScreenUnits = ..., compound: _Compound = "",\n cursor: _Cursor = "",\n disabledforeground: str = ...,\n fg: str = ..., font: _FontDescription = "",\n foreground: str = ..., height: _ScreenUnits = 0, highlightbackground: str = ..., highlightcolor: str = ..., highlightthickness: _ScreenUnits = 0, image: _ImageSpec = "",\n justify: Literal['left', 'center', 'right'] = "", name:",font=("Arial",10,"bold"),justify="center",padx=3,pady=5)
labl.pack()
scr.config(command=labl)

window.mainloop()