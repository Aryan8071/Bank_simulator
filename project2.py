from tkinter import Tk,Label,Frame,Entry,Button
from tkinter.ttk import Combobox
import time
import generator 

root=Tk()
root.state('zoomed')
root.configure(bg='powder blue')

def update_time():
    datetime=time.strftime("%d-%M-%y ⏰ %r")
    dt_lbl.configure(text=datetime)
    dt_lbl.after(1000,update_time)

def forgot_screen():
    frm=Frame(root,highlightbackground="black",highlightthickness=2)
    frm.configure(bg="pink")
    frm.place(relx=0,rely=.19,relwidth=1,relheight=.72)
    def back():
        frm.destroy()
        main_screen()

    back_button=Button(frm,text='back',font=('arial',20,'bold'),bd=5,command=back)
    back_button.place(relx=0,rely=0)

    acn_lbl=Label(frm,text="ACN",font=("arial",20,"bold"),bg="pink")
    acn_lbl.place(relx=.3,rely=.23)

    acn_entry=Entry(frm,font=('arial',20,"bold"),bd=5)
    acn_entry.place(relx=.36,rely=.23)
    acn_entry.focus()

    email_lbl=Label(frm,text="Email Id",font=('arial',20,"bold"),bg="pink")
    email_lbl.place(relx=.27,rely=.35)

    email_entry=Entry(frm,font=("arial",20,"bold"),bd=5)
    email_entry.place(relx=.36,rely=.35)  

    otp_button=Button(frm,text="send otp",font=("arial",20,"bold"),bg="powder blue",bd=5)
    otp_button.place(relx=.4,rely=.47)

def main_screen():

    def forgot():
        frm.destroy()
        forgot_screen()

    def refresh():
        gen_cap=generator.captcha()
        cap_lbl.configure(text=gen_cap)

    frm=Frame(root,highlightbackground='black',highlightthickness=2)
    frm.configure(bg='pink')
    frm.place(relx=0,rely=.19,relwidth=1,relheight=.72 )

    user_lbl=Label(frm,text="User",font=("arial",20,"bold"),bg="pink")
    user_lbl.place(relx=.3,rely=.1)

    user_combo=Combobox(frm,values=['------Select-----','Admin','Customer'],font=("arial",20,"bold"))
    user_combo.place(relx=.36,rely=.1)
    user_combo.current(0)

    acn_lbl=Label(frm,text="ACN",font=("arial",20,"bold"),bg="pink")
    acn_lbl.place(relx=.3,rely=.23)

    acn_entry=Entry(frm,font=('arial',20,"bold"),bd=5)
    acn_entry.place(relx=.36,rely=.23)
    acn_entry.focus()

    pass_lbl=Label(frm,text="Password",font=("arial",20,"bold"),bg="pink")
    pass_lbl.place(relx=.26,rely=.35)

    pass_entry=Entry(frm,font=("arial",20,"bold"),bd=5,show="*")
    pass_entry.place(relx=.36,rely=.35)
   

    # show_button=Button(frm,text='👁️',font=("arial",10,"bold"),bg="powder blue")
    # show_button.place(relx=.56,rely=.35)

    gen_cap=generator.captcha()

    cap_lbl=Label(frm,text=gen_cap,font=('arial',20,'bold'),width=10)
    cap_lbl.place(relx=.42,rely=.47)

    cap_entry=Entry(frm,font=("arial",20,'bold'),bd=5)
    cap_entry.place(relx=.36,rely=.56)
    
    ref_button=Button(frm,text='🔄',font=('arial',12,'bold'),bg="powder blue",command=refresh)
    ref_button.place(relx=.54 ,rely=.47)

    login_button=Button(frm,text="login",font=('arial',10,"bold"),bg="powder blue",bd=5)
    login_button.place(relx=.41,rely=.67)

    reset_button=Button(frm,text="reset",font=('arial',10,"bold"),bg="powder blue",bd=5)
    reset_button.place(relx=.47,rely=.67)

    forgot_button=Button(frm,text="forgot password",font=("arial",10,"bold"),bg="powder blue",bd=5,command=forgot)
    forgot_button.place(relx=.42,rely=.76)

text_lbl=Label(root,text="Banking Simulator",font=('arial',50,'bold','underline'),bg="powder blue")
text_lbl.pack()

datetime=time.strftime("%d-%M-%Y %r")
dt_lbl=Label(root,text=datetime,font=('arial',20,'bold'),bg='powder blue',fg='white')
dt_lbl.pack()

update_time()

footer_lbl=Label(root,text='Aryan Bansal\n8307939791',font=("arial",15,"bold"),bg="powder blue")
footer_lbl.pack(side='bottom',pady=10)
main_screen()

root.mainloop()