from tkinter import *
from tkinter.scrolledtext import ScrolledText
from time import *

class WindowChat(Toplevel):
    def __init__(self):
        super(WindowChat,self).__init__()
        self.geometry("795x505")
        self.resizable(False,False)
        self.add_widget()
        #self.on_send_button(lambda: self.append_message("zhang san","hello\n"))
    def add_widget(self):
        chat_textarea=ScrolledText(self)
        chat_textarea["width"]=110
        chat_textarea["height"]=30
        chat_textarea.grid(column=0,row=0,columnspan=2)

        ##
        chat_textarea.tag_config('green',foreground="#008B00")
        chat_textarea.tag_config('system',foreground='red')
        self.children["chat_textarea"]=chat_textarea

        chat_input_area=Text(self,name="chat_input_area")
        chat_input_area["width"]=100
        chat_input_area["height"]=7
        chat_input_area.grid(column=0,row=1,pady=10)

        send_button=Button(self,name="send_button")
        send_button["text"]="send"
        send_button["width"]=5
        send_button["height"]=2
        send_button.grid(row=1,column=1)
    def set_title(self,title):
        self.title("welcome, "+title+"!!")
    def on_send_button(self,command):
        self.children["send_button"]["command"]=command
    def get_inputs(self):
        return self.children["chat_input_area"].get(0.0,END)
    def clear_inputs(self):
        self.children["chat_input_area"].delete(0.0,END)
    def append_message(self,sender,message):
        send_time=strftime("%Y-%m-%d %H:%M:%S\n", localtime(time()))
        send_info= '%s:%s\n'%(sender,send_time)
        self.children["chat_textarea"].insert(END,send_info,'green')
        self.children["chat_textarea"].insert(END,''+message+'\n')
        #向下滚动
        self.children['chat_textarea'].yview_scroll(3,UNITS)
    def on_window_closed(self,command):
        self.protocol("WM_DELETE_WINDOW",command)




if __name__ == '__main__':
    wc=WindowChat()
    wc.mainloop()
