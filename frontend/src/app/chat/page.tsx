"use client";
import { useState, useEffect, useRef } from "react";
import { useRouter } from "next/navigation";
import { chat, getCollections, ChatResponse, CollectionsResponse } from "@/lib/api";

interface Message {
  role: "user" | "assistant";
  content: string;
  sources?: ChatResponse["sources"];
  retrieval_type?: string;
}

const ROLE_COLORS: Record<string, string> = {
  doctor: "bg-blue-100 text-blue-800",
  nurse: "bg-pink-100 text-pink-800",
  billing_executive: "bg-green-100 text-green-800",
  technician: "bg-orange-100 text-orange-800",
  admin: "bg-purple-100 text-purple-800",
};

const ROLE_LABELS: Record<string, string> = {
  doctor: "Doctor",
  nurse: "Nurse",
  billing_executive: "Billing Executive",
  technician: "Technician",
  admin: "Admin",
};

const COLLECTION_COLORS: Record<string, string> = {
  general: "bg-gray-100 text-gray-700",
  clinical: "bg-blue-100 text-blue-700",
  nursing: "bg-pink-100 text-pink-700",
  billing: "bg-green-100 text-green-700",
  equipment: "bg-orange-100 text-orange-700",
};

export default function ChatPage() {
  const router = useRouter();
  const [messages, setMessages] = useState<Message[]>([]);
  const [input, setInput] = useState("");
  const [loading, setLoading] = useState(false);
  const [role, setRole] = useState("");
  const [name, setName] = useState("");
  const [token, setToken] = useState("");
  const [collections, setCollections] = useState<CollectionsResponse | null>(null);
  const messagesEndRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    const savedToken = localStorage.getItem("medibot_token");
    const savedRole = localStorage.getItem("medibot_role");
    const savedName = localStorage.getItem("medibot_name");

    if (!savedToken) {
      router.push("/login");
      return;
    }

    setToken(savedToken);
    setRole(savedRole || "");
    setName(savedName || "");

    getCollections(savedRole || "").then(setCollections).catch(console.error);

    setMessages([
      {
        role: "assistant",
        content: `Hello ${savedName}! I'm MediBot, your healthcare assistant. How can I help you today?\n\nYou have access to the ${savedRole?.replace("_", " ")} collection. Ask me anything about the documents available to you.`,
      },
    ]);
  }, [router]);

  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages]);

  const handleSend = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!input.trim() || loading) return;

    const userMessage = input.trim();
    setInput("");
    setMessages((prev) => [...prev, { role: "user", content: userMessage }]);
    setLoading(true);

    try {
      const response = await chat(userMessage, token);
      setMessages((prev) => [
        ...prev,
        {
          role: "assistant",
          content: response.answer,
          sources: response.sources,
          retrieval_type: response.retrieval_type,
        },
      ]);
    } catch {
      setMessages((prev) => [
        ...prev,
        {
          role: "assistant",
          content: "I apologize, but I encountered an error processing your request. Please try again.",
        },
      ]);
    } finally {
      setLoading(false);
    }
  };

  const handleLogout = () => {
    localStorage.removeItem("medibot_token");
    localStorage.removeItem("medibot_role");
    localStorage.removeItem("medibot_name");
    router.push("/login");
  };

  return (
    <div className="min-h-screen bg-gray-50 flex">
      {/* Sidebar */}
      <div className="w-64 bg-white border-r border-gray-200 flex flex-col">
        <div className="p-4 border-b border-gray-200">
          <div className="flex items-center gap-3">
            <div className="w-10 h-10 bg-primary-600 rounded-xl flex items-center justify-center">
              <svg className="w-5 h-5 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M19 21V5a2 2 0 00-2-2H7a2 2 0 00-2 2v16m14 0h2m-2 0h-5m-9 0H3m2 0h5M9 7h1m-1 4h1m4-4h1m-1 4h1m-5 10v-5a1 1 0 011-1h2a1 1 0 011 1v5m-4 0h4" />
              </svg>
            </div>
            <div>
              <h1 className="font-bold text-gray-900">MediBot</h1>
              <p className="text-xs text-gray-500">Healthcare Assistant</p>
            </div>
          </div>
        </div>

        <div className="p-4 border-b border-gray-200">
          <div className="flex items-center gap-2 mb-2">
            <div className="w-8 h-8 bg-gray-200 rounded-full flex items-center justify-center text-sm font-medium text-gray-600">
              {name.charAt(0)}
            </div>
            <div>
              <p className="text-sm font-medium text-gray-900">{name}</p>
              <span className={`text-xs px-2 py-0.5 rounded-full ${ROLE_COLORS[role] || "bg-gray-100"}`}>
                {ROLE_LABELS[role] || role}
              </span>
            </div>
          </div>
        </div>

        <div className="p-4 flex-1 overflow-y-auto">
          <h3 className="text-xs font-semibold text-gray-500 uppercase tracking-wider mb-3">
            Accessible Collections
          </h3>
          <div className="space-y-2">
            {collections?.all_collections.map((col) => (
              <div
                key={col.name}
                className={`flex items-center gap-2 px-3 py-2 rounded-lg text-sm ${
                  col.accessible
                    ? `${COLLECTION_COLORS[col.name]} font-medium`
                    : "bg-gray-50 text-gray-400 line-through"
                }`}
              >
                <div
                  className={`w-2 h-2 rounded-full ${
                    col.accessible ? "bg-green-500" : "bg-gray-300"
                  }`}
                ></div>
                {col.name.charAt(0).toUpperCase() + col.name.slice(1)}
              </div>
            ))}
          </div>
        </div>

        <div className="p-4 border-t border-gray-200">
          <button
            onClick={handleLogout}
            className="w-full px-4 py-2 text-sm text-gray-600 hover:text-gray-900 hover:bg-gray-100 rounded-lg transition-colors"
          >
            Sign Out
          </button>
        </div>
      </div>

      {/* Main Chat Area */}
      <div className="flex-1 flex flex-col">
        <div className="bg-white border-b border-gray-200 px-6 py-3 flex items-center justify-between">
          <div className="flex items-center gap-3">
            <h2 className="font-semibold text-gray-800">Chat with MediBot</h2>
            <span className="text-xs text-gray-500">|</span>
            <span className={`text-xs px-2 py-1 rounded-full ${ROLE_COLORS[role]}`}>
              {ROLE_LABELS[role] || role}
            </span>
          </div>
          <div className="text-xs text-gray-500">
            RBAC enforced at vector store level
          </div>
        </div>

        <div className="flex-1 overflow-y-auto p-6 space-y-4">
          {messages.map((msg, idx) => (
            <div
              key={idx}
              className={`flex ${msg.role === "user" ? "justify-end" : "justify-start"}`}
            >
              <div
                className={`max-w-3xl rounded-2xl px-4 py-3 ${
                  msg.role === "user"
                    ? "bg-primary-600 text-white"
                    : "bg-white border border-gray-200 text-gray-800"
                }`}
              >
                {msg.role === "assistant" && msg.retrieval_type && (
                  <div className="mb-2">
                    <span
                      className={`text-xs px-2 py-0.5 rounded-full ${
                        msg.retrieval_type === "sql_rag"
                          ? "bg-purple-100 text-purple-700"
                          : "bg-blue-100 text-blue-700"
                      }`}
                    >
                      {msg.retrieval_type === "sql_rag" ? "SQL RAG" : "Hybrid RAG"}
                    </span>
                  </div>
                )}

                <div className="whitespace-pre-wrap text-sm leading-relaxed">
                  {msg.content}
                </div>

                {msg.sources && msg.sources.length > 0 && (
                  <div className="mt-3 pt-3 border-t border-gray-200">
                    <p className="text-xs font-semibold text-gray-500 mb-2">Sources:</p>
                    <div className="flex flex-wrap gap-2">
                      {msg.sources.map((src, sIdx) => (
                        <span
                          key={sIdx}
                          className={`text-xs px-2 py-1 rounded-lg ${COLLECTION_COLORS[src.collection] || "bg-gray-100"}`}
                        >
                          {src.source_document} - {src.section_title}
                        </span>
                      ))}
                    </div>
                  </div>
                )}
              </div>
            </div>
          ))}

          {loading && (
            <div className="flex justify-start">
              <div className="bg-white border border-gray-200 rounded-2xl px-4 py-3">
                <div className="flex items-center gap-2">
                  <div className="animate-spin rounded-full h-4 w-4 border-b-2 border-primary-600"></div>
                  <span className="text-sm text-gray-500">Thinking...</span>
                </div>
              </div>
            </div>
          )}

          <div ref={messagesEndRef} />
        </div>

        <div className="bg-white border-t border-gray-200 p-4">
          <form onSubmit={handleSend} className="flex gap-3">
            <input
              type="text"
              value={input}
              onChange={(e) => setInput(e.target.value)}
              placeholder="Ask a question about healthcare..."
              className="flex-1 px-4 py-2.5 border border-gray-300 rounded-xl focus:ring-2 focus:ring-primary-500 focus:border-transparent text-black"
              disabled={loading}
            />
            <button
              type="submit"
              disabled={loading || !input.trim()}
              className="px-6 py-2.5 bg-primary-600 text-white rounded-xl font-medium hover:bg-primary-700 disabled:opacity-50 transition-colors"
            >
              Send
            </button>
          </form>
        </div>
      </div>
    </div>
  );
}
