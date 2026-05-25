import qrcode

class MyQR:
    def __init__(self, size:int, padding:int) -> None:
        self.qr = qrcode.QRCode(box_size=size,border=padding)

    def create_qr(self,data:str,file_name:str,fg:str,bg:str):

        try:
            self.qr.clear()
            self.qr.add_data(data)
            qr_image = self.qr.make_image(fill_color=fg, back_color=bg)
            qr_image.save(file_name)
            print(f"Successfully created QR code for {file_name}")
        except Exception as e:
            print(f"Error creating QR code for {file_name}:{e}")

def main():
    user_input: str = input("Enter text:")
    if not user_input:
        print("Please enter a text")
        return

    myqr = MyQR(size=30,padding=1)
    myqr.create_qr(user_input,file_name="qr.png",fg="black",bg="white")

if __name__ == '__main__':
    main()
