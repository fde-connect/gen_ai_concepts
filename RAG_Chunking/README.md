# RAG – Document Chunking

## 1. What is Chunking?

Chunking is the process of dividing large documents or text into smaller, meaningful pieces called **chunks**.

In RAG (Retrieval-Augmented Generation), instead of processing an entire document at once, we divide the document into smaller sections so that the system can easily search and retrieve relevant information.

### Real-Time Example

Imagine you have a PDF containing 100 pages about Python programming.

Instead of sending all 100 pages to the LLM, we divide the document into smaller pieces.

**Original Document:**

```text
Python is a programming language.

Python supports different data types.

Variables are used to store values.

Python supports conditional statements.

Functions are reusable blocks of code.
```

**After Chunking:**

**Chunk 1:**
```text
Python is a programming language.

Python supports different data types.
```

**Chunk 2:**
```text
Variables are used to store values.

Python supports conditional statements.
```

**Chunk 3:**
```text
Functions are reusable blocks of code.
```

### LangChain Text Splitters

LangChain provides a separate module specifically for document chunking called:

```bash
pip install langchain-text-splitters
```

---

## 2. Why Do We Need Chunking?

There are five important reasons.

### 1. Large Document Handling

Documents can contain hundreds or thousands of pages. Splitting them into smaller pieces makes processing easier.

### 2. Better Search Results

Suppose a user asks:

"What are Python data types?"

Instead of searching the entire document, RAG can retrieve the specific chunk containing information about Python data types.

### 3. Better Embeddings

We generate embeddings for chunks instead of creating one embedding for the entire large document.

This helps represent individual topics more precisely.

### 4. Efficient Token Usage

Sending an entire document to an LLM can consume many tokens. Retrieving only relevant chunks reduces unnecessary context.

### 5. Better Context for LLM

The LLM receives relevant information rather than unrelated content from the entire document.

---

## 3. How Do We Decide Chunk Size?

Chunk size depends on three major factors:

1. Document content.
2. LLM context window.
3. Retrieval accuracy.

There is no single fixed chunk size for every RAG application.

### Recommended Chunk Sizes

| Chunk Size | Suitable For |
|---|---|
| 64–128 tokens | Short, fact-based answers |
| 256 tokens | Medium-sized information |
| 512 tokens | Broader contextual information |
| 512–1,024 tokens | Long-context retrieval |

**Common starting point:**

- Chunk Size: 512–1,024 tokens.
- Chunk Overlap: 10–20%.

These are starting recommendations, not fixed rules. The best configuration should be determined through testing retrieval quality.

---

## 4. What Are Chunk Size and Chunk Overlap?

These are two important concepts in chunking.

### Chunk Size

Chunk size determines how much text each chunk contains.

For example:

If chunk size is 500 tokens, the text splitter tries to create chunks containing approximately 500 tokens.

### Chunk Overlap

Overlap means repeating a small portion of the previous chunk in the next chunk.

**Formula:**

```text
Overlap = Chunk Size × Overlap Percentage
```

Example:

```text
Chunk Size = 500 tokens
Overlap Percentage = 10%

Overlap = 500 × 0.10

Overlap = 50 tokens
```

Therefore, approximately 50 tokens will be repeated between consecutive chunks.

---

## 5. What Is Overlapping?

Overlapping means repeating a small portion of the previous chunk in the next chunk.

### Simple Example

Original Document:

```text
Python is a programming language.

Python is used in AI development.

LangChain helps developers build LLM applications.
```

### Without Overlap

**Chunk 1:**
```text
Python is a programming language.

Python is used in AI development.
```

**Chunk 2:**
```text
LangChain helps developers build LLM applications.
```

### With Overlap

**Chunk 1:**
```text
Python is a programming language.

Python is used in AI development.
```

**Chunk 2:**
```text
Python is used in AI development.

LangChain helps developers build LLM applications.
```

Notice that the sentence:

"Python is used in AI development."

appears in both chunks.

That repeated sentence is called **Overlapping**.

### Benefits of Chunk Overlap

