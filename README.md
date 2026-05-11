# Resume Matching Engine

An intelligent Resume-to-Job Matching system built for the Redrob AI Campus Hackathon. This project evaluates 10 candidate resumes against 3 job descriptions using Natural Language Processing (NLP) concepts like TF-IDF vectorization and Cosine Similarity, implemented entirely from scratch without external Machine Learning libraries.

## 🚀 Tech Stack

- **Language:** Pure Python (No external dependencies)
- **Standard Libraries:** `math`
- **Algorithms Implemented from Scratch:**
  - Optimized Skill Normalization & Tokenization
  - Sparse Term Frequency-Inverse Document Frequency (TF-IDF)
  - Sparse Cosine Similarity
  - Ranking System

*Note: The implementation strictly adheres to the constraint of not using ML/Data Science libraries like `scikit-learn`, `numpy`, or `pandas`.*

## ⚡ Performance Optimizations

The matching engine has been highly optimized for efficiency:

| Feature | Optimization | Impact |
|---|---|---|
| **Normalization** | O(1) Dictionary lookups for aliases | Replaces O(m) linear scans per token. |
| **TF-IDF Storage** | Sparse Vector representation | Only non-zero skills are stored and processed. |
| **Similarity** | Sparse Dot Product | Skips redundant zero-multiplications. |
| **Pre-computation** | Cached Magnitudes | Magnitude calculation is done once per vector. |
| **DF Calculation** | Single-pass scan | Counts document frequencies in one pass across the corpus. |

## 📋 Features & Workflow

The matching engine processes data through a comprehensive, optimized pipeline:

### 1. Skill Normalization Pipeline
Raw skill strings from both resumes and Job Descriptions (JDs) are processed through a rigorous normalization phase:
- **Tokenization:** Splits raw strings by commas, trims whitespace, and converts to lowercase.
- **O(1) Mapping:** Uses a pre-computed alias dictionary to handle both single tokens and multi-word phrases (e.g., "spring boot" → "spring_boot") in constant time.
- **Deduplication:** Uses dictionary keys to remove duplicate skills while preserving the original order of appearance.

### 2. Vocabulary Construction
A master vocabulary and a reverse index (lookup map) are built dynamically from the resume dataset. This index allows for O(1) mapping of skills to their respective vector dimensions.

### 3. TF-IDF Calculation
Vectors are calculated manually using a sparse approach:
- **Term Frequency (TF):** Calculated as `1 / total_unique_skills`.
- **Document Frequency (DF):** Calculated in a single efficient pass over the resume corpus.
- **Inverse Document Frequency (IDF):** Calculated as `ln(Total Resumes / DF)`.
- **Sparse TF-IDF:** Only non-zero components are stored in a dictionary, significantly reducing memory footprint and processing time.

### 4. Job Description Vectors
Job descriptions are mapped to a set of indices from the resume vocabulary and a pre-computed magnitude for efficient similarity comparison.

### 5. Sparse Cosine Similarity Calculation
The engine computes the cosine similarity by iterating **only** over the non-zero skills present in the resume. 
- **Formula Used:** `(A · B) / (|A| × |B|)`
- This sparse implementation is significantly faster than dense vector multiplication as it avoids thousands of zero-product operations.

### 6. Candidate Ranking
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
