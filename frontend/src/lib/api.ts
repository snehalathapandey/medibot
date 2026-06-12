const API_BASE = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";

export interface LoginResponse {
  token: string;
  role: string;
  name: string;
}

export interface ChatResponse {
  answer: string;
  sources: Array<{
    source_document: string;
    section_title: string;
    collection: string;
  }>;
  retrieval_type: string;
  role: string;
}

export interface CollectionInfo {
  name: string;
  accessible: boolean;
}

export interface CollectionsResponse {
  role: string;
  accessible_collections: string[];
  all_collections: CollectionInfo[];
}

export async function login(
  username: string,
  password: string
): Promise<LoginResponse> {
  const res = await fetch(`${API_BASE}/login`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ username, password }),
  });

  if (!res.ok) {
    throw new Error("Invalid credentials");
  }

  return res.json();
}

export async function chat(
  question: string,
  token: string
): Promise<ChatResponse> {
  const res = await fetch(`${API_BASE}/chat`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      Authorization: `Bearer ${token}`,
    },
    body: JSON.stringify({ question }),
  });

  if (!res.ok) {
    throw new Error("Chat request failed");
  }

  return res.json();
}

export async function getCollections(
  role: string
): Promise<CollectionsResponse> {
  const res = await fetch(`${API_BASE}/collections/${role}`);
  if (!res.ok) {
    throw new Error("Failed to fetch collections");
  }
  return res.json();
}
