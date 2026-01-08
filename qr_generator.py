# Generated a QR code with the help of a given URL. 
# The procedure saved the QR code in the form of an image file. 
# The outcome indicated the successful generation of QR codes.

# Importing the qrcode library
import qrcode

# Defining a function for generating a qr code
def generate_qr_code(url):
    
    # Creating a qr code object
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=4
    )

    # Adding url data to the qr code
    qr.add_data(url)

    # Making the qr code fit the data
    qr.make(fit=True)

    # Creating the qr image
    qr_image = qr.make_image(fill_color="black", back_color="white")

    # Saving the qr code image
    qr_image.save("biox_systems_qr_code.png")

    # Printing a success message
    print("QR Code generated successfully.")

    # Printing the saved file name
    print("Saved as biox_systems_qr_code.png")


# Defining the main function
def main():

    # Displaying application title
    print("Biox Systems QR Code Generator")

    # Taking url input from user
    user_url = input("Enter the URL: ")

    # Checking for empty input
    if user_url.strip() == "":
        print("Invalid URL. Please enter a valid URL.")
    else:
        # Calling function to generate qr code
        generate_qr_code(user_url)


# Starting program execution
if __name__ == "__main__":
    main()
