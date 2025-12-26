from tkinter import *
import requests

root = Tk()
root.geometry("400x400")
root.title("qr code generator")

keywordVar = StringVar()
fileNameVar = StringVar()

def generateqr():
    keyword = "programming"

    api = "https://api.qrserver.com/v1/create-qr-code/?data={keywordVar.get()}&size=100x100"

    response = requests.get(api)

    image = response.content

    print(image)

    file = open(f"{fileNameVar.get()}.png", "wb")
    file.write(image)
    file.close()

    Label(root, text = "qr code generated sucesfully").pack()

    image = PhotoImage(file = f"{fileNameVar.get()}.png")
    imageLabel = Label(root, image= image)
    imageLabel.image = image
    imageLabel.pack()


keywordLabel = Label(root, text = "enter keyword")
keywordLabel.pack()

keywordEntry = Entry(root, textvariable= keywordVar)
keywordEntry.pack()

fileNameLabel = Label(root, text = "enter file Name")
fileNameLabel.pack()

fileNameEntry = Entry(root, textvariable= fileNameVar)
fileNameEntry.pack()

generateButton = Button(root, text = "generate QR code", command= generateqr)
generateButton.pack()

root.mainloop()