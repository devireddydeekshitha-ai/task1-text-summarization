from sumy.parsers.plaintext import PlaintextParser
from sumy.nlp.tokenizers import Tokenizer
from sumy.summarizers.lsa import LsaSummarizer

# Read the text file
parser = PlaintextParser.from_file(
    "sample_input.txt",
    Tokenizer("english")
)

# Create summarizer
summarizer = LsaSummarizer()

print("Summary:\n")

# Print top 3 sentences
for sentence in summarizer(parser.document, 3):
    print(sentence)


    from sumy.parsers.plaintext import PlaintextParser
from sumy.nlp.tokenizers import Tokenizer
from sumy.summarizers.lsa import LsaSummarizer

# Read the text file
parser = PlaintextParser.from_file(
    "sample_input.txt",
    Tokenizer("english")
)

# Create summarizer
summarizer = LsaSummarizer()

# Generate summary
summary_sentences = summarizer(parser.document, 3)

print("Summary:\n")

# Save summary to a file
with open("summary_output.txt", "w", encoding="utf-8") as file:
    for sentence in summary_sentences:
        print(sentence)
        file.write(str(sentence) + "\n")

print("\nSummary saved to summary_output.txt")