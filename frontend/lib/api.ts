import { LearnRequest, LearnResult } from "./types";

export async function learnTopic(
    request: LearnRequest
): Promise<LearnResult> {

    const res = await fetch("http://localhost:8000/learn", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(request),
    });

    if (!res.ok) {
        throw new Error("API request failed with status ${res.status}");
    }

    return res.json();
}

