import React, { useState } from "react";
import Upload from "./components/Upload";
import Results from "./components/Results";

export default function App() {
  const [result, setResult] = useState(null);

  return (
    <div className="p-6">
      <h1 className="text-2xl font-bold text-center mb-4">Oblivionet — PII Redaction</h1>
      <Upload setResult={setResult} />
      {result && <Results result={result} />}
    </div>
  );
}
