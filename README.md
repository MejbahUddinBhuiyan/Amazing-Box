🎮 Amazing Box – Optimized OpenGL Animation (Python)
📌 Project Overview

Amazing Box is an interactive 2D animation project built using PyOpenGL and GLUT.
Users can dynamically create moving points (balls) inside a window, control their speed, toggle blinking effects, and freeze/unfreeze animation in real time.

This project demonstrates:

Event-driven programming

Real-time animation

Efficient rendering optimization

Keyboard and mouse interaction using OpenGL

🛠 Technologies Used

Python 3.x

PyOpenGL

GLUT (OpenGL Utility Toolkit)

🖥 Window Specifications
Property	Value
Width	1000 pixels
Height	500 pixels
Coordinate System	2D Orthographic
🎯 Features
🟢 Dynamic Ball Creation

Right Mouse Click creates a new ball at the cursor position.

Each ball:

Moves diagonally

Has a random color

Bounces off window boundaries

⚡ Speed Control

⬆ Up Arrow → Double the speed of all balls

⬇ Down Arrow → Halve the speed of all balls

Speed changes apply globally and instantly.

✨ Blinking Effect

Left Mouse Click toggles blinking ON/OFF

When enabled:

Balls blink between their original color and black

Blinking is time-controlled for smooth visuals

❄ Freeze / Resume Animation

Space Bar (SPACE)

Freeze all motion and blinking

Press again to resume

🚀 Performance Optimizations

This optimized version ensures instant responsiveness and smooth animation:

✔ No blocking print() calls during rendering
✔ Single glutPostRedisplay() per frame
✔ Timer-based animation (~60 FPS)
✔ Efficient color and blinking state handling
✔ Reduced redundant OpenGL state changes

🎮 Controls Summary
Input	Action
Right Click	Create a new ball
Left Click	Toggle blinking
Space Bar	Freeze / Resume
Up Arrow	Increase speed
Down Arrow	Decrease speed
🧠 Program Structure
Amazing_Box/
│
├── main.py          # Main OpenGL application
├── README.md        # Project documentation

🔹 Key Components

NewPoint class → Handles movement, color, and rendering

Timer-based loop → Ensures stable FPS

Event listeners → Keyboard & mouse interaction

Orthographic projection → Simple 2D rendering

▶ How to Run
1️⃣ Install Required Packages
pip install PyOpenGL PyOpenGL_accelerate

2️⃣ Run the Program
python main.py

🧪 Tested Environment

OS: Windows / Linux

Python: 3.9+

GPU: Integrated or Dedicated

OpenGL: 2.0+

📈 Possible Extensions

Ball-to-ball collision detection

Gravity and physics-based motion

Trail or glow effects

Shape variation (circles, squares)

Migration to Modern OpenGL (VBO/VAO)

👨‍💻 Author

Mejbah Uddin Bhuiyan
BSc in Computer Science & Engineering
BRAC University

📜 License

This project is for educational and academic use.
You are free to modify and extend it.