1. **Preserves Context:** Helps retain surrounding information when splitting documents.
2. **Prevents Information Loss:** Important information near chunk boundaries is less likely to be missed.
3. **Improves Retrieval Quality:** Increases the possibility of retrieving relevant information with sufficient context.
4. **Maintains Sentence Continuity:** Related sentences can remain connected across chunks.
5. **Improves LLM Understanding:** Provides additional context to the LLM.
6. **Supports Better RAG Answers:** Helps the LLM generate more meaningful answers.

---

## 6. Example: Without Overlap vs With Overlap

### Without Overlap

**Chunk 1:**
```text
LangChain is a framework for building
LLM applications.
```

**Chunk 2:**
```text
It provides tools to connect LLMs
with external APIs.
```

If the user asks:

"What does it provide?"

Chunk 2 alone may not clearly identify what "It" refers to.

### With Overlap

**Chunk 1:**
```text
LangChain is a framework for building
LLM applications.
```

**Chunk 2:**
```text
LangChain is a framework for building
LLM applications.

It provides tools to connect LLMs
with external APIs.
```

Now Chunk 2 contains the reference to LangChain.

This helps preserve context.

---

# 7. Types of Text Splitters in LangChain

LangChain provides different text splitters.

### 1. CharacterTextSplitter

Splits text using one specified separator.

### 2. RecursiveCharacterTextSplitter

Tries multiple separators intelligently until suitable chunks are created.

### 3. TokenTextSplitter

Splits text based on token count rather than character count.

### 4. SemanticChunker

Splits text based on semantic meaning and contextual changes.

---

## 8. CharacterTextSplitter vs RecursiveCharacterTextSplitter

| CharacterTextSplitter | RecursiveCharacterTextSplitter |
|---|---|
| Uses one specified separator. | Uses multiple separators. |
| Simple splitting approach. | Recursive splitting approach. |
| May produce uneven chunks. | Tries to maintain the configured chunk size. |
| Suitable for simple text. | Suitable for general document splitting. |

---

## 9. What Is enumerate() in Python?

`enumerate()` is a built-in Python function that returns two values while looping:

1. Index – Position number.
2. Value – Actual item.

### Example

```python
students = ["Veera", "Chitti", "Ravi"]

for index, name in enumerate(students):
    print(index, name)
```

**Output:**

```text
0 Veera
1 Chitti
2 Ravi
```

### Explanation

- `index` represents the position of the item.
- `name` represents the actual student name.

We commonly use `enumerate()` when printing individual chunks.

---

# 10. What Is Semantic Chunking?

Semantic chunking is a document-splitting technique that divides text based on its meaning and context.

Instead of splitting after every 500 characters or 100 tokens, it tries to identify where one topic or idea ends and another begins.

### Simple Example

Consider the following text:

```text
Python is a programming language.

Python supports object-oriented programming.

Python is widely used in AI and machine learning.

AWS is a cloud computing platform.

AWS provides services like EC2, S3 and Lambda.
```

Here, we have two different topics:

**Topic 1: Python Programming**

- Python is a programming language.
- Python supports object-oriented programming.
- Python is widely used in AI and machine learning.

**Topic 2: AWS Cloud**

- AWS is a cloud computing platform.
- AWS provides services like EC2, S3 and Lambda.

Semantic chunking attempts to identify these meaningful topic boundaries.

---

## 11. Semantic Chunking – Installation

Install the required libraries:

```bash
pip install langchain-experimental langchain-huggingface sentence-transformers
```

---

## 12. Semantic Chunking – Practical Implementation

### Step 1: Import Libraries

```python
from langchain_experimental.text_splitter import SemanticChunker
from langchain_huggingface import HuggingFaceEmbeddings
```

### Step 2: Input Text

```python
text = """
Python is a programming language.

Python supports object-oriented programming.

Python is widely used in AI and machine learning.

AWS is a cloud computing platform.

AWS provides services like EC2, S3 and Lambda.
"""
```

### Step 3: Initialize Embedding Model

```python
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)
```

**Explanation:**

We use an embedding model to convert sentences into numerical vectors.

SemanticChunker uses these embeddings to calculate semantic differences between consecutive groups of sentences.

### Step 4: Create Semantic Chunker

```python
text_splitter = SemanticChunker(
    embeddings,
    breakpoint_threshold_type="percentile",
    breakpoint_threshold_amount=50
)
```

### Step 5: Split Text into Semantic Chunks

```python
chunks = text_splitter.split_text(text)
```

