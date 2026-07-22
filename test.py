import tkinter as tk

def test():
    window=tk.Tk()
    login_bt=tk.Button(window,name="login",)
    login_bt["text"]="login"
    login_bt.grid(row=1,column=1)
    reset_bt=tk.Button(window,name="reset",)
    reset_bt['text']='reset'
    reset_bt.grid(row=0,column=0)
    window.mainloop()


if __name__=="__main__":
    test()

