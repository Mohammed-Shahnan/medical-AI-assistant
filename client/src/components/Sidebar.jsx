import React, { useState } from 'react';
import { Upload, FileText, CheckCircle, AlertCircle } from 'lucide-react';
import { uploadPDFsAPI } from '../services/api';

export default function Sidebar() {
    const [selectedFiles, setSelectedFiles] = useState(null);
    const [uploading, setUploading] = useState(false);
    const [statusMessage, setStatusMessage] = useState(null);

    const handleFileChange = (e) => {
        setSelectedFiles(e.target.files);
        setStatusMessage(null);
    };

    const handleUpload = async () => {
        if (!selectedFiles || selectedFiles.length === 0) return;
        setUploading(true);
        setStatusMessage(null);
        try {
            const res = await uploadPDFsAPI(selectedFiles);
            setStatusMessage({ type: 'success', text: res.message });
        } catch (err) {
            setStatusMessage({
                type: 'error',
                text: err.response?.data?.detail || 'Upload failed. Ensure backend is online.',
            });
        } finally {
            setUploading(false);
        }
    };

    return (
        <aside className="w-80 bg-slate-800 text-slate-200 p-5 flex flex-col justify-between border-r border-slate-700">
            <div>
                <h2 className="font-semibold mb-4 flex items-center gap-2">
                    <Upload className="w-5 h-5 text-indigo-400" /> Document Ingestion
                </h2>

                <div className="border-2 border-dashed border-slate-600 rounded-xl p-4 text-center">
                    <input type="file" multiple accept=".pdf" onChange={handleFileChange} className="hidden" id="pdf-input" />
                    <label htmlFor="pdf-input" className="cursor-pointer block">
                        <FileText className="w-8 h-8 mx-auto text-slate-400 mb-2" />
                        <span className="text-sm block">
                            {selectedFiles ? `${selectedFiles.length} file(s) selected` : 'Select Medical PDFs'}
                        </span>
                    </label>
                </div>

                <button
                    onClick={handleUpload}
                    disabled={!selectedFiles || uploading}
                    className="w-full mt-4 py-2.5 px-4 rounded-lg text-sm bg-indigo-600 text-white disabled:bg-slate-700 disabled:text-slate-500"
                >
                    {uploading ? 'Embedding & Indexing...' : 'Process PDFs'}
                </button>

                {statusMessage && (
                    <div className={`mt-4 p-3 rounded-lg text-xs flex gap-2 ${statusMessage.type === 'success' ? 'text-emerald-400' : 'text-rose-400'
                        }`}>
                        {statusMessage.type === 'success'
                            ? <CheckCircle className="w-4 h-4 shrink-0" />
                            : <AlertCircle className="w-4 h-4 shrink-0" />}
                        <span>{statusMessage.text}</span>
                    </div>
                )}
            </div>

            <div className="text-xs text-slate-500 border-t border-slate-700 pt-4">
                Developed By Mr.Shahnan
            </div>
        </aside>
    );
}