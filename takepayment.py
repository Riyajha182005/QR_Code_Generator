import qrcode

##taking UPI Id As a input
upi_id=input("Enter your UPI ID=" "")

##upi://pay?pa=UPI_ID&pn=NAME&am=Amount&cu=CURRENCY&TN=MESSAGE

###Defining the payment URL based on the upi id and the payment app 
##You can modify these URLs based on the payments apps you want to support 
phonepe_url=f'upi://pay?pa={upi_id}&pn=Recipient%20Name&mc=1234'
paytm_url=f'upi://pay?pa={upi_id}&pn=Recipient%20Name&mc=1234'
google_pay_url=f'upi://pay?pa={upi_id}&pn=Recipient%20Name&mc=1234'

###create qr cod efor each payment app 
phonepe_qr=qrcode.make(phonepe_url)
paytm_qr=qrcode.make(paytm_url)
google_pay_qr=qrcode.make(google_pay_url)

###Save the QR code to image file 
phonepe_qr.save("phonepe_qr.png")
paytm_qr.save("paytm_qr.png")
google_pay_qr.save("google_pay_qr.png")


## Display the qr code
phonepe_qr.show()
paytm_qr.show()
google_pay_qr.show()