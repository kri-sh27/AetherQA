import { useRouter } from 'next/router';
import { useEffect, useState } from 'react';
import { Loader2, Download, FileText, Code, AlertCircle, CheckCircle } from 'lucide-react';

interface AnalysisStatus {
  status: 'pending' | 'running' | 'completed' | 'failed';
  progress: number;
  message: string;
  domain?: string;
  error?: string;
}

interface TestScenario {
  id: string;
  name: string;
  description: string;
  priority: string;
  type: string;
  steps: any[];
}

interface TestBlueprint {
  metadata: {
    analysis_id: string;
    url: string;
    domain: string;
    generated_at: string;
    total_scenarios: number;
  };
  scenarios: TestScenario[];
  summary: {
    by_priority: Record<string, number>;
    recommended_frameworks: string[];
  };
}

export default function AnalysisPage() {
  const router = useRouter();
  const { id } = router.query;
  const [status, setStatus] = useState<AnalysisStatus | null>(null);
  const [blueprint, setBlueprint] = useState<TestBlueprint | null>(null);
  const [selectedFramework, setSelectedFramework] = useState('playwright');
  const [downloading, setDownloading] = useState(false);

  useEffect(() => {
    if (!id) return;

    const fetchStatus = async () => {
      try {
        const response = await fetch(`http://localhost:8000/api/v1/analysis/${id}/status`);
        if (response.ok) {
          const data = await response.json();
          setStatus(data);
        }
      } catch (error) {
        console.error('Failed to fetch status:', error);
      }
    };

    const fetchBlueprint = async () => {
      try {
        const response = await fetch(`http://localhost:8000/api/v1/analysis/${id}/blueprint`);
        if (response.ok) {
          const data = await response.json();
          setBlueprint(data);
        }
      } catch (error) {
        console.error('Failed to fetch blueprint:', error);
      }
    };

    fetchStatus();
    fetchBlueprint();

    // Poll for status updates every 2 seconds
    const interval = setInterval(fetchStatus, 2000);
    return () => clearInterval(interval);
  }, [id]);

  const downloadTests = async () => {
    setDownloading(true);
    try {
      const response = await fetch(`http://localhost:8000/api/v1/analysis/${id}/tests/${selectedFramework}`);
      const data = await response.json();
      
      // Create download link
      const blob = new Blob([data.code], { type: 'text/plain' });
      const url = URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = url;
      a.download = `test-${selectedFramework}.${selectedFramework === 'selenium' ? 'py' : 'spec.ts'}`;
      document.body.appendChild(a);
      a.click();
      document.body.removeChild(a);
      URL.revokeObjectURL(url);
    } catch (error) {
      console.error('Failed to download tests:', error);
      alert('Failed to download tests. Please try again.');
    } finally {
      setDownloading(false);
    }
  };

  const getPriorityColor = (priority: string) => {
    switch (priority) {
      case 'critical': return 'text-red-600 bg-red-50';
      case 'high': return 'text-orange-600 bg-orange-50';
      case 'medium': return 'text-yellow-600 bg-yellow-50';
      default: return 'text-gray-600 bg-gray-50';
    }
  };

  if (!status) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="text-center">
          <Loader2 className="animate-spin text-blue-600 mx-auto mb-4" size={48} />
          <p className="text-gray-600">Loading analysis...</p>
        </div>
      </div>
    );
  }

  if (status.status === 'failed') {
    return (
      <div className="min-h-screen flex items-center justify-center p-6">
        <div className="max-w-md w-full bg-white rounded-lg shadow-xl p-8">
          <div className="flex items-center mb-4">
            <AlertCircle className="text-red-500 mr-3" size={32} />
            <h2 className="text-2xl font-bold text-red-700">Analysis Failed</h2>
          </div>
          <p className="text-gray-700 mb-6">{status.error || 'An unknown error occurred'}</p>
          <button
            onClick={() => router.push('/')}
            className="w-full bg-blue-600 text-white py-2 rounded-lg hover:bg-blue-700"
          >
            Try Again
          </button>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gray-50 py-8">
      <div className="max-w-6xl mx-auto px-4">
        {/* Header */}
        <div className="bg-white rounded-lg shadow-md p-6 mb-6">
          <h1 className="text-2xl font-bold text-gray-900 mb-2">AI Analysis in Progress</h1>
          <p className="text-gray-600">
            Analyzing <span className="font-mono text-sm">{blueprint?.metadata?.url || '...'}</span>
          </p>
        </div>

        {/* Progress Section */}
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
          {status.domain && (
            <div className="mt-4 text-sm text-gray-600">
              Detected domain: <span className="font-semibold">{status.domain}</span>
            </div>
          )}
        </div>

        {/* Test Blueprint Section */}
        {blueprint && (
          <div className="bg-white rounded-lg shadow-md p-6">
            <div className="flex justify-between items-center mb-6">
              <div className="flex items-center">
                <FileText className="text-blue-600 mr-2" size={24} />
                <h2 className="text-xl font-semibold">Test Blueprint</h2>
              </div>
              <div className="flex space-x-3">
                <select
                  value={selectedFramework}
                  onChange={(e) => setSelectedFramework(e.target.value)}
                  className="px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500"
                >
                  <option value="playwright">Playwright</option>
                  <option value="selenium">Selenium</option>
                  <option value="api">API Tests</option>
                </select>
                <button
                  onClick={downloadTests}
                  disabled={downloading}
                  className="bg-green-600 text-white px-4 py-2 rounded-lg hover:bg-green-700 flex items-center disabled:opacity-50"
                >
                  {downloading ? (
                    <Loader2 className="animate-spin mr-2" size={16} />
                  ) : (
                    <Download size={16} className="mr-2" />
                  )}
                  Download Tests
                </button>
              </div>
            </div>

            {/* Summary Stats */}
            <div className="grid grid-cols-4 gap-4 mb-6">
              <div className="bg-blue-50 rounded-lg p-3 text-center">
                <div className="text-2xl font-bold text-blue-600">{blueprint.metadata.total_scenarios}</div>
                <div className="text-sm text-gray-600">Total Scenarios</div>
              </div>
              <div className="bg-red-50 rounded-lg p-3 text-center">
                <div className="text-2xl font-bold text-red-600">{blueprint.summary.by_priority.critical || 0}</div>
                <div className="text-sm text-gray-600">Critical</div>
              </div>
              <div className="bg-orange-50 rounded-lg p-3 text-center">
                <div className="text-2xl font-bold text-orange-600">{blueprint.summary.by_priority.high || 0}</div>
                <div className="text-sm text-gray-600">High Priority</div>
              </div>
              <div className="bg-gray-50 rounded-lg p-3 text-center">
                <div className="text-2xl font-bold text-gray-600">{blueprint.summary.recommended_frameworks.length}</div>
                <div className="text-sm text-gray-600">Frameworks</div>
              </div>
            </div>

            {/* Test Scenarios */}
            <h3 className="font-semibold text-gray-900 mb-4">Generated Test Scenarios</h3>
            <div className="space-y-3">
              {blueprint.scenarios.slice(0, 10).map((scenario) => (
                <div key={scenario.id} className="border border-gray-200 rounded-lg p-4 hover:shadow-md transition">
                  <div className="flex items-start justify-between">
                    <div className="flex-1">
                      <div className="flex items-center mb-2">
                        <span className="font-mono text-sm text-gray-500 mr-3">{scenario.id}</span>
                        <span className={`text-xs px-2 py-1 rounded-full ${getPriorityColor(scenario.priority)}`}>
                          {scenario.priority}
                        </span>
                        <span className="text-xs text-gray-500 ml-2">{scenario.type}</span>
                      </div>
                      <h4 className="font-semibold text-gray-900 mb-1">{scenario.name}</h4>
                      <p className="text-sm text-gray-600">{scenario.description}</p>
                      <div className="mt-2">
                        <div className="text-xs text-gray-500">
                          {scenario.steps.length} test step{scenario.steps.length !== 1 ? 's' : ''}
                        </div>
                      </div>
                    </div>
                    <CheckCircle className="text-green-500 flex-shrink-0" size={20} />
                  </div>
                </div>
              ))}
            </div>

            {blueprint.scenarios.length > 10 && (
              <div className="text-center mt-4 text-sm text-gray-500">
                + {blueprint.scenarios.length - 10} more scenarios
              </div>
            )}

            {/* Download Instructions */}
            <div className="mt-6 bg-gray-50 rounded-lg p-4">
              <h4 className="font-semibold text-gray-900 mb-2 flex items-center">
                <Code size={16} className="mr-2" />
                Quick Start Instructions
              </h4>
              <div className="space-y-2 text-sm">
                <p><strong>Playwright:</strong></p>
                <code className="block bg-gray-900 text-green-400 p-2 rounded text-xs">
                  npm install -D @playwright/test &amp;&amp; npx playwright install
                </code>
                <p className="mt-2"><strong>Selenium:</strong></p>
                <code className="block bg-gray-900 text-green-400 p-2 rounded text-xs">
                  pip install selenium pytest
                </code>
              </div>
            </div>
          </div>
        )}
      </div>
    </div>
  );
}