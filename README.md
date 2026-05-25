# Object-Oriented QR Code Generator 🖼️

A modular and scalable QR Code generator built with Python. This project incorporates strategic Separation of Concerns (SoC), defensive memory cache clearing, and environment-agnostic core methods tailored for easy integration into web (Flask/Django) or desktop (PySide) ecosystems.

## 🚀 Key Features

* **Separation of Concerns (SoC):** Decouples User Interface operations (`input()` streams) from the underlying business generation logic, making the primary engine highly reusable across varying deployment layers.
* **Cache Overwrite Protection:** Implements rigorous data flushes (`self.qr.clear()`) during consecutive generation cycles to eliminate cross-contamination risks when handling sequential generation packages.
* **Defensive Input Handling:** Filters and intercepts volatile empty entry submissions before wasting storage execution tasks.
* **Encapsulated Configuration Matrix:** Allows seamless custom grid management through declarative dimension limits (`box_size`, `border`) during engine instantiation.

## 🛠️ Technical Stack

* **Language:** Python 3.x
* **External Dependencies:** `qrcode[pil]`
* **Architectural Architecture:** Object-Oriented Programming (OOP), Environment-Agnostic Interface Design.

## 📦 Installation & Execution

1. Clone this repository to your local machine:
   ```bash
   git clone [https://github.com/YOUR_USERNAME/oop-qr-generator.git](https://github.com/YOUR_USERNAME/oop-qr-generator.git)
2. Navigate to the project directory:
    ```bash
   cd oop-qr-generator
3. Install the required dependencies
    ```bash
   pip install qrcode pillow
4. Run the application:
python main.py