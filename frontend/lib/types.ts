// frontend/lib/types.ts
export type LearnRequest = {
    topic: string;
};

export type Section = {
    title: string;
    content: string;
};

export type LearnResult = {
    topic: string;
    expertise_level: string;
    additional_info: string;

    /**
     * Key = section title
     * Value = explanation text
     */
    content: Record<string, string>;

    /**
     * List of reference URLs
     */
    additional_sources: string[];

    /**
     * Key = section title (must match content keys)
     * Value = list of questions for that section
     */
    questions: Record<string, string[]>;
};
