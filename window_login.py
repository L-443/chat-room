from tkinter import *

class WindowLogin(Tk):
    def __init__(self):
        super(WindowLogin, self).__init__()
        #attributes
        self.window_init()
        self.add_widgets()
        self.on_reset_button_clicked(lambda: self.clear_username())
        #self.on_reset_button_clicked(lambda: self.clear_password())

    def window_init(self):
        self.title("login window")

        self.geometry("300x100")
        self.resizable(False,False)
    def get_username(self):
        return self.children["username_entry"].get()
    def get_password(self):
        return self.children["password_entry"].get()
    def clear_username(self):
        self.children["username_entry"].delete(0, END)
        self.children["password_entry"].delete(0, END)
    def clear_password(self):
        self.children["password_entry"].delete(0, END)

    def add_widgets(self):
        username_label=Label(self)
        username_label['text']='username'
        username_label.grid(row=0,column=0,padx=10,pady=5)

        username_entry=Entry(self,name='username_entry')
        username_entry['width']=25
        username_entry.grid(row=0,column=1)

        password_label=Label(self)
        password_label['text']='password'
        password_label.grid(row=1,column=0)

        password_entry=Entry(self,name='password_entry')
        password_entry['show']='*'
        password_entry['width']=25
        password_entry.grid(row=1,column=1)

        button_frame=Frame(self,name='button_frame')

        reset_button=Button(button_frame,name='reset_button')
        reset_button['text']='reset'
        reset_button.pack(side=LEFT,padx=20)
        login_button=Button(button_frame,name='login_button')
        login_button['text']='login'
        login_button.pack(side=LEFT)
        button_frame.grid(row=2,columnspan=2,pady=5)
    def on_login_button_clicked(self,command):
        login_button=self.children['button_frame'].children['login_button']
        login_button['command']=command
    def on_reset_button_clicked(self,command):
        reset_button=self.children['button_frame'].children['reset_button']
        reset_button['command']=command
    def on_window_close(self,command):
        self.protocol("WM_DELETE_WINDOW",command)


if __name__ == '__main__':
    window = WindowLogin()
    window.mainloop()