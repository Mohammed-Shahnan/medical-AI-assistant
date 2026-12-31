import React from 'react';
import { Activity } from 'lucide-react';

export default function Header() {
    return (
        <header className="bg-slate-900 text-white p-4 shadow-md flex items-center justify-between border-b border-slate-800">
            <div className="flex items-center space-x-3">
                <Activity className="h-7 w-7 text-emerald-400" />
                <h1 className="text-xl font-bold tracking-wide">
                    Medical AI Assistant
                </h1>
            </div>

            <span className="text-xs font-semibold px-3 py-1 bg-emerald-500/10 text-emerald-400 rounded-full border border-emerald-500/20">
                RAG Active (FastAPI + React)
            </span>
        </header>
    );
}