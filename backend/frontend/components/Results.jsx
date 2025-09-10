import React from "react";

export default function Results({ result }) {
  return (
    <div className="mt-6 p-4 border rounded bg-gray-50">
      <h2 className="text-xl font-semibold mb-2">Results</h2>
      <p><strong>Original Text:</strong></p>
      <pre>{result.original_text}</pre>

      <p className="mt-2"><strong>PII Entities:</strong></p>
      <pre>{JSON.stringify(result.pii_entities, null, 2)}</pre>

      <p className="mt-2"><strong>Redacted Text:</strong></p>
      <pre>{result.redacted_text}</pre>
    </div>
  );
}
