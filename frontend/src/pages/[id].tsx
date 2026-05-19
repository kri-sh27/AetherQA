import { useRouter } from 'next/router';
import { useEffect, useState } from 'react';
import { Loader2, Download, FileText, Code, AlertCircle } from 'lucide-react';
import ReactMarkdown from 'react-markdown';

interface AnalysisStatus {
  status: 'pending' | 'running' | 'completed' | 'failed';
  progress: number;
  message: string;
  error?: string;
}

export default function AnalysisPage() {
  const router = useRouter();
  const { id } = router.query;
  const [status, setStatus] = useState<AnalysisStatus | null>(null);
  const [blueprint, setBlueprint] = useState<any>(null);
  const [selectedFramework, setSelectedFramework] = useState('playwright');

  useEffect(() => {
    if (!id) return;

    const pollStatus = async () => {
      try {
        const response = await fetch(`http://localhost:8000/api/v1/analysis/${id}/status`);
        const data = await response.json();
        setStatus(data);

        if (data.status === 'completed') {
          // Fetch blueprint
          const blueprintRes = await fetch(`http://localhost:8000/api/v1/analysis/${id}/blueprint`);
          const blueprintData = await blueprintRes.json();
          setBlueprint(blueprintData);
        }
      } catch (error) {
        console.error('Failed to fetch status:', error);
      }
    };

    pollStatus();
    const interval = setInterval(pollStatus, 2000);
    return () => clearInterval(interval);
  }, [id]);

  const downloadTests = async () => {
    try {
      const response = await fetch(`http://localhost:8000/api/v1/analysis/${id}/tests/${selectedFramework}`);
      const blob = await response.blob();
      const url = window.URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = url;
      a.download = `tests-${selectedFramework}.zip`;
      document.body.appendChild(a);
      a.click();
      window.URL.revokeObjectURL(url);
      a.remove();
    } catch (error) {
      console.error('Failed to download tests:', error);
    }
  };

  if (!status) {
    return (
      <div className="flex items-center justify-center min-h-screen">
        <Loader2 className="animate-spin text-blue-600" size={40} />
      </div>
    );
  }

  if (status.status === 'failed') {
    return (
      <div className="max-w-4xl mx-auto p-6">
        <div className="bg-red-50 border border-red-200 rounded-lg p-6">
          <div className="flex items-center mb-4">
            <AlertCircle className="text-red-500 mr-2" size={24} />
            <h2 className="text-xl font-semibold text-red-700">Analysis Failed</h2>
          </div>
          <p className="text-red-600">{status.error || 'An unknown error occurred'}</p>
          <button
            onClick={() => router.push('/')}
            className="mt-4 btn-primary"
          >
            Try Again
          </button>
        </div>
      </div>
    );
  }

  return (
    <div className="max-w-6xl mx-auto p-6">
      <div className="mb-8">
        <h1 className="text-2xl font-bold mb-2">AI Analysis in Progress</h1>
        <p className="text-gray-600">Analyzing application and generating test suite...</p>
      </div>

      {/* Progress Bar */}
      <div className="bg-white rounded-lg shadow-md p-6 mb-6">
        <div className="flex justify-between mb-2">
          <span className="text-sm font-medium text-gray-700">{status.message}</span>
          <span className="text-sm text-gray-500">{status.progress}%</span>
        </div>
        <div className="w-full bg-gray-200 rounded-full h-2">
          <div
            className="bg-blue-600 h-2 rounded-full transition-all duration-500"
            style={{ width: `${status.progress}%` }}
          />
        </div>
      </div>

      {blueprint && (
        <>
          {/* Test Blueprint */}
          <div className="bg-white rounded-lg shadow-md p-6 mb-6">
            <div className="flex items-center justify-between mb-4">
              <div className="flex items-center">
                <FileText className="text-blue-600 mr-2" size={24} />
                <h2 className="text-xl font-semibold">Test Blueprint</h2>
              </div>
              <div className="flex space-x-2">
                <select
                  value={selectedFramework}
                  onChange={(e) => setSelectedFramework(e.target.value)}
                  className="input-field w-auto"
                >
                  <option value="playwright">Playwright</option>
                  <option value="selenium">Selenium</option>
                  <option value="api">API Tests</option>
                </select>
                <button onClick={downloadTests} className="btn-primary flex items-center">
                  <Download size={16} className="mr-2" />
                  Download Tests
                </button>
              </div>
            </div>

            <div className="prose max-w-none">
              <h3>Analysis Summary</h3>
              <p><strong>Domain:</strong> {blueprint.metadata?.domain || 'Unknown'}</p>
              <p><strong>Total Scenarios:</strong> {blueprint.metadata?.total_scenarios || 0}</p>
              
              <h3>Test Scenarios</h3>
              <div className="space-y-4">
                {blueprint.scenarios?.slice(0, 5).map((scenario: any, idx: number) => (
                  <div key={idx} className="border-l-4 border-blue-500 pl-4">
                    <h4 className="font-semibold">{scenario.name}</h4>
                    <p className="text-sm text-gray-600">{scenario.description}</p>
                    <span className="inline-block mt-1 text-xs px-2 py-1 bg-gray-100 rounded">
                      Priority: {scenario.priority}
                    </span>
                  </div>
                ))}
              </div>
            </div>
          </div>

          {/* Download All Button */}
          <div className="text-center">
            <button className="btn-primary px-8 py-3 text-lg">
              <Code className="inline mr-2" size={20} />
              Generate Full Test Suite
            </button>
          </div>
        </>
      )}
    </div>
  );
}