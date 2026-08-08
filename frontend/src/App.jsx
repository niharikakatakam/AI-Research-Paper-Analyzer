import { useState } from "react";
import "./App.css";

function App() {
  const [file, setFile] = useState(null);
  const [summary, setSummary] = useState("");
  const [question, setQuestion] = useState("");
  const [answer, setAnswer] = useState("");
  const [sources, setSources] = useState([]);
  const [loading, setLoading] = useState(false);

  const uploadAndSummarize = async () => {
    if (!file) {
      alert("Please select a PDF first.");
      return;
    }

    setLoading(true);
    setSummary("");

    const formData = new FormData();
    formData.append("file", file);

    try {
      const response = await fetch(
        "http://127.0.0.1:8000/summarize",
        {
          method: "POST",
          body: formData,
        }
      );

      if (!response.ok) {
        throw new Error("Failed to summarize PDF");
      }

      const data = await response.json();
      setSummary(data.summary);
    } catch (error) {
      setSummary("Error: Could not summarize the PDF.");
      console.error(error);
    } finally {
      setLoading(false);
    }
  };

  const askQuestion = async () => {
    if (!file) {
      alert("Please select a PDF first.");
      return;
    }

    if (!question.trim()) {
      alert("Please enter a question.");
      return;
    }

    setLoading(true);
    setAnswer("");
    setSources([]);

    const formData = new FormData();
    formData.append("file", file);

    try {
      const response = await fetch(
        `http://127.0.0.1:8000/ask?question=${encodeURIComponent(question)}`,
        {
          method: "POST",
          body: formData,
        }
      );

      if (!response.ok) {
        throw new Error("Failed to answer question");
      }

      const data = await response.json();

      setAnswer(data.answer);
      setSources(data.sources || []);
    } catch (error) {
      setAnswer("Error: Could not get an answer.");
      console.error(error);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="app">
  
      <header className="header">
        <h1>📄 AI Research Paper Analyzer</h1>
        <p>
          Upload a PDF, summarize it, and ask questions using AI.
        </p>
      </header>

      <main>
      <section className="card">
        <div className="upload-area">
          <h2>Upload Research Paper</h2>

          <input
            type="file"
            accept=".pdf"
            onChange={(e) => setFile(e.target.files[0])}
          />

          {file && (
            <p className="filename">
              Selected: <strong>{file.name}</strong>
            </p>
          )}

          <button onClick={uploadAndSummarize} disabled={loading}>
            {loading ? "Processing..." : "✨ Summarize PDF"}
          </button>
        </div>
        </section>

        {summary && (
          <section className="card">
            <h2>📝 Summary</h2>
            <div className="result">{summary}</div>
          </section>
        )}

        <section className="card">
          <h2>💬 Ask Questions</h2>

          <input
            className="question-input"
            type="text"
            placeholder="Ask something about the PDF..."
            value={question}
            onChange={(e) => setQuestion(e.target.value)}
            onKeyDown={(e) => {
              if (e.key === "Enter") {
                askQuestion();
              }
            }}
          />

          <button onClick={askQuestion} disabled={loading}>
            {loading ? "Thinking..." : "Ask Question"}
          </button>
        </section>

        {answer && (
          <section className="card">
            <h2>🤖 Answer</h2>

            <div className="result">{answer}</div>

            {sources.length > 0 && (
              <>
                <h3>📚 Sources</h3>

                <div className="sources">
                  {sources.map((source, index) => (
                    <div className="source" key={index}>
                      {source}
                    </div>
                  ))}
                </div>
              </>
            )}
          </section>
        )}
      </main>
    </div>
  );
}

export default App;