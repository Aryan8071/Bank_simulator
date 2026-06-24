from tkinter import Tk,Label,Frame,Entry,Button,simpledialog,messagebox
from tkinter.ttk import Combobox
import time
import generator 
import tables
import sqlite3
import mailing

tables.create_tables()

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

def customer_screen():
    frm=Frame(root,highlightbackground="black",highlightthickness=2)
    frm.configure(bg="pink")
    frm.place(relx=0,rely=.19,relwidth=1,relheight=.72)

    def logout():
        frm.destroy()
        main_screen()

    def show():
        ifrm=Frame(frm,highlightbackground='black',highlightthickness=2)
        ifrm.configure(bg='white')
        ifrm.place(relx=.2,rely=.1,relwidth=.7,relheight=.9)

        title_lbl=Label(ifrm,text="this is show details screen",font=('arial',15,'bold'),bg='white',fg='red')
        title_lbl.pack()

    def edit():
        ifrm=Frame(frm,highlightbackground='black',highlightthickness=2)
        ifrm.configure(bg="white")
        ifrm.place(relx=.2,rely=.1,relwidth=.7,relheight=.9)

        title_lbl=Label(ifrm,text="This is edit details screen",font=('arial',15,'bold'),fg='red',bg='white')
        title_lbl.pack()

        name_lbl=Label(ifrm,text='Name',font=('arial',15,'bold'),bg='white',fg='black')
        name_lbl.place(relx=.1,rely=.2)

        name_entry=Entry(ifrm,font=('arial',20,'bold'),bd=5)
        name_entry.place(relx=.1,rely=.25)
        name_entry.focus()

        email_lbl=Label(ifrm,text='Email',font=('arial',15,'bold'),bg='white',fg='black')
        email_lbl.place(relx=.6,rely=.2)

        email_entry=Entry(ifrm,font=('arial',20,'bold'),bd=5)
        email_entry.place(relx=.6,rely=.25)

        mob_lbl=Label(ifrm,text='Mobile No.',font=('arial',15,'bold'),bg='white',fg='black')
        mob_lbl.place(relx=.1,rely=.4)

        mob_entry=Entry(ifrm,font=('arial',20,'bold'),bd=5)
        mob_entry.place(relx=.1,rely=.45)

        pass_lbl=Label(ifrm,text='Password',font=('arial',15,'bold'),fg='black',bg='white')
        pass_lbl.place(relx=.6,rely=.4)

        pass_entry=Entry(ifrm,font=('arial',20,'bold'),bd=5)
        pass_entry.place(relx=.6,rely=.45)

        update_button=Button(ifrm,text='Update & Save ',font=('arial',20,'bold'),bg='red',fg='white')
        update_button.pack(side="bottom")




    def deposit():
        ifrm=Frame(frm,highlightbackground='black',highlightthickness=2)
        ifrm.configure(bg='white')
        ifrm.place(relx=.2,rely=.1,relwidth=.7,relheight=.9)

        title_lbl=Label(ifrm,text="This is deposit screen",font=('arial',15,'bold'),bg='white',fg='red')
        title_lbl.pack()

        uamt=simpledialog.askfloat("Deposit","Amount")

    def withdraw():
        ifrm=Frame(frm,highlightbackground='black',highlightthickness=2)
        ifrm.configure(bg='white')
        ifrm.place(relx=.2,rely=.1,relwidth=.7,relheight=.9)

        title_lbl=Label(ifrm,text='This is withdraw screen',font=('arial',15,'bold'),bg='white',fg='red')
        title_lbl.pack()

        uamt=simpledialog.askinteger("Withdraw","Amount")


    def transfer():
        ifrm=Frame(frm,highlightbackground='black',highlightthickness=2)
        ifrm.configure(bg='white')
        ifrm.place(relx=.2,rely=.1,relwidth=.7,relheight=.9)

        title_lble=Label(ifrm,text='This is transfer screen',font=('arial',15,'bold'),bg='white',fg='red')
        title_lble.pack()

        toacn=simpledialog.askinteger("Tranfer","To ACN")


    welcome_lbl=Label(frm,text="Welcome ?",font=('arial',13,'bold'),bg='pink',fg='purple')
    welcome_lbl.place(relx=0,rely=0)

    logout_button=Button(frm,text="logout",font=('arial',20,'bold'),bg='powder blue',bd=3)
    logout_button.place(relx=.9,rely=.0)

    show_button=Button(frm,text="show details",font=('arial',20,"bold"),bg="powder blue",bd=5,width=13,command=show)
    show_button.place(relx=0,rely=.1)

    edit_button=Button(frm,text='edit details',font=('arial',20,'bold'),bg='powder blue',bd=5,width=13,command=edit)
    edit_button.place(relx=0,rely=.3)

    deposit_button=Button(frm,text='deposit details',font=('arial',20,'bold'),bg='powder blue',bd=5,width=13,command=deposit)
    deposit_button.place(relx=0,rely=.5)

    withdraw_button=Button(frm,text='Withdraw',font=('arial',20,'bold'),bg='red',width=13,bd=5,command=withdraw)
    withdraw_button.place(relx=0,rely=.7)

    transfer_button=Button(frm,text="transfer",font=('arial',20,'bold'),bg='red',width=13,bd=5,command=transfer)
    transfer_button.place(relx=0,rely=.9)

