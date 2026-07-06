import smtplib


to = input("Enter the Email of the Reciepient: \n")

content = input("Enter the Content of Mail: \n")


def sendEmail(to, content):
    server = smtplib.SMTP('smtp.gmail.com', 587)
    server.ehlo()
    server.starttls()
    server.login('senderemail@gmail.com','12345')
    server.sendemail('senderemail@gmail.com' , to , content)
    server.close()


sendEmail(to, content)