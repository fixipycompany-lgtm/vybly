import React, { useState } from 'react';
import axios from 'axios';
import { Sparkles, Code, Send, Play } from 'lucide-react';

// Use environment variable for backend URL
const BACKEND_URL = process.env.REACT_APP_BACKEND_URL || 'http://localhost:8001/api';

function App() {
  const [prompt, setPrompt] = useState('');
  const [code, setCode] = useState('// Your vibe code will appear here...');
  const [loading, setLoading] = useState(false);

  const handleGenerate = async () => {
    if (!prompt) return;
    setLoading(true);
    setCode('// Generating your vibe... 🎵');
    try {
      const res = await axios.post(`${BACKEND_URL}/chat`, { 
        prompt: prompt,
        session_id: 'user-' + Date.now() 
      });
      setCode(res.data.code);
    } catch (error) {
      console.error("Error generating code:", error);
      setCode("// Error generating vibe. Please try again. \n// " + (error.response?.data?.detail || error.message));
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-slate-900 text-white flex flex-col font-sans">
      {/* Header */}
      <header className="p-6 border-b border-slate-800 flex items-center justify-between">
        <div className="flex items-center gap-2">
          <Sparkles className="w-6 h-6 text-violet-500" />
          <h1 className="text-2xl font-bold bg-gradient-to-r from-violet-400 to-fuchsia-400 bg-clip-text text-transparent">
            Vybly
          </h1>
        </div>
        <div className="text-sm text-slate-400">Student Vibe Coding</div>
      </header>

      {/* Main Content */}
      <main className="flex-1 flex p-6 gap-6 overflow-hidden">
        
        {/* Chat/Input Area */}
        <div className="w-1/3 flex flex-col gap-4">
          <div className="bg-slate-800/50 rounded-xl p-6 flex-1 border border-slate-700 backdrop-blur-sm">
            <h2 className="text-lg font-semibold mb-4 flex items-center gap-2">
                <Send className="w-4 h-4" /> Tell me what to build
            </h2>
            <div className="space-y-4">
                <p className="text-slate-400 text-sm">Describe your app idea, and I'll generate the code for you.</p>
                <textarea 
                    className="w-full h-40 bg-slate-900 border border-slate-700 rounded-lg p-4 text-sm focus:ring-2 focus:ring-violet-500 outline-none resize-none transition-all"
                    placeholder="e.g., Create a todo list that plays jazz when I complete a task..."
                    value={prompt}
                    onChange={(e) => setPrompt(e.target.value)}
                />
                <button 
                    onClick={handleGenerate}
                    disabled={loading}
                    className="w-full py-3 bg-gradient-to-r from-violet-600 to-fuchsia-600 rounded-lg font-semibold hover:opacity-90 transition-all disabled:opacity-50 flex items-center justify-center gap-2"
                >
                    {loading ? <Sparkles className="w-4 h-4 animate-spin" /> : <Sparkles className="w-4 h-4" />}
                    {loading ? 'Vibing...' : 'Generate Code'}
                </button>
                <button 
                    onClick={() => {
                        setPrompt("Make a retro neon clock");
                        setCode("// 🕰️ Retro Neon Clock Vibe\n\nfunction RetroClock() {\n  const [time, setTime] = useState(new Date());\n\n  useEffect(() => {\n    const timer = setInterval(() => setTime(new Date()), 1000);\n    return () => clearInterval(timer);\n  }, []);\n\n  return (\n    <div className='text-6xl font-mono text-neon-pink drop-shadow-lg'>\n      {time.toLocaleTimeString()}\n    </div>\n  );\n}");
                    }}
                    className="w-full py-2 bg-slate-700 rounded-lg text-xs hover:bg-slate-600 transition-all text-slate-300"
                >
                    Try Demo (No API)
                </button>
            </div>
          </div>
        </div>

        {/* Code/Preview Area */}
        <div className="w-2/3 flex flex-col bg-slate-950 rounded-xl border border-slate-800 overflow-hidden shadow-2xl">
            <div className="bg-slate-900 p-3 border-b border-slate-800 flex items-center justify-between">
                <div className="flex items-center gap-2">
                    <Code className="w-4 h-4 text-slate-400" />
                    <span className="text-sm text-slate-400 font-mono">generated_script.js</span>
                </div>
                <button className="text-xs bg-slate-800 hover:bg-slate-700 px-3 py-1.5 rounded flex items-center gap-1 transition-colors">
                    <Play className="w-3 h-3" /> Run
                </button>
            </div>
            <div className="flex-1 p-6 overflow-auto font-mono text-sm">
                <pre className="text-green-400">
                    {code}
                </pre>
            </div>
        </div>

      </main>
    </div>
  );
}

export default App;
