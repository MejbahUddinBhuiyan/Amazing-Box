# 🎮 Amazing Box – Optimized OpenGL Animation (Python)

## 📌 Project Overview
Amazing Box is an interactive 2D animation project developed using **PyOpenGL** and **GLUT**.  
The program allows users to create moving balls dynamically, control their speed, toggle blinking effects, and freeze or resume the animation in real time.

This project focuses on **efficient rendering, smooth animation, and responsive user interaction**.

---

## 🛠 Technologies Used
- Python 3.x
- PyOpenGL
- GLUT (OpenGL Utility Toolkit)

---

## 🖥 Window Configuration
- **Width:** 1000 pixels  
- **Height:** 500 pixels  
- **Projection:** 2D Orthographic  

---

## 🎯 Features

### 🟢 Ball Creation
- Right mouse click creates a new ball at the cursor position.
- Each ball:
  - Moves diagonally
  - Has a random color
  - Bounces off the window boundaries

---

### ⚡ Speed Control
- **Up Arrow (⬆)** → Increases speed (×2)
- **Down Arrow (⬇)** → Decreases speed (÷2)
- Speed changes apply to all existing balls.

---

### ✨ Blinking Effect
- **Left mouse click** toggles blinking ON or OFF.
- When blinking is enabled, balls alternate between their original color and black.

---

### ❄ Freeze / Resume
- **Space Bar** freezes or resumes all motion and blinking.

---

## 🎮 Controls Summary

| Input | Action |
|------|-------|
| Right Mouse Click | Create a new ball |
| Left Mouse Click | Toggle blinking |
| Space Bar | Freeze / Resume |
| Up Arrow | Increase speed |
| Down Arrow | Decrease speed |

---

## 🚀 Performance Optimizations
- Timer-based animation (~60 FPS)
- Single redraw per frame
- No blocking console output during interaction
- Efficient color and blinking state handling
- Smooth and responsive ball creation

---

## 📂 Project Structure

  Amazing_Box/  
     ├── main.py  
     └── README.md

---

## ▶ How to Run

### 1️⃣ Install Dependencies
```bash
pip install PyOpenGL PyOpenGL_accelerate

python main.py

🧪 Tested Environment

    -Python 3.9+

    -Windows / Linux

    -OpenGL 2.0+
```
### 👨‍💻 Author: 
Mejbah Uddin Bhuiyan<br>
BSc in Computer Science & Engineering<br>
BRAC University


### 📜 License

This project is intended for educational and academic use.  
You are free to modify and extend it.
    
