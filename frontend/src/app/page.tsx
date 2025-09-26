"use client";

import { useState } from "react";

type Keyword = {
  id: number;
  text: string;
  volume?: number;
  cpc?: number;
  difficulty?: number;
  intent?: string;
};

export default function Home() {
  const [seedKeyword, setSeedKeyword] = useState("");
  const [keywords, setKeywords] = useState<Keyword[]>([]);
  const [loading, setLoading] = useState(false);

  const handleSearch = async () => {
    if (!seedKeyword) return;
    setLoading(true);
    // Mock API call
    setTimeout(() => {
      const mockKeywords: Keyword[] = [
        { id: 1, text: `${seedKeyword} tutorial`, volume: 1200, cpc: 1.2, difficulty: 0.3, intent: "informational" },
        { id: 2, text: `${seedKeyword} examples`, volume: 800, cpc: 0.8, difficulty: 0.2, intent: "informational" },
        { id: 3, text: `best ${seedKeyword} tools`, volume: 1500, cpc: 2.5, difficulty: 0.6, intent: "commercial" },
      ];
      setKeywords(mockKeywords);
      setLoading(false);
    }, 1000);
  };

  return (
    <main className="p-8">
      <h1 className="text-2xl font-bold mb-4">Niche & Keyword Research</h1>
      <div className="flex gap-4 mb-4">
        <input
          type="text"
          value={seedKeyword}
          onChange={(e) => setSeedKeyword(e.target.value)}
          placeholder="Enter a seed keyword"
          className="border border-gray-300 rounded-md px-4 py-2 w-full text-black"
        />
        <button
          onClick={handleSearch}
          disabled={loading}
          className="bg-blue-500 text-white px-4 py-2 rounded-md"
        >
          {loading ? "Searching..." : "Search"}
        </button>
      </div>
      <table className="w-full border-collapse">
        <thead>
          <tr>
            <th className="border p-2">Keyword</th>
            <th className="border p-2">Volume</th>
            <th className="border p-2">CPC</th>
            <th className="border p-2">Difficulty</th>
            <th className="border p-2">Intent</th>
          </tr>
        </thead>
        <tbody>
          {keywords.map((keyword) => (
            <tr key={keyword.id}>
              <td className="border p-2">{keyword.text}</td>
              <td className="border p-2">{keyword.volume ?? "N/A"}</td>
              <td className="border p-2">{keyword.cpc ?? "N/A"}</td>
              <td className="border p-2">{keyword.difficulty ?? "N/A"}</td>
              <td className="border p-2">{keyword.intent ?? "N/A"}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </main>
  );
}