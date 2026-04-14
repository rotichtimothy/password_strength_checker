# 🔐 Password Strength Checker (Python Tkinter GUI)

A lightweight and user-friendly **Password Strength Checker in Python** built with **Tkinter GUI**. This desktop application analyzes password security in real time using **entropy calculation**, **complexity rules**, and **common password detection**.

---

## 🚀 Keywords (SEO)

password strength checker python, tkinter password checker, python GUI security project, password entropy calculator, password validator python, cybersecurity python project, beginner tkinter projects

---

## ✨ Features

* 🔍 **Real-time password analysis**
* 📊 **Strength meter with progress bar**
* 🧠 **Entropy calculation (bits-based security measurement)**
* ⚠️ **Actionable feedback suggestions**
* 🔒 **Show/Hide password toggle**
* 🚫 **Common password detection (wordlist-based)**
* 🧪 **Sample password tester**
* 🧹 **One-click clear/reset**

---

## 🖥️ Application Overview

This Python Tkinter app evaluates passwords and categorizes them into:

* Very Weak
* Weak
* Moderate
* Strong
* Very Strong

Includes:

* Color-coded strength indicator
* Dynamic progress bar
* Scrollable feedback panel

---

## 📦 Requirements

* Python 3.x
* Tkinter (comes pre-installed with most Python distributions)

---

## ⚙️ Installation & Usage

### 1. Clone the repository

```bash
git clone https://github.com/rotichtimothy/password_strength_checker.git
cd password_strength_checker
```

### 2. Run the application

```bash
python password_strength_checker.py
```

---

## 🧠 How the Password Checker Works

### ✅ 1. Complexity Rules

The password is evaluated based on:

* Length (minimum 8 characters)
* Lowercase letters (a-z)
* Uppercase letters (A-Z)
* Numbers (0-9)
* Special characters (!@#$%^&*)

---

### 📊 2. Entropy Calculation

Password strength is also measured using entropy:

```
Entropy = length × log₂(character set size)
```

* Higher entropy → harder to crack
* Helps estimate resistance against brute-force attacks

---

### 🚫 3. Common Password Detection

The app checks passwords against a local dataset (`common_passwords.txt`) to detect weak and commonly used passwords.

If detected:

* Strength score is penalized
* User gets a warning

---

## 📂 Project Structure

```
├── password_strength_checker.py
├── common_passwords.txt   # Auto-generated wordlist
└── README.md
```

---

## 🧪 Example Test Cases

| Password               | Strength    | Notes             |
| ---------------------- | ----------- | ----------------- |
| 123456                 | Very Weak   | Common password   |
| password               | Very Weak   | Easily guessable  |
| Password123!           | Moderate    | Needs improvement |
| MySecurePassword123!@# | Very Strong | High entropy      |

---

## 📈 Use Cases

* 🔐 Learning **password security concepts**
* 🧑‍💻 Practicing **Python Tkinter GUI development**
* 🛡️ Building **cybersecurity tools**
* 🎓 Academic or portfolio projects

---

## 🛠️ Future Enhancements

* Integration with **Have I Been Pwned API**
* Dark mode UI
* Password generator
* Custom password policies
* Export results to file

---

## 🤝 Contributing

Contributions are welcome!

1. Fork the repo
2. Create a new branch
3. Make your changes
4. Submit a pull request

---

## ⭐ Support

If you found this project useful:

* ⭐ Star the repository
* 🍴 Fork it
* 📢 Share it

---

## 📜 License

This project is licensed under the MIT License.

---

## 👨‍💻 Author

Built using **Python + Tkinter** for GUI-based password security analysis.

---
