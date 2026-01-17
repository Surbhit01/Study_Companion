"use client";

import { useState } from "react";
import { LearnResult } from "@/lib/types";

export default function HomePage() {
    const [topic, setTopic] = useState("");
    const [data, setData] = useState<LearnResult | null>(null);
    const [loading, setLoading] = useState(false);
    const [error, setError] = useState<string | null>(null);

    const handleSubmit = async () => {
        if (!topic.trim()) return;

        setLoading(true);
        setError(null);
        setData(null);

        try {
            const res = await fetch("http://localhost:8000/learn", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ topic }),
            });

            if (!res.ok) {
                throw new Error("Failed to fetch response");
            }

            const result: LearnResult = await res.json();
            setData(result);
        } catch (err) {
            setError("Something went wrong. Please try again.");
        } finally {
            setLoading(false);
        }
    };

    // Utility: render text with **bold** and newlines as <br />
    const renderRichText = (text: string) => {
        if (!text) return null;
        // Split by newlines (\n or \\n)
        const lines = text.split(/\n|\\n/);
        const regex = /\*\*([^*]+)\*\*/g;
        let key = 0;
        return lines.map((line, lineIdx) => {
            const result = [];
            let lastIndex = 0;
            let match;
            while ((match = regex.exec(line)) !== null) {
                if (match.index > lastIndex) {
                    result.push(<span key={key++}>{line.slice(lastIndex, match.index)}</span>);
                }
                result.push(<strong key={key++}>{match[1]}</strong>);
                lastIndex = regex.lastIndex;
            }
            if (lastIndex < line.length) {
                result.push(<span key={key++}>{line.slice(lastIndex)}</span>);
            }
            if (lineIdx < lines.length - 1) {
                result.push(<br key={key++} />);
            }
            return result;
        });
    };

    return (
        <main className="max-w-3xl mx-auto mt-12 px-4 py-8 bg-white dark:bg-background rounded-lg shadow-lg">
            <h1 className="text-4xl font-bold mb-8 text-center text-blue-700 dark:text-blue-400 tracking-tight">Study Companion</h1>

            {/* Input */}
            <div className="flex flex-col sm:flex-row items-center gap-4 mb-8 justify-center">
                <input
                    type="text"
                    placeholder="What do you want to learn?"
                    value={topic}
                    onChange={(e) => setTopic(e.target.value)}
                    className="flex-1 px-4 py-3 rounded-lg border border-gray-300 dark:border-gray-700 focus:outline-none focus:ring-2 focus:ring-blue-400 bg-gray-50 dark:bg-gray-900 text-lg transition"
                />
                <button
                    onClick={handleSubmit}
                    className="px-6 py-3 rounded-lg bg-blue-600 text-white font-semibold hover:bg-blue-700 transition disabled:opacity-50"
                    disabled={loading || !topic.trim()}
                >
                    {loading
                        ? "Loading..."
                        : error
                            ? "Retry"
                            : "Learn"}
                </button>
            </div>

            {/* States */}
            {loading && <p className="text-center text-gray-600 dark:text-gray-300 animate-pulse">Please wait while your material is being generated...</p>}
            {error && <p className="text-center text-red-600 font-medium">{error}</p>}

            {/* Response */}
            {data && (
                <div className="mt-8">
                    <h2 className="text-2xl font-bold mb-2 text-blue-700 dark:text-blue-400">{data.topic}</h2>
                    <p className="mb-2"><span className="font-semibold">Level:</span> {data.expertise_level}</p>
                    <p className="mb-4 text-gray-700 dark:text-gray-200">{data.additional_info}</p>

                    <hr className="my-6 border-gray-300 dark:border-gray-700" />

                    {/* Sections */}
                    {Object.entries(data.content).map(([section, explanation]) => (
                        <section key={section} className="mb-8">
                            <h3 className="text-xl font-semibold mb-2 text-blue-600 dark:text-blue-300">{section}</h3>
                            <p className="mb-2 text-gray-800 dark:text-gray-100">{renderRichText(explanation)}</p>

                            {data.questions[section] && data.questions[section].length > 0 && (
                                <div className="mt-2">
                                    <h4 className="font-semibold mb-1">Practice Questions</h4>
                                    <ol className="list-decimal list-inside space-y-2 pl-4">
                                        {data.questions[section].map((q, idx) => {
                                            // Remove all leading numbers and dots (e.g., '1. 2. 3. ')
                                            // const cleaned = q.replace(/^(\s*((\d+\.)+\s*)+)/, "");
                                            return (
                                                <li key={idx} className="font-medium">
                                                    {/* <span className="font-bold mr-2">{idx + 1}.</span> */}
                                                    {renderRichText(q)}
                                                </li>
                                            );
                                        })}
                                    </ol>
                                </div>
                            )}
                        </section>
                    ))}

                    {/* Sources */}
                    {data.additional_sources.length > 0 && (
                        <div className="mt-6">
                            <h3 className="text-lg font-semibold mb-2">Additional Resources</h3>
                            <ul className="list-disc list-inside space-y-1">
                                {data.additional_sources.map((url, idx) => (
                                    <li key={idx}>
                                        <a href={url} target="_blank" rel="noreferrer" className="text-blue-600 underline hover:text-blue-800 dark:text-blue-400 dark:hover:text-blue-200 transition">
                                            {url}
                                        </a>
                                    </li>
                                ))}
                            </ul>
                        </div>
                    )}
                </div>
            )}
        </main>
    );
}