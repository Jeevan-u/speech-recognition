# Smart AI Assistant (Speech Recognition)

A functional, real-time voice-activated Smart AI Assistant that uses Automatic Speech Recognition (ASR) to process voice commands and Text-to-Speech (TTS) to provide spoken feedback. This project showcases the practical application of voice recognition technology in an interactive desktop system.

---

## 📖 Table of Contents
- [About the Project](#-about-the-project)
- [Key Features](#-key-features)
- [How It Works (Methodology)](#-how-it-works-methodology)
- [System Design](#-system-design)
- [Getting Started](#-getting-started)
- [Limitations](#-limitations)
- [Acknowledgments](#-acknowledgments)

---

## 💡 About the Project

[cite_start]This project implements a **Smart AI Assistant** that operates in real-time, built using Python[cite: 46, 51]. [cite_start]It integrates the `speech_recognition` library for capturing and transcribing user audio and `pyttsx3` for synthesized voice output[cite: 47]. [cite_start]The successful completion of this project was a partial fulfillment of the requirements for the degree of Bachelor of Technology at **Rai Technology University**[cite: 31].

[cite_start]The assistant was developed by the team of **Jeevan KL**, **Chandan H**, **Towhid Aalam**, and **Dhamodhara** for their 3rd Semester B.Tech CSE AIML program during the 2025-2026 session[cite: 4, 5, 6, 7, 8, 9, 10, 30].

## ✨ Key Features

* [cite_start]**Voice-Controlled Execution**: The assistant processes voice commands to execute various actions[cite: 55].
* [cite_start]**ASR and TTS Implementation**: It uses the `speech_recognition` library with Google's API to convert speech to text (ASR) and `pyttsx3` to convert text responses to natural-sounding speech (TTS)[cite: 47, 53, 54].
* [cite_start]**Diverse Task Handling**: The system can fetch the time and date, search the web, get summaries from Wikipedia, and play media on YouTube[cite: 48].
* [cite_start]**Real-time Status Feedback**: A minimal **tkinter GUI** displays the assistant's current state, such as **Listening** or **Processing**, to the user[cite: 48, 56, 90].
* [cite_start]**Robust Multi-threading**: A multi-threaded architecture is used to ensure the GUI remains responsive while the system is waiting for voice input or processing a command[cite: 89, 225].

---

## ⚙️ How It Works (Methodology)

[cite_start]The system utilizes a sequential **pipelined approach** involving four main phases to execute a command[cite: 69]:

1.  [cite_start]**Audio Acquisition**: The `sr.Microphone()` object captures live audio, and `listener.adjust_for_ambient_noise()` pre-processes the input to filter background noise[cite: 72, 73, 86].
2.  [cite_start]**Speech Processing (ASR)**: The recorded audio is sent to the **Google Speech Recognition API** via `listener.recognize_google(voice)` to convert the speech into a text string[cite: 76, 86].
3.  [cite_start]**Command Logic**: The recognized text is analyzed using Python's `if...elif...` conditional statements to identify keywords (e.g., "play," "time," "wikipedia") and execute the corresponding task using external libraries like `pywhatkit` or `wikipedia`[cite: 78, 81, 86].
4.  [cite_start]**Text-to-Speech (TTS) Output**: The `talk(text)` function uses the `pyttsx3` engine to synthesize the response text and speak it back to the user[cite: 83, 85, 86].

---

## 💻 System Design

[cite_start]The assistant is implemented with a **multi-threaded design** to maintain responsiveness[cite: 89].

* [cite_start]**GUI Thread (Main)**: Handles the `tkinter` window (`root.mainloop()`) and updates the status label (e.g., "Listening...")[cite: 90].
* [cite_start]**Assistant Thread (Daemon)**: A separate thread runs the core `run_assistant()` function, which contains the blocking calls for microphone input (`take_command()`) and speech synthesis (`talk()`)[cite: 91]. [cite_start]This separation prevents the user interface from freezing[cite: 225].

## 🚀 Getting Started

### Prerequisites

* Python 3.x
* The following required Python libraries:

You can install the required libraries using pip:
```bash
