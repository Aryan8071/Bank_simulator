import gmail

def openaccount_mail(to,text):
    con=gmail.Gmail("aryanbansal7939@gmail.com","mbak epss axka hevj")
    msg=gmail.Message(to=to,subject='Account open in ABC Bank',text=text)
    con.send(msg)