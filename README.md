# Plagiarism Detector using String Matching Algorithms

## 📌 Project Overview

This project is a plagiarism detection system developed in Python using three classical string matching algorithms:

* Naive String Matching
* Knuth-Morris-Pratt (KMP)
* Rabin-Karp

The system compares two text documents, identifies matching content, calculates similarity percentages, and generates a plagiarism report.

The project demonstrates the practical application of Data Structures and Algorithms (DSA) in text analysis and plagiarism detection.

---

## 🚀 Features

* Read and process text documents
* Text preprocessing and cleaning
* Sentence splitting
* Tokenization
* Naive String Matching implementation
* KMP Algorithm implementation
* Rabin-Karp Algorithm implementation
* Similarity percentage calculation
* Matching phrase extraction
* Automated plagiarism report generation
* Command-line execution

---

## 🛠️ Technologies Used

* Python 3
* String Matching Algorithms
* File Handling
* Hashing Techniques
* Data Structures and Algorithms

---

## 📂 Project Structure

```text
plagiarism-detector/
│
├── data/
│   ├── original.txt
│   └── submitted.txt
│
├── images/
│   ├── project_structure.png
│   ├── original_document.png
│   ├── submitted_document.png
│   ├── program_execution.png
│   └── report_output.png
│
├── outputs/
│   └── report.txt
│
├── src/
│   ├── file_reader.py
│   ├── preprocessor.py
│   ├── naive_match.py
│   ├── kmp.py
│   ├── rabin_karp.py
│   ├── similarity.py
│   └── report.py
│
├── main.py
├── README.md
├── requirements.txt
└── .gitignore
```

---

## ⚙️ Installation

### Clone the Repository

```bash
git clone <repository-url>
cd plagiarism-detector
```

### Verify Python Installation

```bash
python --version
```

or

```bash
python3 --version
```

---

## ▶️ Running the Project

Windows:

```bash
python main.py
```

Linux / macOS:

```bash
python3 main.py
```

---

## 🧪 Sample Input

### original.txt

```text
Data Structures and Algorithms are important subjects in Computer Science.

Students should understand searching, sorting, stacks, queues, trees and graphs.

These concepts help in solving real-world programming problems efficiently.
```

### submitted.txt

```text
Algorithms are important subjects in Computer Science.

Students should understand searching and sorting techniques.

These concepts help solve programming problems effectively.
```

---

## 📊 Sample Output

```text
==================================================
PLAGIARISM DETECTION REPORT
==================================================

Naive Similarity      : 85.71%
KMP Similarity        : 85.71%
Rabin-Karp Similarity : 85.71%

Final Similarity      : 85.71%
Similarity Level      : Very High Similarity

Status                : Potential Plagiarism Detected
```

---

## 🔍 Algorithms Used

### 1. Naive String Matching

Compares text character by character and identifies matching patterns.

### 2. KMP Algorithm

Uses the Longest Prefix Suffix (LPS) table to reduce unnecessary comparisons.

### 3. Rabin-Karp Algorithm

Uses rolling hash functions for efficient pattern matching.

---

## 📈 Similarity Calculation

The final plagiarism percentage is calculated as:

```text
Final Similarity =
(Naive Score + KMP Score + Rabin-Karp Score) / 3
```

---

## 📸 Project Screenshots

### Project Structure

Add screenshot:

```text
images/project_structure.png
```

### Original Document

```text
images/original_document.png
```

### Submitted Document

```text
images/submitted_document.png
```

### Program Execution

```text
images/program_execution.png
```

### Generated Report

```text
images/report_output.png
```

---

## 🎯 Learning Outcomes

Through this project, I learned:

* String Matching Algorithms
* Pattern Searching Techniques
* Hashing Concepts
* File Handling in Python
* Modular Software Development
* Report Generation
* DSA-Based Problem Solving

---

## 👨‍💻 Author

Developed as a DSA project for learning and placement preparation.
