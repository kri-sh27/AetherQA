import React, { useState } from 'react';
import { useRouter } from 'next/router';
import { Loader2, AlertCircle, Settings, CheckCircle } from 'lucide-react';

interface AnalysisOptions {
  depth: number;
  includeApi: boolean;
  browsers: string[];
}

interface ApiResponse {
  analysis_id: string;
  status: string;
  created_at: string;
}

export default function UrlSubmitForm() {
  const router = useRouter();
  const [url, setUrl] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [showAdvanced, setShowAdvanced] = useState(false);
  const [options, setOptions] = useState<AnalysisOptions>({
    depth: 3,
    includeApi: true,
    browsers: ['chromium', 'firefox', 'webkit']
  });

  const validateUrl = (url: string): boolean => {
    try {
      const urlObj = new URL(url);
      return urlObj.protocol === 'http:' || urlObj.protocol === 'https:';
    } catch {
      return false;
    }
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    
    if (!url.trim()) {
      setError('Please enter a URL');
      return;
    }
    
    if (!validateUrl(url)) {
      setError('Please enter a valid URL (e.g., https://example.com)');
      return;
    }
    
    setIsLoading(true);
    setError(null);
    
    try {
      const response = await fetch('http://localhost:8000/api/v1/analyze', {
        method: 'POST',
        headers: { 
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          url: url,
          options: {
            depth: options.depth,
            include_api: options.includeApi,
            browsers: options.browsers
          }
        })
      });
      
      if (!response.ok) {
        const errorData = await response.json().catch(() => ({}));
        throw new Error(errorData.detail || `Analysis failed: ${response.statusText}`);
      }
      
      const data: ApiResponse = await response.json();
      router.push(`/analysis/${data.analysis_id}`);
    } catch (err) {
      console.error('Submission error:', err);
      setError(err instanceof Error ? err.message : 'Failed to start analysis');
      setIsLoading(false);
    }
  };

  return (
    <div className="min-h-screen flex items-center justify-center p-6">
      <div className="max-w-4xl w-full">
        {/* Main Card */}
        <div className="bg-white rounded-2xl shadow-2xl overflow-hidden">
          {/* Header with gradient */}
          <div className="bg-gradient-to-r from-blue-600 to-indigo-600 px-8 py-6">
            <h1 className="text-4xl font-bold text-white mb-2 text-center">AetherQA</h1>
            <p className="text-blue-100 text-center text-lg">
              Autonomous AI-powered QA agent - submit a URL and get a complete test suite in minutes
            </p>
          </div>
          
          {/* Form Content */}
          <div className="p-8">
            <form onSubmit={handleSubmit} className="space-y-6">
              {/* URL Input */}
              <div>
                <label className="input-label">
                  Application URL
                </label>
                <input
                  type="text"
                  value={url}
                  onChange={(e) => setUrl(e.target.value)}
                  placeholder="https://your-app.com"
                  className="input-field"
                  disabled={isLoading}
                />
                <p className="mt-1 text-sm text-gray-500">
                  Enter the full URL including http:// or https://
                </p>
              </div>
              
              {/* Advanced Options Toggle */}
              <button
                type="button"
                onClick={() => setShowAdvanced(!showAdvanced)}
                className="flex items-center text-sm text-gray-600 hover:text-gray-900 transition-colors"
              >
                <Settings size={16} className="mr-1" />
                {showAdvanced ? 'Hide' : 'Show'} advanced options
              </button>
              
              {/* Advanced Options Panel */}
              {showAdvanced && (
                <div className="bg-gray-50 rounded-lg p-6 space-y-4 border border-gray-200">
                  <div>
                    <label className="input-label">
                      Crawl Depth
                    </label>
                    <select
                      value={options.depth}
                      onChange={(e) => setOptions({...options, depth: Number(e.target.value)})}
                      className="input-field"
                      disabled={isLoading}
                    >
                      <option value={1}>Shallow (1 level)</option>
                      <option value={2}>Medium (2 levels)</option>
                      <option value={3}>Deep (3 levels)</option>
                      <option value={5}>Comprehensive (5 levels)</option>
                    </select>
                  </div>
                  
                  <div>
                    <label className="input-label">
                      Browsers to Test
                    </label>
                    <div className="space-y-2">
                      {[
                        { id: 'chromium', label: 'Chrome/Chromium' },
                        { id: 'firefox', label: 'Firefox' },
                        { id: 'webkit', label: 'Safari' }
                      ].map(browser => (
                        <label key={browser.id} className="flex items-center cursor-pointer">
                          <input
                            type="checkbox"
                            checked={options.browsers.includes(browser.id)}
                            onChange={(e) => {
                              if (e.target.checked) {
                                setOptions({...options, browsers: [...options.browsers, browser.id]});
                              } else {
                                setOptions({...options, browsers: options.browsers.filter(b => b !== browser.id)});
                              }
                            }}
                            className="mr-3 w-4 h-4 text-blue-600 rounded border-gray-300 focus:ring-blue-500"
                            disabled={isLoading}
                          />
                          <span className="text-sm text-gray-700">{browser.label}</span>
                        </label>
                      ))}
                    </div>
                  </div>
                  
                  <div className="flex items-center">
                    <input
                      type="checkbox"
                      id="includeApi"
                      checked={options.includeApi}
                      onChange={(e) => setOptions({...options, includeApi: e.target.checked})}
                      className="mr-3 w-4 h-4 text-blue-600 rounded border-gray-300 focus:ring-blue-500"
                      disabled={isLoading}
                    />
                    <label htmlFor="includeApi" className="text-sm text-gray-700 cursor-pointer">
                      Include API endpoint testing
                    </label>
                  </div>
                </div>
              )}
              
              {/* Error Message */}
              {error && (
                <div className="error-message">
                  <AlertCircle className="text-red-500 mr-3 flex-shrink-0 mt-0.5" size={20} />
                  <div className="flex-1">
                    <p className="text-red-800 font-medium">Error</p>
                    <p className="text-red-700 text-sm">{error}</p>
                  </div>
                </div>
              )}
              
              {/* Submit Button */}
              <button
                type="submit"
                disabled={isLoading}
                className="btn-primary w-full text-lg flex items-center justify-center"
              >
                {isLoading ? (
                  <>
                    <Loader2 className="animate-spin mr-2" size={20} />
                    Starting Analysis...
                  </>
                ) : (
                  'Start AI Analysis'
                )}
              </button>
            </form>
            
            {/* Features Section */}
            <div className="mt-8 pt-6 border-t border-gray-200">
              <h3 className="text-sm font-semibold text-gray-900 mb-4">What gets analyzed:</h3>
              <div className="grid grid-cols-2 gap-3">
                {[
                  'UI structure & DOM',
                  'Form validations',
                  'Hidden/conditional elements',
                  'API endpoints & behavior',
                  'Button states & logic',
                  'Browser compatibility'
                ].map((feature, index) => (
                  <div key={index} className="flex items-center text-sm text-gray-600">
                    <CheckCircle size={16} className="text-green-500 mr-2 flex-shrink-0" />
                    <span>{feature}</span>
                  </div>
                ))}
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}