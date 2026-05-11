# Resume Matching Engine

An intelligent Resume-to-Job Matching system built for the Redrob AI Campus Hackathon. This project evaluates 10 candidate resumes against 3 job descriptions using Natural Language Processing (NLP) concepts like TF-IDF vectorization and Cosine Similarity, implemented entirely from scratch without external Machine Learning libraries.

## 🚀 Tech Stack

- **Language:** Pure Python (No external dependencies)
- **Standard Libraries:** `math`
- **Algorithms Implemented from Scratch:**
  - Skill Normalization & Tokenization
  - Term Frequency-Inverse Document Frequency (TF-IDF)
  - Cosine Similarity
  - Ranking System

*Note: The implementation strictly adheres to the constraint of not using ML/Data Science libraries like `scikit-learn`, `numpy`, or `pandas`.*

## 📋 Features & Workflow

The matching engine processes data through a comprehensive, multi-stage pipeline:

### 1. Skill Normalization Pipeline
Raw skill strings from both resumes and Job Descriptions (JDs) are processed through a rigorous normalization phase:
- **Tokenization:** Splits raw strings by commas, trims whitespace, and converts to lowercase.
- **Multi-Word Phrase Matching:** Identifies compound skills (e.g., "machine learning" → "machine_learning") *before* matching single tokens, ensuring semantic integrity.
- **Alias Mapping:** Standardizes various spellings and synonyms using a predefined dictionary (e.g., "pyhton" → "python", "js" → "javascript").
- **Unknown Token Removal:** Discards any unrecognized skills not present in the master aliases dictionary.
- **Deduplication:** Removes duplicate skills from a single document while preserving the original order of appearance.

### 2. Vocabulary Construction
A master vocabulary list is built dynamically containing all unique, normalized skills found across **only** the resume dataset. This defines the feature space for our vectors.

### 3. TF-IDF Calculation
Vectors are calculated manually:
- **Term Frequency (TF):** Calculated as `1 / total_unique_skills` for each skill in a resume, reflecting that each skill holds equal weight within that specific resume after deduplication.
- **Document Frequency (DF):** Counts how many resumes contain each skill.
- **Inverse Document Frequency (IDF):** Calculated as `ln(Total Resumes / DF)`. No smoothing techniques are applied.
- **TF-IDF Vector:** The final vector for each resume is the product of `TF * IDF` aligned with the master vocabulary.

### 4. Job Description Vectors
Job descriptions (combining required and preferred skills) are mapped to the same vocabulary using a **binary vector** (1 if the skill is present in the JD, 0 if it is not).

### 5. Cosine Similarity Calculation
The engine computes the cosine similarity between each resume's TF-IDF vector and each JD's binary vector. This measures the cosine of the angle between the two multi-dimensional vectors, providing a normalized score between 0 and 1 indicating their alignment.
- **Formula Used:** `(A · B) / (|A| × |B|)`
- Calculated using native Python loops and math functions.

### 6. Candidate Ranking
- Candidates are scored for each Job Description based on their cosine similarity.
- Results are sorted in descending order of their score.
- **Tie-Breaking:** If scores match, candidates are ranked alphabetically by name.
- The top 3 candidates are selected for each role.

## ⚙️ How to Run

Because this project relies purely on standard Python, no `pip install` or virtual environment is required.

1. Ensure you have Python installed (Python 3.x is recommended).
2. Clone or download the repository.
3. Open a terminal or command prompt in the project directory.
4. Execute the main script:

```bash
python resume_matcher.py
```

## 📊 Expected Output Format

The console will output the progress of the pipeline and conclude with the Top 3 candidates for each role along with their similarity scores.

```
JD-1 -- Kakao (Seoul) (ML Engineer)
Sneha Patel(0.57), Karan Mehta(0.53), Arjun Sharma(0.40)

JD-2 -- Naver (Seongnam) (Backend Engineer)
Rahul Gupta(0.81), Ananya Krishnan(0.28), Deepika Rao(0.19)

JD-3 -- Line (Seoul) (Frontend Engineer)
Aditya Kumar(0.67), Priya Nair(0.58), Ananya Krishnan(0.35)
```
*(Note: Scores reflect exact mathematical computation of the TF-IDF and cosine similarity formulas).*
