import tkinter as tk
from tkinter import ttk, messagebox
import math
import re
import os


class PasswordStrengthChecker:
    def __init__(self, root):
        self.root = root
        self.root.title("Password Strength Checker")
        self.root.geometry("600x500")
        self.root.resizable(False, False)
        
        # Load common passwords wordlist
        self.common_passwords = self.load_common_passwords()
        
        self.setup_ui()
        
    def load_common_passwords(self):
        # Create a small wordlist if it doesn't exist
        wordlist_path = "common_passwords.txt"
        if not os.path.exists(wordlist_path):
            common_passwords = [
                "123456", "password", "123456789", "12345678", "12345", 
                "1234567", "1234567890", "qwerty", "abc123", "password123",
                "111111", "123123", "admin", "letmein", "welcome", "monkey",
                "password1", "123qwe", "iloveyou", "princess", "123456789a",
                "123456a", "1234567890", "123456789a", "1234567890a", "12345678901"
            ]
            with open(wordlist_path, 'w') as f:
                for pwd in common_passwords:
                    f.write(pwd + '\n')
        
        with open(wordlist_path, 'r') as f:
            return {line.strip().lower() for line in f if line.strip()}
    
    def calculate_entropy(self, password):
        if not password:
            return 0
        
        # Character set sizes
        lowercase = 26
        uppercase = 26
        digits = 10
        symbols = 32  # Common special characters
        
        # Determine character set used
        charset_size = 0
        if re.search(r'[a-z]', password):
            charset_size += lowercase
        if re.search(r'[A-Z]', password):
            charset_size += uppercase
        if re.search(r'[0-9]', password):
            charset_size += digits
        if re.search(r'[^a-zA-Z0-9]', password):
            charset_size += symbols
        
        # Entropy = log2(charset_size^length)
        if charset_size == 0:
            return 0
        return len(password) * math.log2(charset_size)
    
    def check_password_strength(self, password):
        if not password:
            return {"strength": "", "score": 0, "feedback": ["Password cannot be empty"]}
        
        feedback = []
        score = 0
        
        # Length check
        if len(password) < 8:
            feedback.append("Password is too short (minimum 8 characters)")
        else:
            score += 1
            if len(password) >= 12:
                score += 1
            if len(password) >= 16:
                score += 1
        
        # Complexity checks
        if re.search(r'[a-z]', password):
            score += 1
        else:
            feedback.append("Add lowercase letters")
            
        if re.search(r'[A-Z]', password):
            score += 1
        else:
            feedback.append("Add uppercase letters")
            
        if re.search(r'[0-9]', password):
            score += 1
        else:
            feedback.append("Add numbers")
            
        if re.search(r'[^a-zA-Z0-9]', password):
            score += 1
        else:
            feedback.append("Add special characters (e.g., !@#$%^&*)")
        
        # Check for common passwords
        if password.lower() in self.common_passwords:
            feedback.append("Password is too common - avoid using common passwords")
            score = max(0, score - 2)  # Penalize heavily
        
        # Calculate entropy
        entropy = self.calculate_entropy(password)
        
        # Determine strength based on score and entropy
        if score >= 6 and entropy >= 60:
            strength = "Very Strong"
        elif score >= 5 and entropy >= 50:
            strength = "Strong"
        elif score >= 4 and entropy >= 40:
            strength = "Moderate"
        elif score >= 3 and entropy >= 30:
            strength = "Weak"
        else:
            strength = "Very Weak"
        
        # Add entropy feedback
        feedback.append(f"Entropy: {entropy:.1f} bits")
        
        return {"strength": strength, "score": score, "feedback": feedback, "entropy": entropy}
    
    def update_strength_display(self, password):
        result = self.check_password_strength(password)
        
        # Update strength label
        self.strength_label.config(text=result["strength"], 
                                  foreground=self.get_strength_color(result["strength"]))
        
        # Update progress bar
        max_score = 8  # Maximum possible score
        progress = (result["score"] / max_score) * 100
        self.progress_bar["value"] = min(progress, 100)
        
        # Update entropy value
        self.entropy_label.config(text=f"Entropy: {result['entropy']:.1f} bits")
        
        # Update feedback list
        self.feedback_list.delete(0, tk.END)
        for item in result["feedback"]:
            self.feedback_list.insert(tk.END, "• " + item)
    
    def get_strength_color(self, strength):
        colors = {
            "Very Strong": "#2ecc71",  # Green
            "Strong": "#27ae60",       # Darker green
            "Moderate": "#f39c12",     # Orange
            "Weak": "#e74c3c",         # Red
            "Very Weak": "#c0392b"     # Darker red
        }
        return colors.get(strength, "black")
    
    def on_password_change(self, event=None):
        password = self.password_entry.get()
        self.update_strength_display(password)
    
    def setup_ui(self):
        # Title
        title_label = tk.Label(self.root, text="Password Strength Checker", 
                              font=("Helvetica", 18, "bold"))
        title_label.pack(pady=(20, 10))
        
        # Password input
        input_frame = tk.Frame(self.root)
        input_frame.pack(pady=10, padx=20, fill=tk.X)
        
        tk.Label(input_frame, text="Enter Password:", font=("Helvetica", 12)).pack(anchor="w")
        self.password_entry = tk.Entry(input_frame, show="*", font=("Helvetica", 12), width=40)
        self.password_entry.pack(pady=5, fill=tk.X)
        self.password_entry.bind("<KeyRelease>", self.on_password_change)
        
        # Show/hide password toggle
        self.show_password_var = tk.BooleanVar()
        self.show_password_checkbox = tk.Checkbutton(
            input_frame, 
            text="Show Password", 
            variable=self.show_password_var,
            command=self.toggle_password_visibility
        )
        self.show_password_checkbox.pack(pady=5)
        
        # Strength indicator
        strength_frame = tk.Frame(self.root)
        strength_frame.pack(pady=10, padx=20, fill=tk.X)
        
        tk.Label(strength_frame, text="Strength:", font=("Helvetica", 12)).pack(anchor="w")
        self.strength_label = tk.Label(strength_frame, text="", font=("Helvetica", 14, "bold"))
        self.strength_label.pack(pady=5)
        
        # Progress bar
        self.progress_bar = ttk.Progressbar(strength_frame, mode="determinate", length=400)
        self.progress_bar.pack(pady=5)
        
        # Entropy display
        self.entropy_label = tk.Label(strength_frame, text="Entropy: 0.0 bits", font=("Helvetica", 10))
        self.entropy_label.pack(pady=5)
        
        # Feedback list
        feedback_frame = tk.Frame(self.root)
        feedback_frame.pack(pady=10, padx=20, fill=tk.BOTH, expand=True)
        
        tk.Label(feedback_frame, text="Feedback:", font=("Helvetica", 12)).pack(anchor="w")
        
        scrollbar = tk.Scrollbar(feedback_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.feedback_list = tk.Listbox(feedback_frame, yscrollcommand=scrollbar.set, 
                                       font=("Helvetica", 10), height=8)
        self.feedback_list.pack(pady=5, fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.feedback_list.yview)
        
        # Instructions
        instructions = tk.Label(self.root, text="\nPassword should include: uppercase, lowercase, numbers, special characters, and be at least 8 characters long", 
                               font=("Helvetica", 9), fg="gray", wraplength=560)
        instructions.pack(pady=(20, 10))
        
        # Clear button
        clear_button = tk.Button(self.root, text="Clear", command=self.clear_password, 
                                font=("Helvetica", 10), bg="#e74c3c", fg="white")
        clear_button.pack(pady=5)
        
        # Test button
        test_button = tk.Button(self.root, text="Test Sample Passwords", command=self.test_sample_passwords, 
                               font=("Helvetica", 10), bg="#3498db", fg="white")
        test_button.pack(pady=5)
        
    def toggle_password_visibility(self):
        if self.show_password_var.get():
            self.password_entry.config(show="")
        else:
            self.password_entry.config(show="*")
    
    def clear_password(self):
        self.password_entry.delete(0, tk.END)
        self.strength_label.config(text="", foreground="black")
        self.progress_bar["value"] = 0
        self.entropy_label.config(text="Entropy: 0.0 bits")
        self.feedback_list.delete(0, tk.END)
    
    def test_sample_passwords(self):
        sample_passwords = ["123456", "Password123!", "MySecurePassword123!@#", "abc", "password"]
        for pwd in sample_passwords:
            result = self.check_password_strength(pwd)
            message = f"'{pwd}' -> {result['strength']} (Score: {result['score']}/8, Entropy: {result['entropy']:.1f} bits)"
            messagebox.showinfo("Sample Test", message)


if __name__ == "__main__":
    root = tk.Tk()
    app = PasswordStrengthChecker(root)
    root.mainloop()