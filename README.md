## LLM Summarization Techniques with Gemini

This project demonstrates four different text summarization techniques implemented using Google Gemini LLM. It provides a comparison between abstractive, extractive, map-reduce, and chain-of-density summarization approaches on the same document.

## What it does

- Performs abstractive summarization (free-form, paraphrased summaries)
- Extracts key sentences for extractive summarization
- Uses map-reduce approach for large document processing
- Creates chain-of-density summaries (progressively refined, compact summaries)
- Provides structured outputs for easy comparison

## Features

- Abstractive Summarization: Rewrites content in new words
- Extractive Summarization: Selects most important sentences
- Map-Reduce Summarization: Chunks and combines for large documents
- Chain-of-Density Summarization: Iteratively refined compact summaries
- Structured comparison outputs
- Multiple summarization strategies in one tool

## Installation

1. Clone the repository:
   ```
   git clone https://github.com/your-username/llm-summarization-techniques.git
   cd llm-summarization-techniques
   ```

2. Create virtual environment:
   ```
   python -m venv venv
   source venv/bin/activate   # Linux/Mac
   venv\Scripts\activate      # Windows
   ```

3. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

4. Set environment variable:
   Create a `.env` file:
   ```
   GEMINI_API_KEY=your_api_key_here
   ```

## How to use

Run the project:
```
python main.py
```

This will:
- Load the document from document.txt
- Apply all 4 summarization techniques
- Print formatted results in the console

## Example Output

**Abstractive Summary:**
Social media's impact on education and society is profound and multifaceted...

**Extractive Summary:**
1. "One of the most noticeable impacts of this transformation..."
2. "This democratization of education is reducing barriers..."

**Map-Reduce Summary:**
Social media's pervasive influence on education and society is a double-edged sword...

**Chain-of-Density Summary:**
- Ultra-short: Social media profoundly impacts education...
- Expanded: Social media's widespread use revolutionizes education...
- Final concise: Social media's transformative impact on education is a double-edged sword...

## Project Structure

```
llm-summarization-techniques/
├── .env
├── config.py              # Load environment variables (Gemini API Key)
├── summarizer.py          # Core summarization functions
├── document.txt           # Sample long document (200-300 lines)
├── main.py                # Run all techniques & print results
├── requirements.txt       # Dependencies
└── README.txt             # Project documentation
```

## Techniques Explained

**Abstractive:** Rewrites document in new words, like a human summary
**Extractive:** Picks most important original sentences
**Map-Reduce:** Summarizes chunks, then merges into a final summary (great for long docs)
**Chain-of-Density:** Iteratively refines a summary into a compact version

## Dependencies

- google-generativeai
- python-dotenv

## Requirements

- Python 3.10+
- Google Gemini API key
- Internet connection
- Sample document (document.txt included)

## Notes

- Free-tier Gemini API has rate limits (requests per minute)
- If you hit "429 ResourceExhausted", try spacing requests or upgrade to paid plan
- Best tested with Gemini 1.5 Flash
- Compare different summarization strategies and see how techniques shape results

## Troubleshooting

**Rate Limiting Issues:**
- Space out API requests
- Consider upgrading to paid Gemini plan

**API Key Errors:**
- Verify your Gemini API key is correct in .env file
- Check API key permissions and quotas

## Built with

- Python
- Google Gemini API