def admin_screen():

    frm=Frame(root,highlightbackground="black",highlightthickness=2)
    frm.configure(bg='pink')
    frm.place(relx=0,rely=.19,relwidth=1,relheight=.72)

    def logout():
        frm.destroy()
        main_screen()

    welcome_lbl=Label(frm,text='Welcome Admin',font=('arial',13,'bold'),fg='black',bg='pink')
    welcome_lbl.place(relx=0,rely=0)

    logout_button=Button(frm,text="logout",font=('arial',20,'bold'),bg='powder blue',bd=3,command=logout)
    logout_button.place(relx=.9,rely=0)


    def new():
        ifrm=Frame(frm,highlightbackground='black',highlightthickness=2)
        ifrm.configure(bg='white')
        ifrm.place(relx=.1,rely=.24,relheight=.7,relwidth=.75)

        def open_account():
            name=name_entry.get()
            email=email_entry.get()
            mob=mob_entry.get()
            adhar=adhar_entry.get()
            bal=0
            opendate=time.strftime('%d-%b-%y %r')
            pasword=generator.password()

            conobj=sqlite3.connect(database='bank.sqlite')
            curobj=conobj.cursor()
            query="insert into accounts values(null,?,?,?,?,?,?,?)"
            curobj.execute(query,(name,pasword,bal,mob,email,adhar,opendate))
            conobj.commit()
            conobj.close()

            conobj=sqlite3.connect(database="bank.sqlite")
            curobj=conobj.cursor()
            query="select max(acn) from account"
            curobj.execute(query)
            acn=curobj.fetchone()[0]
            
            text=f""" Welcomw{name},
            We have successfully opened your account in ABC Bank
            This is your Crendential
            ACN={acn}
            Password={pasword}"""

            mailing.openaccount_mail(email,text)

            messagebox.showinfo("Account Open","We have opened your account and mailed credential ")
        
        title_lbl=Label(ifrm,text="This is New Account Screen",font=('arial',20,'bold'),bg='white',fg='purple')
        title_lbl.pack()

        name_lbl=Label(ifrm,text='Name',font=('arial',15,'bold'),fg='black',bg='white')
        name_lbl.place(relx=.1,rely=.14)

        name_entry=Entry(ifrm,font=('arial',20,'bold'),bd=3)
        name_entry.place(relx=.1,rely=.23)
        name_entry.focus()

        email_lbl=Label(ifrm,text='Email',font=('arial',15,'bold'),fg='black',bg="white")
        email_lbl.place(relx=.6,rely=.14)

        email_entry=Entry(ifrm,font=('arial',20,'bold'),bd=3)
        email_entry.place(relx=.6,rely=.23)

        mob_lbl=Label(ifrm,text="Mobile NO.",font=('arial',15,'bold'),fg='black',bg="white")
        mob_lbl.place(relx=.1,rely=.40)

        mob_entry=Entry(ifrm,font=('arial',20,'bold'),bd=3)
        mob_entry.place(relx=.1,rely=.50)

        adhar_lbl=Label(ifrm,text="Adhar",font=("arial",15,"bold"),bg="white")
        adhar_lbl.place(relx=.6,rely=.40)

        adhar_entry=Entry(ifrm,font=('arial',20,'bold'),bd=3)
        adhar_entry.place(relx=.6,rely=.50)

        open_button=Button(ifrm,text="Open Account",font=('arial',20,'bold'),bg='powder blue',width=12,command=open_account )
        open_button.place(relx=.39,rely=.7)


    def view():
        ifrm=Frame(frm,highlightbackground='black',highlightthickness=2)
        ifrm.configure(bg="white")
        ifrm.place(relx=.1,rely=.24,relheight=.7,relwidth=.75)
        
        title_lbl=Label(ifrm,text="This is View Accont Screen",font=('arial',20,'bold'),bg='white',fg="purple")
        title_lbl.pack()

        user_acn=simpledialog.askinteger('View Account','Enter ACN')

    def close():
        ifrm=Frame(frm,highlightbackground='black',highlightthickness=2)
        ifrm.configure(bg="white")
        ifrm.place(relx=.1,rely=.24,relheight=.7,relwidth=.75)

        title_lbl=Label(ifrm,text="This is Close Accont Screen",font=('arial',20,'bold'),bg='white',fg='purple')
        title_lbl.pack()

        user_acn=simpledialog.askinteger('Close Account','Enter ACN')

    new_acn=Button(frm,text="New Account",font=('arial',20,'bold'),bg='green',fg='white',bd=5,width=12,command=new)
    new_acn.place(relx=.1,rely=.05)

    view_acn=Button(frm,text="View Account",font=('arial',20,"bold"),bg='blue',fg="white",bd=5,width=12,command=view)
    view_acn.place(relx=.4,rely=.05)

    close_acn=Button(frm,text="Close Account",font=("arial",20,"bold"),bg="red",fg="white",bd=5,width=12,command=close)
    close_acn.place(relx=.7,rely=.05)

def main_screen():

    def login():
        
        user_type=user_combo.get()

        if user_type=="Admin":
            frm.destroy()
            admin_screen()
        
        elif user_type=="Customer":
            frm.destroy()
            customer_screen()

        else:
            messagebox.showerror("Login","Please select user type")


    def forgot():
        frm.destroy()
        forgot_screen()

    def refresh():
        gen_cap=generator.captcha()
        cap_lbl.configure(text=gen_cap)

    def reset():
        user_combo.current(0)
        acn_entry.delete(0,"end")
        pass_entry.delete(0,'end')
        cap_entry.delete(0,'end')
        acn_entry.focus()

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

    login_button=Button(frm,text="login",font=('arial',10,"bold"),bg="powder blue",bd=5,command=login)
    login_button.place(relx=.41,rely=.67)

    reset_button=Button(frm,text="reset",font=('arial',10,"bold"),bg="powder blue",bd=5,command=reset)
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