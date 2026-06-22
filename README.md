#  Password Strength Analyzer

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)
![Status](https://img.shields.io/badge/Status-Active-brightgreen.svg)

## 📖 Overview

A sophisticated command-line tool that evaluates password strength using multiple security criteria. The analyzer provides a comprehensive score, strength rating, and actionable feedback to help users create more secure passwords.

This project was developed as part of my portfolio in Computer Science, demonstrating practical problem-solving skills and clean code practices.

##  Features

- **Multi-Factor Scoring System** — Evaluates passwords based on length, uppercase/lowercase letters, digits, special characters, and common pattern detection
- **Real-Time Feedback** — Provides specific, actionable suggestions for improving password strength
- **Common Pattern Recognition** — Detects and penalizes frequently used weak patterns (e.g., "123", "qwerty", "password")
- **Secure Input** — Uses `getpass` module to hide password input in the terminal
- **Interactive CLI** — User-friendly command-line interface with continuous evaluation loop

##  Scoring Algorithm

 Criterion + Points -->

 Length ≥ 12 characters | +2 
 Length ≥ 8 characters | +1 
 Contains uppercase letters (A-Z) | +1 
 Contains lowercase letters (a-z) | +1 
 Contains digits (0-9) | +1 
 Contains special characters | +1 
 Contains common weak pattern | -1 

### Strength Ratings

 Score | Rating 

 5–6 | Very Strong
 4 | Strong
 3 | Medium
 1–2 | Weak
 0 | Very Weak

##  Technologies Used

- **Python 3.8+** — Core programming language
- **Regular Expressions (`re`)** — Pattern matching for character classes and weak pattern detection
- **`getpass`** — Secure password input without echo
- **Standard Library Only** — No external dependencies required

## Project Structure

PasswordStrengthAnalyzer/
    analyzer.py # Core analysis engine with scoring logic
    main.py # CLI interface and user interaction loop
    README.md # Project documentation

## Getting Started

### Prerequisites

Python 3.8 or higher installed on your system
Git (for cloning the repository)

### Installation & Usage

1. **Clone the repository:**
   ```bash
   git clone https://github.com/Sariiilonn/Passwordstrengthanalyzer.git