### Step 6: Print Individual Chunks

```python
for i, chunk in enumerate(chunks):

    print(f"\nChunk {i+1}:")
    print(chunk)
```

### Step 7: Print Total Number of Chunks

```python
print("\nTotal Number of Chunks:", len(chunks))
```

---

## 13. Understanding SemanticChunker Configuration

Unlike RecursiveCharacterTextSplitter and TokenTextSplitter, SemanticChunker generally does not use conventional `chunk_size` and `chunk_overlap` settings.

Why?

Because SemanticChunker uses embedding similarity to identify meaningful changes between consecutive sentence groups.

Let's understand its configuration.

```python
text_splitter = SemanticChunker(
    embeddings,
    breakpoint_threshold_type="percentile",
    breakpoint_threshold_amount=50
)
```

### A. breakpoint_threshold_type="percentile"

It tells SemanticChunker which statistical method to use to identify semantic changes.

`percentile` means it uses a percentile-based threshold.

In simple words:

1. It calculates semantic distances between consecutive sentence groups.
2. It determines a threshold based on the distribution of those distances.
3. It identifies distances that exceed the threshold.
4. It can create a new chunk at those breakpoints.

Other supported methods include:

- percentile
- standard_deviation
- interquartile
- gradient

### B. breakpoint_threshold_amount=50

This specifies the percentile value used for identifying breakpoints.

Here:

```python
breakpoint_threshold_amount=50
```

Means the 50th percentile.

In simple terms, semantic distances are compared against a threshold calculated from their distribution.

When a distance exceeds the threshold, SemanticChunker can create a new chunk.

**Important:** A value of 50 does not mean 50% of the sentences will become separate chunks. It determines the statistical threshold used to identify breakpoints.

---

# 14. Semantic Chunking vs Traditional Chunking

| Traditional Chunking | Semantic Chunking |
|---|---|
| Splits based on characters or tokens. | Splits based on semantic meaning. |
| Uses chunk size and overlap. | Uses embedding similarity and breakpoint thresholds. |
| May split related topics. | Attempts to keep related topics together. |
| Easier to configure. | Requires an embedding model. |
| Generally faster and simpler. | Requires additional embedding computation. |

---

# 15. Important Interview Questions

**Q1. What is chunking?**

Chunking is the process of dividing large documents into smaller meaningful pieces for efficient processing and retrieval.

**Q2. Why do we need chunking in RAG?**

To improve retrieval accuracy, reduce token usage, generate meaningful embeddings and provide relevant context to the LLM.

**Q3. What is chunk size?**

Chunk size determines how much text is included in an individual chunk.

**Q4. What is chunk overlap?**

Chunk overlap is the repeated portion of text shared between consecutive chunks.

**Q5. What is the benefit of overlap?**

It helps preserve context and reduces the possibility of losing important information at chunk boundaries.

**Q6. Is there any fixed chunk size for RAG?**

No. Chunk size depends on document structure, retrieval requirements, embedding model and LLM context window.

**Q7. What is Semantic Chunking?**

Semantic chunking divides documents based on meaning and contextual changes rather than fixed character or token counts.

**Q8. Why does SemanticChunker require embeddings?**

Embeddings help calculate semantic differences between sentence groups and identify meaningful breakpoints.

**Q9. What is the difference between CharacterTextSplitter and RecursiveCharacterTextSplitter?**

CharacterTextSplitter uses one specified separator, whereas RecursiveCharacterTextSplitter tries multiple separators to create suitable chunks.

**Q10. Does SemanticChunker support chunk_size and chunk_overlap?**

It does not use the conventional chunk size and overlap configuration. It identifies chunk boundaries using semantic similarity and breakpoint thresholds.

---

# 16. Key Takeaways

1. Chunking divides large documents into smaller pieces.
2. Chunking is an important preprocessing step in RAG.
3. Chunk size determines how much information each chunk contains.
4. Overlap helps preserve context between consecutive chunks.
5. RecursiveCharacterTextSplitter is useful for general-purpose document splitting.
6. SemanticChunker identifies meaningful topic boundaries using embeddings.
7. There is no universal best chunk size.
8. Always evaluate chunking strategies using actual retrieval performance.

**Next Module:** Embeddings and Vector Similarity Search.
