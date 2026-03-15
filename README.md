# TruthLens

TruthLens is a lightweight **AI-assisted fake news detection tool** built with Natural Language Processing techniques.
It analyzes a news article pasted by the user and estimates the probability that the content may be misleading or fake.

The system evaluates the text using keyword-based NLP signals and credibility checks to provide an instant prediction.

---

## Features

* Paste news article for instant analysis
* Fake news probability meter
* Suspicious keyword highlighting
* Visual probability chart
* Confusion-style probability visualization
* Simple NLP-based analysis pipeline

---

## How It Works

TruthLens follows a simple NLP workflow:

1. User pastes a news article.
2. The system performs keyword extraction.
3. Suspicious or sensational phrases are detected.
4. A scoring algorithm estimates the probability of fake news.
5. Results are displayed using a visual probability chart.

---

## Tech Stack

* Python
* Natural Language Processing (NLP)
* Streamlit
* Matplotlib
* Requests API

---

## Installation

Clone the repository:

```
git clone https://github.com/YOUR_USERNAME/TruthLens.git
```

Navigate into the project folder:

```
cd TruthLens
```

Install dependencies:

```
pip install -r requirements.txt
```

Run the application:

```
streamlit run app.py
```

---

## Example Usage

1. Open the app in the browser.
2. Paste a news article.
3. Click **Analyze Article**.
4. View fake news probability and detected keywords.

---

## Project Structure

```
TruthLens
│
├── app.py
├── checker.py
├── requirements.txt
└── README.md
```

---

## Future Improvements

* Integration with trusted news databases
* Advanced NLP transformer models
* Real-time credibility scoring
* Source verification system
* Expanded misinformation detection

---

## Author

Akshay Pratap
B.Tech CSE | Data Science Minor
Interested in AI, NLP, and intelligent systems.
