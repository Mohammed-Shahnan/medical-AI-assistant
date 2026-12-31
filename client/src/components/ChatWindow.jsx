import React, { useState } from 'react';
import { Send, Bot, User, BookOpen } from 'lucide-react';
import { askQuestionAPI } from '../services/api';

export default function ChatWindow() {
    const [messages, setMessages] = useState([
        { sender: 'bot', text: 'Hello! Upload your medical PDFs, then ask me a question.' },
    ]);
    const [input, setInput] = useState('');
    const [loading, setLoading] = useState(false);

    const handleSend = async (e) => {
        e.preventDefault();
        if (!input.trim() || loading) return;

        const userQuery = input.trim();
        setInput('');
        setMessages((prev) => [...prev, { sender: 'user', text: userQuery }]);
        setLoading(true);

        try {
            const data = await askQuestionAPI(userQuery);
            setMessages((prev) => [
                ...prev,
                { sender: 'bot', text: data.answer, citations: data.citations },
            ]);
        } catch (err) {
            setMessages((prev) => [
                ...prev,
                { sender: 'bot', text: 'Sorry, an error occurred while processing your query.' },
            ]);
        } finally {
            setLoading(false);
        }
    };

    return (
        <main className="flex-1 bg-slate-950 flex flex-col justify-between h-[calc(100vh-65px)]">
            <div className="flex-1 p-6 overflow-y-auto space-y-4">
                {messages.map((msg, index) => (
                    <div key={index}
                        className={`flex items-start gap-3 max-w-3xl ${msg.sender === 'user' ? 'ml-auto flex-row-reverse' : 'mr-auto'}`}>
                        <div className={`w-8 h-8 rounded-full flex items-center justify-center shrink-0 ${msg.sender === 'user' ? 'bg-indigo-600' : 'bg-emerald-600'}`}>
                            {msg.sender === 'user'
                                ? <User className="w-5 h-5 text-white" />
                                : <Bot className="w-5 h-5 text-white" />}
                        </div>
                        <div className={`rounded-2xl p-4 text-sm leading-relaxed ${msg.sender === 'user' ? 'bg-indigo-600 text-white' : 'bg-slate-800 text-slate-200'}`}>
                            <p className="whitespace-pre-wrap">{msg.text}</p>
                            {msg.citations?.length > 0 && (
                                <div className="mt-3 pt-3 border-t border-slate-700 text-xs text-slate-400">
                                    <span className="font-semibold flex items-center gap-1 text-emerald-400">
                                        <BookOpen className="w-3.5 h-3.5" /> Context Sources:
                                    </span>
                                    <ul className="list-disc list-inside">
                                        {msg.citations.map((c, i) => (
                                            <li key={i}>{c.source} (Page {c.page + 1})</li>
                                        ))}
                                    </ul>
                                </div>
                            )}
                        </div>
                    </div>
                ))}
                {loading && <div className="text-slate-400 text-xs italic ml-11">Searching & generating answer...</div>}
            </div>

            <form onSubmit={handleSend} className="p-4 bg-slate-900 flex gap-3">
                <input type="text" value={input} onChange={(e) => setInput(e.target.value)}
                    placeholder="Ask a question from your documents..."
                    className="flex-1 bg-slate-800 text-slate-100 text-sm rounded-xl px-4 py-3 focus:outline-none" />
                <button type="submit" disabled={loading || !input.trim()}
                    className="bg-indigo-600 disabled:bg-slate-800 text-white px-5 rounded-xl">
                    <Send className="w-4 h-4" />
                </button>
            </form>
        </main>
    );
}