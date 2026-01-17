// frontend/components/TopicInput.tsx
"use client";

import { useState } from "react";

type Props = {
    onSubmit: (topic: string) => void;
};

export default function TopicInput({ onSubmit }: Props) {
    const [topic, setTopic] = useState("");

    return (
        <div className="max-w-md mx-auto p-6 bg-white dark:bg-background rounded-lg shadow-md mt-8">
            <h2 className="text-2xl font-bold mb-4 text-center text-blue-700 dark:text-blue-400">What do you want to learn?</h2>

            <input
                type="text"
                value={topic}
                onChange={(e) => setTopic(e.target.value)}
                placeholder="e.g. Teach me about blockchain"
                className="w-full px-4 py-3 rounded-lg border border-gray-300 dark:border-gray-700 focus:outline-none focus:ring-2 focus:ring-blue-400 bg-gray-50 dark:bg-gray-900 text-lg transition mb-4"
            />

            <button
                onClick={() => onSubmit(topic)}
                disabled={!topic.trim()}
                className="w-full py-3 rounded-lg bg-blue-600 text-white font-semibold hover:bg-blue-700 transition disabled:opacity-50"
            >
                Generate
            </button>
        </div>
    );
}
