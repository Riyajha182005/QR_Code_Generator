# 💸 UPI QR Code Generator (Python)

A simple and useful Python project that generates a **UPI payment QR code** using your UPI ID.
You can scan the generated QR with apps like PhonePe, Paytm, or Google Pay to make payments instantly.

---

## 🚀 Features

* ✅ Generate UPI QR code from any UPI ID
* ✅ Works with all UPI apps (PhonePe, Paytm, Google Pay, etc.)
* ✅ Saves QR code as an image (`.png`)
* ✅ Displays QR code instantly
* ✅ Beginner-friendly and easy to customize

---

## 🛠️ Tech Stack

* **Python 3**
* **qrcode library (PIL based)**

---

## 📦 Installation

1. Clone the repository:

```bash
git clone https://github.com/your-username/upi-qr-generator.git
cd upi-qr-generator
```

2. Install dependencies:

```bash
pip install qrcode[pil]
```

---

## ▶️ Usage

Run the script:

```bash
python main.py
```

Enter your UPI ID when prompted:

```bash
Enter your UPI ID: example@upi
```

---

## 🖼️ Output

* A QR code image will be generated and saved as:

```
upi_qr.png
```

* The QR code will also open automatically on your screen.

---

## 🔗 UPI Payment Format Used

```
upi://pay?pa=UPI_ID&pn=RecipientName
```

You can customize:

* `pa` → UPI ID
* `pn` → Name
* Add optional fields like:

  * `am` → Amount
  * `tn` → Note/message

---

## 💡 Future Improvements

* Add amount input 💰
* Add payment note 📝
* Build a Flask web interface 🌐
* Deploy as a live web app 🚀

---

## 🤝 Contributing

Contributions are welcome!
Feel free to fork this repo and submit a pull request.

---

## 📄 License

This project is open-source and available under the **MIT License**.

---

## ⭐ Show your support

If you like this project, give it a ⭐ on GitHub!

---

### 👩‍💻 Author

Made with ❤️ by Riya Jha
