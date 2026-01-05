import { useState } from "react";
import { analyzeDocument } from "./api";

function App() {
  const [text, setText] = useState("");
  const [result, setResult] = useState("");
  const [loading, setLoading] = useState(false);

  const handleAnalyze = async () => {
    setLoading(true);
    setResult("");

    try {
      const data = await analyzeDocument(text);
      setResult(data.result);
    } catch {
      setResult("Backend not reachable");
    }

    setLoading(false);
  };

  return (
    <div style={{ padding: "30px", fontFamily: "Arial" }}>
      <h1>Auto-Compliance Mapper</h1>

      <textarea
        value={text}
        onChange={(e) => setText(e.target.value)}
        placeholder="Paste document text here"
        style={{ width: "100%", height: "200px" }}
      />

      <br /><br />

      <button onClick={handleAnalyze} disabled={loading}>
        {loading ? "Analyzing..." : "Analyze"}
      </button>

      <pre style={{ marginTop: "20px", background: "#eee", padding: "15px" }}>
        {result}
      </pre>
    </div>
  );
}

export default App;
