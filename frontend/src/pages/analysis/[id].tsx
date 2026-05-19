// import { useRouter } from 'next/router';
// import { useEffect, useState } from 'react';
// import { Loader2, Download, FileText, Code, AlertCircle, CheckCircle } from 'lucide-react';

// interface AnalysisStatus {
//   status: 'pending' | 'running' | 'completed' | 'failed';
//   progress: number;
//   message: string;
//   domain?: string;
//   error?: string;
// }

// interface TestScenario {
//   id: string;
//   name: string;
//   description: string;
//   priority: string;
//   type: string;
//   steps: any[];
// }

// interface TestBlueprint {
//   metadata: {
//     analysis_id: string;
//     url: string;
//     domain: string;
//     generated_at: string;
//     total_scenarios: number;
//   };
//   scenarios: TestScenario[];
//   summary: {
//     by_priority: Record<string, number>;
//     recommended_frameworks: string[];
//   };
// }

// export default function AnalysisPage() {
//   const router = useRouter();
//   const { id } = router.query;
//   const [status, setStatus] = useState<AnalysisStatus | null>(null);
//   const [blueprint, setBlueprint] = useState<TestBlueprint | null>(null);
//   const [selectedFramework, setSelectedFramework] = useState('playwright');
//   const [downloading, setDownloading] = useState(false);

//   useEffect(() => {
//     if (!id) return;

//     const fetchStatus = async () => {
//       try {
//         const response = await fetch(`http://localhost:8000/api/v1/analysis/${id}/status`);
//         if (response.ok) {
//           const data = await response.json();
//           setStatus(data);
//         }
//       } catch (error) {
//         console.error('Failed to fetch status:', error);
//       }
//     };

//     const fetchBlueprint = async () => {
//       try {
//         const response = await fetch(`http://localhost:8000/api/v1/analysis/${id}/blueprint`);
//         if (response.ok) {
//           const data = await response.json();
//           setBlueprint(data);
//         }
//       } catch (error) {
//         console.error('Failed to fetch blueprint:', error);
//       }
//     };

//     fetchStatus();
//     fetchBlueprint();

//     // Poll for status updates every 2 seconds
//     const interval = setInterval(fetchStatus, 2000);
//     return () => clearInterval(interval);
//   }, [id]);

//   const downloadTests = async () => {
//     setDownloading(true);
//     try {
//       const response = await fetch(`http://localhost:8000/api/v1/analysis/${id}/tests/${selectedFramework}`);
//       const data = await response.json();
      
//       // Create download link
//       const blob = new Blob([data.code], { type: 'text/plain' });
//       const url = URL.createObjectURL(blob);
//       const a = document.createElement('a');
//       a.href = url;
//       a.download = `test-${selectedFramework}.${selectedFramework === 'selenium' ? 'py' : 'spec.ts'}`;
//       document.body.appendChild(a);
//       a.click();
//       document.body.removeChild(a);
//       URL.revokeObjectURL(url);
//     } catch (error) {
//       console.error('Failed to download tests:', error);
//       alert('Failed to download tests. Please try again.');
//     } finally {
//       setDownloading(false);
//     }
//   };

//   const getPriorityColor = (priority: string) => {
//     switch (priority) {
//       case 'critical': return 'text-red-600 bg-red-50';
//       case 'high': return 'text-orange-600 bg-orange-50';
//       case 'medium': return 'text-yellow-600 bg-yellow-50';
//       default: return 'text-gray-600 bg-gray-50';
//     }
//   };

//   if (!status) {
//     return (
//       <div className="min-h-screen flex items-center justify-center">
//         <div className="text-center">
//           <Loader2 className="animate-spin text-blue-600 mx-auto mb-4" size={48} />
//           <p className="text-gray-600">Loading analysis...</p>
//         </div>
//       </div>
//     );
//   }

//   if (status.status === 'failed') {
//     return (
//       <div className="min-h-screen flex items-center justify-center p-6">
//         <div className="max-w-md w-full bg-white rounded-lg shadow-xl p-8">
//           <div className="flex items-center mb-4">
//             <AlertCircle className="text-red-500 mr-3" size={32} />
//             <h2 className="text-2xl font-bold text-red-700">Analysis Failed</h2>
//           </div>
//           <p className="text-gray-700 mb-6">{status.error || 'An unknown error occurred'}</p>
//           <button
//             onClick={() => router.push('/')}
//             className="w-full bg-blue-600 text-white py-2 rounded-lg hover:bg-blue-700"
//           >
//             Try Again
//           </button>
//         </div>
//       </div>
//     );
//   }

//   return (
//     <div className="min-h-screen bg-gray-50 py-8">
//       <div className="max-w-6xl mx-auto px-4">
//         {/* Header */}
//         <div className="bg-white rounded-lg shadow-md p-6 mb-6">
//           <h1 className="text-2xl font-bold text-gray-900 mb-2">AI Analysis in Progress</h1>
//           <p className="text-gray-600">
//             Analyzing <span className="font-mono text-sm">{blueprint?.metadata?.url || '...'}</span>
//           </p>
//         </div>

//         {/* Progress Section */}
//         <div className="bg-white rounded-lg shadow-md p-6 mb-6">
//           <div className="flex justify-between mb-2">
//             <span className="text-sm font-medium text-gray-700">{status.message}</span>
//             <span className="text-sm text-gray-500">{status.progress}%</span>
//           </div>
//           <div className="w-full bg-gray-200 rounded-full h-2">
//             <div
//               className="bg-blue-600 h-2 rounded-full transition-all duration-500"
//               style={{ width: `${status.progress}%` }}
//             />
//           </div>
//           {status.domain && (
//             <div className="mt-4 text-sm text-gray-600">
//               Detected domain: <span className="font-semibold">{status.domain}</span>
//             </div>
//           )}
//         </div>

//         {/* Test Blueprint Section */}
//         {blueprint && (
//           <div className="bg-white rounded-lg shadow-md p-6">
//             <div className="flex justify-between items-center mb-6">
//               <div className="flex items-center">
//                 <FileText className="text-blue-600 mr-2" size={24} />
//                 <h2 className="text-xl font-semibold">Test Blueprint</h2>
//               </div>
//               <div className="flex space-x-3">
//                 <select
//                   value={selectedFramework}
//                   onChange={(e) => setSelectedFramework(e.target.value)}
//                   className="px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500"
//                 >
//                   <option value="playwright">Playwright</option>
//                   <option value="selenium">Selenium</option>
//                   <option value="api">API Tests</option>
//                 </select>
//                 <button
//                   onClick={downloadTests}
//                   disabled={downloading}
//                   className="bg-green-600 text-white px-4 py-2 rounded-lg hover:bg-green-700 flex items-center disabled:opacity-50"
//                 >
//                   {downloading ? (
//                     <Loader2 className="animate-spin mr-2" size={16} />
//                   ) : (
//                     <Download size={16} className="mr-2" />
//                   )}
//                   Download Tests
//                 </button>
//               </div>
//             </div>

//             {/* Summary Stats */}
//             <div className="grid grid-cols-4 gap-4 mb-6">
//               <div className="bg-blue-50 rounded-lg p-3 text-center">
//                 <div className="text-2xl font-bold text-blue-600">{blueprint.metadata.total_scenarios}</div>
//                 <div className="text-sm text-gray-600">Total Scenarios</div>
//               </div>
//               <div className="bg-red-50 rounded-lg p-3 text-center">
//                 <div className="text-2xl font-bold text-red-600">{blueprint.summary.by_priority.critical || 0}</div>
//                 <div className="text-sm text-gray-600">Critical</div>
//               </div>
//               <div className="bg-orange-50 rounded-lg p-3 text-center">
//                 <div className="text-2xl font-bold text-orange-600">{blueprint.summary.by_priority.high || 0}</div>
//                 <div className="text-sm text-gray-600">High Priority</div>
//               </div>
//               <div className="bg-gray-50 rounded-lg p-3 text-center">
//                 <div className="text-2xl font-bold text-gray-600">{blueprint.summary.recommended_frameworks.length}</div>
//                 <div className="text-sm text-gray-600">Frameworks</div>
//               </div>
//             </div>

//             {/* Test Scenarios */}
//             <h3 className="font-semibold text-gray-900 mb-4">Generated Test Scenarios</h3>
//             <div className="space-y-3">
//               {blueprint.scenarios.slice(0, 10).map((scenario) => (
//                 <div key={scenario.id} className="border border-gray-200 rounded-lg p-4 hover:shadow-md transition">
//                   <div className="flex items-start justify-between">
//                     <div className="flex-1">
//                       <div className="flex items-center mb-2">
//                         <span className="font-mono text-sm text-gray-500 mr-3">{scenario.id}</span>
//                         <span className={`text-xs px-2 py-1 rounded-full ${getPriorityColor(scenario.priority)}`}>
//                           {scenario.priority}
//                         </span>
//                         <span className="text-xs text-gray-500 ml-2">{scenario.type}</span>
//                       </div>
//                       <h4 className="font-semibold text-gray-900 mb-1">{scenario.name}</h4>
//                       <p className="text-sm text-gray-600">{scenario.description}</p>
//                       <div className="mt-2">
//                         <div className="text-xs text-gray-500">
//                           {scenario.steps.length} test step{scenario.steps.length !== 1 ? 's' : ''}
//                         </div>
//                       </div>
//                     </div>
//                     <CheckCircle className="text-green-500 flex-shrink-0" size={20} />
//                   </div>
//                 </div>
//               ))}
//             </div>

//             {blueprint.scenarios.length > 10 && (
//               <div className="text-center mt-4 text-sm text-gray-500">
//                 + {blueprint.scenarios.length - 10} more scenarios
//               </div>
//             )}

//             {/* Download Instructions */}
//             <div className="mt-6 bg-gray-50 rounded-lg p-4">
//               <h4 className="font-semibold text-gray-900 mb-2 flex items-center">
//                 <Code size={16} className="mr-2" />
//                 Quick Start Instructions
//               </h4>
//               <div className="space-y-2 text-sm">
//                 <p><strong>Playwright:</strong></p>
//                 <code className="block bg-gray-900 text-green-400 p-2 rounded text-xs">
//                   npm install -D @playwright/test &amp;&amp; npx playwright install
//                 </code>
//                 <p className="mt-2"><strong>Selenium:</strong></p>
//                 <code className="block bg-gray-900 text-green-400 p-2 rounded text-xs">
//                   pip install selenium pytest
//                 </code>
//               </div>
//             </div>
//           </div>
//         )}
//       </div>
//     </div>
//   );
// }


// import { useRouter } from 'next/router';
// import { useEffect, useState } from 'react';
// import { 
//   Loader2, 
//   Download, 
//   FileText, 
//   Code, 
//   AlertCircle, 
//   CheckCircle,
//   Clock,
//   Globe,
//   Shield,
//   Smartphone,
//   Zap,
//   Eye,
//   ArrowLeft
// } from 'lucide-react';

// interface AnalysisStatus {
//   status: 'pending' | 'running' | 'completed' | 'failed';
//   progress: number;
//   message: string;
//   domain?: string;
//   error?: string;
//   started_at?: string;
// }

// interface TestStep {
//   action: string;
//   selector: string | null;
//   value: string | number | null;
//   timeout?: number;
// }

// interface TestScenario {
//   id: string;
//   name: string;
//   description: string;
//   priority: 'critical' | 'high' | 'medium' | 'low';
//   type: string;
//   steps?: TestStep[];
//   expected_results?: string[];
//   details?: Record<string, any>;
// }

// interface TestBlueprint {
//   metadata: {
//     analysis_id: string;
//     url: string;
//     domain: string;
//     generated_at: string;
//     total_scenarios: number;
//     pages_analyzed?: number;
//     forms_found?: number;
//     api_endpoints?: number;
//     tech_stack?: string[];
//   };
//   scenarios: TestScenario[];
//   real_data?: {
//     performance?: Record<string, any>;
//     button_analysis?: Record<string, any>;
//     security_headers?: Record<string, any>;
//     accessibility_issues?: number;
//     responsive_issues?: any[];
//   };
//   summary: {
//     by_priority: Record<string, number>;
//     recommended_frameworks: string[];
//     estimated_test_duration?: string;
//   };
// }

// export default function AnalysisPage() {
//   const router = useRouter();
//   const { id } = router.query;
//   const [status, setStatus] = useState<AnalysisStatus | null>(null);
//   const [blueprint, setBlueprint] = useState<TestBlueprint | null>(null);
//   const [selectedFramework, setSelectedFramework] = useState('playwright');
//   const [downloading, setDownloading] = useState(false);
//   const [loading, setLoading] = useState(true);
//   const [error, setError] = useState<string | null>(null);

//   useEffect(() => {
//     if (!id) return;

//     const fetchData = async () => {
//       try {
//         const [statusRes, blueprintRes] = await Promise.all([
//           fetch(`http://localhost:8000/api/v1/analysis/${id}/status`),
//           fetch(`http://localhost:8000/api/v1/analysis/${id}/blueprint`)
//         ]);
        
//         if (statusRes.ok) {
//           const statusData = await statusRes.json();
//           setStatus(statusData);
//         }
        
//         if (blueprintRes.ok) {
//           const blueprintData = await blueprintRes.json();
//           setBlueprint(blueprintData);
//         } else if (blueprintRes.status === 404) {
//           // Blueprint not ready yet, that's OK
//           console.log('Blueprint not ready yet');
//         }
//       } catch (error) {
//         console.error('Failed to fetch data:', error);
//         setError('Failed to connect to backend. Make sure the server is running.');
//       } finally {
//         setLoading(false);
//       }
//     };
    
//     fetchData();
//     const interval = setInterval(fetchData, 3000);
//     return () => clearInterval(interval);
//   }, [id]);

//   const downloadTests = async () => {
//     setDownloading(true);
//     try {
//       const response = await fetch(`http://localhost:8000/api/v1/analysis/${id}/tests/${selectedFramework}`);
      
//       if (!response.ok) {
//         throw new Error(`Failed to download: ${response.statusText}`);
//       }
      
//       const data = await response.json();
      
//       // Create download link
//       const extension = selectedFramework === 'selenium' ? 'py' : 'spec.ts';
//       const blob = new Blob([data.code], { type: 'text/plain' });
//       const url = URL.createObjectURL(blob);
//       const a = document.createElement('a');
//       a.href = url;
//       a.download = `test-${selectedFramework}.${extension}`;
//       document.body.appendChild(a);
//       a.click();
//       document.body.removeChild(a);
//       URL.revokeObjectURL(url);
//     } catch (error) {
//       console.error('Failed to download tests:', error);
//       alert('Failed to download tests. Please try again.');
//     } finally {
//       setDownloading(false);
//     }
//   };

//   const getPriorityColor = (priority: string) => {
//     switch (priority) {
//       case 'critical': return 'bg-red-100 text-red-800 border-red-200';
//       case 'high': return 'bg-orange-100 text-orange-800 border-orange-200';
//       case 'medium': return 'bg-yellow-100 text-yellow-800 border-yellow-200';
//       default: return 'bg-gray-100 text-gray-800 border-gray-200';
//     }
//   };

//   const getStatusIcon = () => {
//     if (!status) return <Loader2 className="animate-spin text-blue-600" size={48} />;
//     switch (status.status) {
//       case 'completed': return <CheckCircle className="text-green-500" size={48} />;
//       case 'failed': return <AlertCircle className="text-red-500" size={48} />;
//       default: return <Loader2 className="animate-spin text-blue-600" size={48} />;
//     }
//   };

//   if (loading) {
//     return (
//       <div className="min-h-screen flex items-center justify-center bg-gradient-to-br from-blue-50 to-indigo-100">
//         <div className="text-center">
//           <Loader2 className="animate-spin text-blue-600 mx-auto mb-4" size={48} />
//           <p className="text-gray-600">Loading analysis data...</p>
//         </div>
//       </div>
//     );
//   }

//   if (error) {
//     return (
//       <div className="min-h-screen flex items-center justify-center p-6 bg-gradient-to-br from-blue-50 to-indigo-100">
//         <div className="max-w-md w-full bg-white rounded-lg shadow-xl p-8">
//           <div className="flex items-center mb-4">
//             <AlertCircle className="text-red-500 mr-3" size={32} />
//             <h2 className="text-2xl font-bold text-red-700">Connection Error</h2>
//           </div>
//           <p className="text-gray-700 mb-6">{error}</p>
//           <button
//             onClick={() => router.push('/')}
//             className="w-full bg-blue-600 text-white py-2 rounded-lg hover:bg-blue-700 transition-colors flex items-center justify-center"
//           >
//             <ArrowLeft size={18} className="mr-2" />
//             Back to Home
//           </button>
//         </div>
//       </div>
//     );
//   }

//   if (status?.status === 'failed') {
//     return (
//       <div className="min-h-screen flex items-center justify-center p-6 bg-gradient-to-br from-blue-50 to-indigo-100">
//         <div className="max-w-md w-full bg-white rounded-lg shadow-xl p-8">
//           <div className="flex items-center mb-4">
//             <AlertCircle className="text-red-500 mr-3" size={32} />
//             <h2 className="text-2xl font-bold text-red-700">Analysis Failed</h2>
//           </div>
//           <p className="text-gray-700 mb-6">{status.error || 'An unknown error occurred'}</p>
//           <button
//             onClick={() => router.push('/')}
//             className="w-full bg-blue-600 text-white py-2 rounded-lg hover:bg-blue-700 transition-colors"
//           >
//             Try Again
//           </button>
//         </div>
//       </div>
//     );
//   }

//   return (
//     <div className="min-h-screen bg-gradient-to-br from-blue-50 via-indigo-50 to-purple-50 py-8">
//       <div className="max-w-6xl mx-auto px-4">
//         {/* Header with Back Button */}
//         <div className="mb-6">
//           <button
//             onClick={() => router.push('/')}
//             className="flex items-center text-gray-600 hover:text-gray-900 transition-colors mb-4"
//           >
//             <ArrowLeft size={18} className="mr-1" />
//             Back to Home
//           </button>
//         </div>

//         {/* Status Card */}
//         <div className="bg-white rounded-lg shadow-md p-6 mb-6">
//           <div className="flex items-center justify-between">
//             <div className="flex items-center">
//               {getStatusIcon()}
//               <div className="ml-4">
//                 <h1 className="text-2xl font-bold text-gray-900">
//                   {status?.status === 'completed' ? 'Analysis Complete!' : 'AI Analysis in Progress'}
//                 </h1>
//                 <p className="text-gray-600 mt-1">
//                   {blueprint?.metadata?.url ? (
//                     <>Analyzing <span className="font-mono text-sm">{blueprint.metadata.url}</span></>
//                   ) : (
//                     'Starting analysis...'
//                   )}
//                 </p>
//               </div>
//             </div>
//             {status?.started_at && (
//               <div className="text-right text-sm text-gray-500">
//                 <Clock size={14} className="inline mr-1" />
//                 Started: {new Date(status.started_at).toLocaleTimeString()}
//               </div>
//             )}
//           </div>
//         </div>

//         {/* Progress Section - Only show if not completed */}
//         {status?.status !== 'completed' && (
//           <div className="bg-white rounded-lg shadow-md p-6 mb-6">
//             <div className="flex justify-between mb-2">
//               <span className="text-sm font-medium text-gray-700">{status?.message || 'Initializing...'}</span>
//               <span className="text-sm text-gray-500">{status?.progress || 0}%</span>
//             </div>
//             <div className="w-full bg-gray-200 rounded-full h-2">
//               <div
//                 className="bg-gradient-to-r from-blue-600 to-indigo-600 h-2 rounded-full transition-all duration-500"
//                 style={{ width: `${status?.progress || 0}%` }}
//               />
//             </div>
//             {blueprint?.metadata?.tech_stack && blueprint.metadata.tech_stack.length > 0 && (
//               <div className="mt-4 flex items-center text-sm text-gray-600">
//                 <Zap size={14} className="mr-1" />
//                 Detected: {blueprint.metadata.tech_stack.join(', ')}
//               </div>
//             )}
//           </div>
//         )}

//         {/* Test Blueprint Section */}
//         {blueprint && status?.status === 'completed' && (
//           <div className="bg-white rounded-lg shadow-md p-6">
//             {/* Header with Actions */}
//             <div className="flex flex-wrap justify-between items-center mb-6 gap-4">
//               <div className="flex items-center">
//                 <FileText className="text-blue-600 mr-2" size={24} />
//                 <h2 className="text-xl font-semibold">Test Blueprint</h2>
//               </div>
//               <div className="flex flex-wrap gap-3">
//                 <select
//                   value={selectedFramework}
//                   onChange={(e) => setSelectedFramework(e.target.value)}
//                   className="px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent bg-white"
//                 >
//                   <option value="playwright">🎭 Playwright</option>
//                   <option value="selenium">🕷️ Selenium</option>
//                   <option value="api">🔌 API Tests</option>
//                 </select>
//                 <button
//                   onClick={downloadTests}
//                   disabled={downloading}
//                   className="bg-green-600 text-white px-4 py-2 rounded-lg hover:bg-green-700 transition-colors flex items-center disabled:opacity-50 disabled:cursor-not-allowed"
//                 >
//                   {downloading ? (
//                     <Loader2 className="animate-spin mr-2" size={16} />
//                   ) : (
//                     <Download size={16} className="mr-2" />
//                   )}
//                   Download Tests
//                 </button>
//               </div>
//             </div>

//             {/* Summary Stats */}
//             <div className="grid grid-cols-2 md:grid-cols-4 gap-4 mb-6">
//               <div className="bg-gradient-to-br from-blue-50 to-blue-100 rounded-lg p-4 text-center">
//                 <div className="text-2xl font-bold text-blue-600">{blueprint.metadata.total_scenarios}</div>
//                 <div className="text-xs text-gray-600 mt-1">Total Scenarios</div>
//               </div>
//               <div className="bg-gradient-to-br from-red-50 to-red-100 rounded-lg p-4 text-center">
//                 <div className="text-2xl font-bold text-red-600">{blueprint.summary.by_priority.critical || 0}</div>
//                 <div className="text-xs text-gray-600 mt-1">Critical</div>
//               </div>
//               <div className="bg-gradient-to-br from-orange-50 to-orange-100 rounded-lg p-4 text-center">
//                 <div className="text-2xl font-bold text-orange-600">{blueprint.summary.by_priority.high || 0}</div>
//                 <div className="text-xs text-gray-600 mt-1">High Priority</div>
//               </div>
//               <div className="bg-gradient-to-br from-purple-50 to-purple-100 rounded-lg p-4 text-center">
//                 <div className="text-2xl font-bold text-purple-600">{blueprint.metadata.forms_found || 0}</div>
//                 <div className="text-xs text-gray-600 mt-1">Forms Found</div>
//               </div>
//             </div>

//             {/* Quick Insights */}
//             {(blueprint.metadata.api_endpoints || blueprint.real_data?.accessibility_issues) && (
//               <div className="grid grid-cols-1 md:grid-cols-3 gap-3 mb-6">
//                 {blueprint.metadata.api_endpoints && blueprint.metadata.api_endpoints > 0 && (
//                   <div className="flex items-center p-3 bg-gray-50 rounded-lg">
//                     <Globe size={18} className="text-blue-500 mr-2" />
//                     <span className="text-sm">
//                       <strong>{blueprint.metadata.api_endpoints}</strong> API endpoints detected
//                     </span>
//                   </div>
//                 )}
//                 {blueprint.real_data?.security_headers && (
//                   <div className="flex items-center p-3 bg-gray-50 rounded-lg">
//                     <Shield size={18} className="text-green-500 mr-2" />
//                     <span className="text-sm">
//                       Security score: <strong>{blueprint.real_data.security_headers.score}%</strong>
//                     </span>
//                   </div>
//                 )}
//                 {blueprint.real_data?.accessibility_issues !== undefined && (
//                   <div className="flex items-center p-3 bg-gray-50 rounded-lg">
//                     <Eye size={18} className="text-purple-500 mr-2" />
//                     <span className="text-sm">
//                       Accessibility issues: <strong>{blueprint.real_data.accessibility_issues}</strong>
//                     </span>
//                   </div>
//                 )}
//               </div>
//             )}

//             {/* Test Scenarios */}
//             <h3 className="font-semibold text-gray-900 mb-4 flex items-center">
//               <Code size={18} className="mr-2" />
//               Generated Test Scenarios
//             </h3>
            
//             <div className="space-y-3">
//               {blueprint.scenarios && blueprint.scenarios.length > 0 ? (
//                 blueprint.scenarios.map((scenario, index) => (
//                   <div key={scenario.id || index} className="border border-gray-200 rounded-lg p-4 hover:shadow-md transition-all hover:border-blue-200">
//                     <div className="flex items-start justify-between">
//                       <div className="flex-1">
//                         <div className="flex items-center flex-wrap gap-2 mb-2">
//                           <span className="font-mono text-xs text-gray-500 bg-gray-100 px-2 py-1 rounded">
//                             {scenario.id || 'N/A'}
//                           </span>
//                           <span className={`text-xs px-2 py-1 rounded-full border ${getPriorityColor(scenario.priority || 'medium')}`}>
//                             {scenario.priority || 'medium'}
//                           </span>
//                           <span className="text-xs px-2 py-1 bg-gray-100 rounded-full text-gray-600">
//                             {scenario.type || 'functional'}
//                           </span>
//                         </div>
//                         <h4 className="font-semibold text-gray-900 mb-1">{scenario.name || 'Unnamed Scenario'}</h4>
//                         <p className="text-sm text-gray-600">{scenario.description || 'No description available'}</p>
                        
//                         {/* Steps section - safely handle missing steps */}
//                         <div className="mt-3">
//                           <div className="text-xs text-gray-500">
//                             {scenario.steps && Array.isArray(scenario.steps) && scenario.steps.length > 0 ? (
//                               <>
//                                 <span className="font-medium">{scenario.steps.length}</span> test step{scenario.steps.length !== 1 ? 's' : ''}
//                               </>
//                             ) : (
//                               'Test steps will be generated from analysis'
//                             )}
//                           </div>
                          
//                           {scenario.steps && Array.isArray(scenario.steps) && scenario.steps.length > 0 && (
//                             <div className="mt-2 space-y-1">
//                               {scenario.steps.slice(0, 3).map((step, stepIdx) => (
//                                 <div key={stepIdx} className="text-xs font-mono text-gray-400 flex items-center gap-2">
//                                   <span className="text-blue-600 w-20">{step.action || 'action'}</span>
//                                   <span className="truncate flex-1">
//                                     {step.selector ? step.selector.substring(0, 50) : (step.value ? String(step.value).substring(0, 40) : '')}
//                                   </span>
//                                 </div>
//                               ))}
//                               {scenario.steps.length > 3 && (
//                                 <div className="text-xs text-gray-400 mt-1">
//                                   + {scenario.steps.length - 3} more steps
//                                 </div>
//                               )}
//                             </div>
//                           )}
//                         </div>
                        
//                         {/* Expected Results */}
//                         {scenario.expected_results && scenario.expected_results.length > 0 && (
//                           <div className="mt-3">
//                             <div className="text-xs text-gray-500 font-medium">Expected Results:</div>
//                             <ul className="mt-1 space-y-1">
//                               {scenario.expected_results.slice(0, 2).map((result, idx) => (
//                                 <li key={idx} className="text-xs text-gray-500 flex items-start">
//                                   <CheckCircle size={10} className="text-green-500 mr-1 mt-0.5 flex-shrink-0" />
//                                   <span>{result}</span>
//                                 </li>
//                               ))}
//                             </ul>
//                           </div>
//                         )}
//                       </div>
//                       <CheckCircle className="text-green-500 flex-shrink-0 ml-2" size={20} />
//                     </div>
//                   </div>
//                 ))
//               ) : (
//                 <div className="text-center py-12 bg-gray-50 rounded-lg">
//                   <FileText className="mx-auto text-gray-400 mb-3" size={48} />
//                   <p className="text-gray-500 font-medium">No test scenarios generated yet</p>
//                   <p className="text-gray-400 text-sm mt-1">Analysis may still be in progress</p>
//                 </div>
//               )}
//             </div>

//             {/* Download Instructions */}
//             {blueprint.scenarios && blueprint.scenarios.length > 0 && (
//               <div className="mt-6 bg-gradient-to-r from-gray-50 to-gray-100 rounded-lg p-4 border border-gray-200">
//                 <h4 className="font-semibold text-gray-900 mb-2 flex items-center">
//                   <Smartphone size={16} className="mr-2" />
//                   Quick Start Instructions
//                 </h4>
//                 <div className="space-y-3 text-sm">
//                   <div>
//                     <p className="font-medium text-gray-700 mb-1">📦 Playwright:</p>
//                     <code className="block bg-gray-900 text-green-400 p-2 rounded text-xs overflow-x-auto">
//                       npm install -D @playwright/test &amp;&amp; npx playwright install
//                     </code>
//                   </div>
//                   <div>
//                     <p className="font-medium text-gray-700 mb-1">🐍 Selenium:</p>
//                     <code className="block bg-gray-900 text-green-400 p-2 rounded text-xs overflow-x-auto">
//                       pip install selenium pytest
//                     </code>
//                   </div>
//                   <div className="text-xs text-gray-500 mt-2">
//                     <strong>Note:</strong> Generated tests are ready to run. Some tests may need minor adjustments based on your specific application structure.
//                   </div>
//                 </div>
//               </div>
//             )}
//           </div>
//         )}

//         {/* Analysis in Progress Message */}
//         {status?.status !== 'completed' && status?.status !== 'failed' && (
//           <div className="text-center py-12">
//             <div className="bg-white rounded-lg shadow-md p-8">
//               <Loader2 className="animate-spin text-blue-600 mx-auto mb-4" size={40} />
//               <p className="text-gray-600">Analyzing your application...</p>
//               <p className="text-gray-400 text-sm mt-2">This typically takes 30-60 seconds</p>
//             </div>
//           </div>
//         )}
//       </div>
//     </div>
//   );
// }



import { useRouter } from 'next/router';
import { useEffect, useState } from 'react';
import { 
  Loader2, 
  Download, 
  FileText, 
  Code, 
  AlertCircle, 
  CheckCircle,
  Clock,
  Globe,
  Shield,
  Smartphone,
  Zap,
  Eye,
  ArrowLeft
} from 'lucide-react';

// Fixed type definitions
type AnalysisStatusType = 'pending' | 'running' | 'completed' | 'failed';

interface AnalysisStatus {
  status: AnalysisStatusType;
  progress: number;
  message: string;
  domain?: string;
  error?: string;
  started_at?: string;
}

interface TestStep {
  action: string;
  selector: string | null;
  value: string | number | null;
  timeout?: number;
}

interface TestScenario {
  id: string;
  name: string;
  description: string;
  priority: 'critical' | 'high' | 'medium' | 'low';
  type: string;
  steps?: TestStep[];
  expected_results?: string[];
  details?: Record<string, any>;
}

// interface TestBlueprint {
//   metadata: {
//     analysis_id: string;
//     url: string;
//     domain: string;
//     generated_at: string;
//     total_scenarios: number;
//     pages_analyzed?: number;
//     forms_found?: number;
//     api_endpoints?: number;
//     tech_stack?: string[];
//   };
//   scenarios: TestScenario[];
//   real_data?: {
//     performance?: Record<string, any>;
//     button_analysis?: Record<string, any>;
//     security_headers?: Record<string, any>;
//     accessibility_issues?: number;
//     responsive_issues?: any[];
//   };
//   summary: {
//     by_priority: Record<string, number>;
//     recommended_frameworks: string[];
//     estimated_test_duration?: string;
//   };
// }


interface ExploratoryCharter {
  charter_id: string;
  title: string;
  objective: string;
  duration: string;
  areas_to_explore: string[];
  test_ideas?: string[];
  questions_to_answer?: string[];
}

interface EdgeCase {
  id: string;
  name: string;
  description: string;
  severity: 'High' | 'Medium' | 'Low';
  input?: string;
  expected_behavior?: string;
}

interface NegativeTest {
  id: string;
  name: string;
  description: string;
  severity: 'Critical' | 'High' | 'Medium';
  test_inputs: (string | number)[] | string[] | any;  // Allow any type and handle in code
  expected?: string;
}

interface DesktopBrowser {
  browser: string;
  versions: string[];
  os: string[];
}

interface MobileDevice {
  device: string;
  screen: string;
  browsers: string[];
}

interface ResponsiveViewport {
  name: string;
  width: number;
  height: number;
}
interface DeviceBrowserMatrix {
  desktop_browsers: DesktopBrowser[];
  mobile_devices: MobileDevice[];
  tablet_devices?: MobileDevice[];
  responsive_viewports: ResponsiveViewport[];
  priority_test_matrix?: Array<{ priority: string; devices: string[] }>;
}

interface Risk {
  risk: string;
  likelihood: string;
  impact: string;
  mitigation: string;
  test_priority?: string;
}

interface RiskAssessment {
  critical_risks: Risk[];
  high_risks: Risk[];
  medium_risks?: Risk[];
  risk_score?: {
    overall_risk_level: string;
    recommended_action: string;
    confidence: number;
  };
}

interface DefectVector {
  vector: string;
  predicted_defect_rate: string;
  reason: string;
  test_focus: string[];
  suggested_tools?: string[];
}

interface EnhancedTesting {
  metadata?: {
    generated_at: string;
    target_url: string;
    application_type: string;
    analysis_depth: string;
  };
  functional_test_scenarios?: any[];
  exploratory_charters: ExploratoryCharter[];
  edge_case_scenarios: EdgeCase[];
  negative_testing_scenarios: NegativeTest[];
  device_browser_matrix: DeviceBrowserMatrix;
  risk_assessment: RiskAssessment;
  confusion_matrix?: any;
  high_defect_vectors: DefectVector[];
  performance_benchmarks?: any;
  security_testing_matrix?: any;
  accessibility_test_matrix?: any;
}


// Add to your TestBlueprint interface
interface TestBlueprint {
  metadata: {
    analysis_id: string;
    url: string;
    domain: string;
    generated_at: string;
    total_scenarios: number;
    pages_analyzed?: number;
    forms_found?: number;
    api_endpoints?: number;
    tech_stack?: string[];
  };
  scenarios: TestScenario[];
  enhanced_testing?: EnhancedTesting;  // Add this line
  real_data?: {
    performance?: Record<string, any>;
    button_analysis?: Record<string, any>;
    security_headers?: Record<string, any>;
    accessibility_issues?: number;
    responsive_issues?: any[];
  };
  summary: {
    by_priority: Record<string, number>;
    recommended_frameworks: string[];
    estimated_test_duration?: string;
    enhanced_stats?: {
      exploratory_charters: number;
      edge_cases: number;
      negative_tests: number;
      defect_vectors: number;
    };
  };
}

export default function AnalysisPage() {
  const router = useRouter();
  const { id } = router.query;
  const [status, setStatus] = useState<AnalysisStatus | null>(null);
  const [blueprint, setBlueprint] = useState<TestBlueprint | null>(null);
  const [selectedFramework, setSelectedFramework] = useState('playwright');
  const [downloading, setDownloading] = useState(false);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  // 👇 ADD THE HELPER FUNCTION HERE, right after the useState declarations
  const renderTestInputs = (testInputs: any) => {
    if (!testInputs) return <span className="text-xs text-gray-500">No test inputs specified</span>;
    
    // If it's a string, display it as is
    if (typeof testInputs === 'string') {
      return <code className="text-xs bg-gray-100 px-1 rounded">{testInputs}</code>;
    }
    
    // If it's an array, map through it
    if (Array.isArray(testInputs) && testInputs.length > 0) {
      return (
        <>
          {testInputs.slice(0, 3).map((input: any, idx: number) => (
            <code key={idx} className="text-xs bg-gray-100 px-1 rounded">{String(input)}</code>
          ))}
          {testInputs.length > 3 && (
            <span className="text-xs text-gray-500">+{testInputs.length - 3} more</span>
          )}
        </>
      );
    }
    
    // Fallback for any other type
    return <code className="text-xs bg-gray-100 px-1 rounded">{String(testInputs)}</code>;
  };


  useEffect(() => {
    if (!id) return;

    const fetchData = async () => {
      try {
        const [statusRes, blueprintRes] = await Promise.all([
          fetch(`http://localhost:8000/api/v1/analysis/${id}/status`),
          fetch(`http://localhost:8000/api/v1/analysis/${id}/blueprint`)
        ]);
        
        if (statusRes.ok) {
          const statusData = await statusRes.json();
          setStatus(statusData);
        }
        
        if (blueprintRes.ok) {
          const blueprintData = await blueprintRes.json();
          setBlueprint(blueprintData);
        } else if (blueprintRes.status === 404) {
          console.log('Blueprint not ready yet');
        }
      } catch (error) {
        console.error('Failed to fetch data:', error);
        setError('Failed to connect to backend. Make sure the server is running.');
      } finally {
        setLoading(false);
      }
    };
    
    fetchData();
    const interval = setInterval(fetchData, 3000);
    return () => clearInterval(interval);
  }, [id]);

  const downloadTests = async () => {
    setDownloading(true);
    try {
      const response = await fetch(`http://localhost:8000/api/v1/analysis/${id}/tests/${selectedFramework}`);
      
      if (!response.ok) {
        throw new Error(`Failed to download: ${response.statusText}`);
      }
      
      const data = await response.json();
      
      const extension = selectedFramework === 'selenium' ? 'py' : 'spec.ts';
      const blob = new Blob([data.code], { type: 'text/plain' });
      const url = URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = url;
      a.download = `test-${selectedFramework}.${extension}`;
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
      case 'critical': return 'bg-red-100 text-red-800 border-red-200';
      case 'high': return 'bg-orange-100 text-orange-800 border-orange-200';
      case 'medium': return 'bg-yellow-100 text-yellow-800 border-yellow-200';
      default: return 'bg-gray-100 text-gray-800 border-gray-200';
    }
  };

  const getStatusIcon = () => {
    if (!status) return <Loader2 className="animate-spin text-blue-600" size={48} />;
    switch (status.status) {
      case 'completed': return <CheckCircle className="text-green-500" size={48} />;
      case 'failed': return <AlertCircle className="text-red-500" size={48} />;
      case 'pending':
      case 'running':
      default:
        return <Loader2 className="animate-spin text-blue-600" size={48} />;
    }
  };

  // Fixed: Check if status is completed or failed safely
  const isCompleted = status?.status === 'completed';
  const isFailed = status?.status === 'failed';
  const isPendingOrRunning = status?.status === 'pending' || status?.status === 'running';

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center bg-gradient-to-br from-blue-50 to-indigo-100">
        <div className="text-center">
          <Loader2 className="animate-spin text-blue-600 mx-auto mb-4" size={48} />
          <p className="text-gray-600">Loading analysis data...</p>
        </div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="min-h-screen flex items-center justify-center p-6 bg-gradient-to-br from-blue-50 to-indigo-100">
        <div className="max-w-md w-full bg-white rounded-lg shadow-xl p-8">
          <div className="flex items-center mb-4">
            <AlertCircle className="text-red-500 mr-3" size={32} />
            <h2 className="text-2xl font-bold text-red-700">Connection Error</h2>
          </div>
          <p className="text-gray-700 mb-6">{error}</p>
          <button
            onClick={() => router.push('/')}
            className="w-full bg-blue-600 text-white py-2 rounded-lg hover:bg-blue-700 transition-colors flex items-center justify-center"
          >
            <ArrowLeft size={18} className="mr-2" />
            Back to Home
          </button>
        </div>
      </div>
    );
  }

  if (isFailed) {
    return (
      <div className="min-h-screen flex items-center justify-center p-6 bg-gradient-to-br from-blue-50 to-indigo-100">
        <div className="max-w-md w-full bg-white rounded-lg shadow-xl p-8">
          <div className="flex items-center mb-4">
            <AlertCircle className="text-red-500 mr-3" size={32} />
            <h2 className="text-2xl font-bold text-red-700">Analysis Failed</h2>
          </div>
          <p className="text-gray-700 mb-6">{status?.error || 'An unknown error occurred'}</p>
          <button
            onClick={() => router.push('/')}
            className="w-full bg-blue-600 text-white py-2 rounded-lg hover:bg-blue-700 transition-colors"
          >
            Try Again
          </button>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 via-indigo-50 to-purple-50 py-8">
      <div className="max-w-6xl mx-auto px-4">
        {/* Header with Back Button */}
        <div className="mb-6">
          <button
            onClick={() => router.push('/')}
            className="flex items-center text-gray-600 hover:text-gray-900 transition-colors mb-4"
          >
            <ArrowLeft size={18} className="mr-1" />
            Back to Home
          </button>
        </div>

        {/* Status Card */}
        <div className="bg-white rounded-lg shadow-md p-6 mb-6">
          <div className="flex items-center justify-between">
            <div className="flex items-center">
              {getStatusIcon()}
              <div className="ml-4">
                <h1 className="text-2xl font-bold text-gray-900">
                  {isCompleted ? 'Analysis Complete!' : 'AI Analysis in Progress'}
                </h1>
                <p className="text-gray-600 mt-1">
                  {blueprint?.metadata?.url ? (
                    <>Analyzing <span className="font-mono text-sm">{blueprint.metadata.url}</span></>
                  ) : (
                    'Starting analysis...'
                  )}
                </p>
              </div>
            </div>
            {status?.started_at && (
              <div className="text-right text-sm text-gray-500">
                <Clock size={14} className="inline mr-1" />
                Started: {new Date(status.started_at).toLocaleTimeString()}
              </div>
            )}
          </div>
        </div>

        {/* Progress Section - Only show if not completed */}
        {!isCompleted && !isFailed && (
          <div className="bg-white rounded-lg shadow-md p-6 mb-6">
            <div className="flex justify-between mb-2">
              <span className="text-sm font-medium text-gray-700">{status?.message || 'Initializing...'}</span>
              <span className="text-sm text-gray-500">{status?.progress || 0}%</span>
            </div>
            <div className="w-full bg-gray-200 rounded-full h-2">
              <div
                className="bg-gradient-to-r from-blue-600 to-indigo-600 h-2 rounded-full transition-all duration-500"
                style={{ width: `${status?.progress || 0}%` }}
              />
            </div>
            {blueprint?.metadata?.tech_stack && blueprint.metadata.tech_stack.length > 0 && (
              <div className="mt-4 flex items-center text-sm text-gray-600">
                <Zap size={14} className="mr-1" />
                Detected: {blueprint.metadata.tech_stack.join(', ')}
              </div>
            )}
          </div>
        )}

        {/* Test Blueprint Section - Only show when completed */}
        {blueprint && isCompleted && (
          <div className="bg-white rounded-lg shadow-md p-6">
            {/* Header with Actions */}
            <div className="flex flex-wrap justify-between items-center mb-6 gap-4">
              <div className="flex items-center">
                <FileText className="text-blue-600 mr-2" size={24} />
                <h2 className="text-xl font-semibold">Test Blueprint</h2>
              </div>
              <div className="flex flex-wrap gap-3">
                <select
                  value={selectedFramework}
                  onChange={(e) => setSelectedFramework(e.target.value)}
                  className="px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent bg-white"
                >
                  <option value="playwright">🎭 Playwright</option>
                  <option value="selenium">🕷️ Selenium</option>
                  <option value="api">🔌 API Tests</option>
                </select>
                <button
                  onClick={downloadTests}
                  disabled={downloading}
                  className="bg-green-600 text-white px-4 py-2 rounded-lg hover:bg-green-700 transition-colors flex items-center disabled:opacity-50 disabled:cursor-not-allowed"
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
            <div className="grid grid-cols-2 md:grid-cols-4 gap-4 mb-6">
              <div className="bg-gradient-to-br from-blue-50 to-blue-100 rounded-lg p-4 text-center">
                <div className="text-2xl font-bold text-blue-600">{blueprint.metadata.total_scenarios}</div>
                <div className="text-xs text-gray-600 mt-1">Total Scenarios</div>
              </div>
              <div className="bg-gradient-to-br from-red-50 to-red-100 rounded-lg p-4 text-center">
                <div className="text-2xl font-bold text-red-600">{blueprint.summary.by_priority.critical || 0}</div>
                <div className="text-xs text-gray-600 mt-1">Critical</div>
              </div>
              <div className="bg-gradient-to-br from-orange-50 to-orange-100 rounded-lg p-4 text-center">
                <div className="text-2xl font-bold text-orange-600">{blueprint.summary.by_priority.high || 0}</div>
                <div className="text-xs text-gray-600 mt-1">High Priority</div>
              </div>
              <div className="bg-gradient-to-br from-purple-50 to-purple-100 rounded-lg p-4 text-center">
                <div className="text-2xl font-bold text-purple-600">{blueprint.metadata.forms_found || 0}</div>
                <div className="text-xs text-gray-600 mt-1">Forms Found</div>
              </div>
            </div>

            {/* Quick Insights */}
            {(blueprint.metadata.api_endpoints || blueprint.real_data?.accessibility_issues) && (
              <div className="grid grid-cols-1 md:grid-cols-3 gap-3 mb-6">
                {blueprint.metadata.api_endpoints && blueprint.metadata.api_endpoints > 0 && (
                  <div className="flex items-center p-3 bg-gray-50 rounded-lg">
                    <Globe size={18} className="text-blue-500 mr-2" />
                    <span className="text-sm">
                      <strong>{blueprint.metadata.api_endpoints}</strong> API endpoints detected
                    </span>
                  </div>
                )}
                {blueprint.real_data?.security_headers && (
                  <div className="flex items-center p-3 bg-gray-50 rounded-lg">
                    <Shield size={18} className="text-green-500 mr-2" />
                    <span className="text-sm">
                      Security score: <strong>{blueprint.real_data.security_headers.score}%</strong>
                    </span>
                  </div>
                )}
                {blueprint.real_data?.accessibility_issues !== undefined && (
                  <div className="flex items-center p-3 bg-gray-50 rounded-lg">
                    <Eye size={18} className="text-purple-500 mr-2" />
                    <span className="text-sm">
                      Accessibility issues: <strong>{blueprint.real_data.accessibility_issues}</strong>
                    </span>
                  </div>
                )}
              </div>
            )}

            {/* Test Scenarios */}
            <h3 className="font-semibold text-gray-900 mb-4 flex items-center">
              <Code size={18} className="mr-2" />
              Generated Test Scenarios
            </h3>
            
            <div className="space-y-3">
              {blueprint.scenarios && blueprint.scenarios.length > 0 ? (
                blueprint.scenarios.map((scenario, index) => (
                  <div key={scenario.id || index} className="border border-gray-200 rounded-lg p-4 hover:shadow-md transition-all hover:border-blue-200">
                    <div className="flex items-start justify-between">
                      <div className="flex-1">
                        <div className="flex items-center flex-wrap gap-2 mb-2">
                          <span className="font-mono text-xs text-gray-500 bg-gray-100 px-2 py-1 rounded">
                            {scenario.id || 'N/A'}
                          </span>
                          <span className={`text-xs px-2 py-1 rounded-full border ${getPriorityColor(scenario.priority || 'medium')}`}>
                            {scenario.priority || 'medium'}
                          </span>
                          <span className="text-xs px-2 py-1 bg-gray-100 rounded-full text-gray-600">
                            {scenario.type || 'functional'}
                          </span>
                        </div>
                        <h4 className="font-semibold text-gray-900 mb-1">{scenario.name || 'Unnamed Scenario'}</h4>
                        <p className="text-sm text-gray-600">{scenario.description || 'No description available'}</p>
                        
                        {/* Steps section - safely handle missing steps */}
                        <div className="mt-3">
                          <div className="text-xs text-gray-500">
                            {scenario.steps && Array.isArray(scenario.steps) && scenario.steps.length > 0 ? (
                              <>
                                <span className="font-medium">{scenario.steps.length}</span> test step{scenario.steps.length !== 1 ? 's' : ''}
                              </>
                            ) : (
                              'Test steps will be generated from analysis'
                            )}
                          </div>
                          
                          {scenario.steps && Array.isArray(scenario.steps) && scenario.steps.length > 0 && (
                            <div className="mt-2 space-y-1">
                              {scenario.steps.slice(0, 3).map((step, stepIdx) => (
                                <div key={stepIdx} className="text-xs font-mono text-gray-400 flex items-center gap-2">
                                  <span className="text-blue-600 w-20">{step.action || 'action'}</span>
                                  <span className="truncate flex-1">
                                    {step.selector ? step.selector.substring(0, 50) : (step.value ? String(step.value).substring(0, 40) : '')}
                                  </span>
                                </div>
                              ))}
                              {scenario.steps.length > 3 && (
                                <div className="text-xs text-gray-400 mt-1">
                                  + {scenario.steps.length - 3} more steps
                                </div>
                              )}
                            </div>
                          )}
                        </div>
                        
                        {/* Expected Results */}
                        {scenario.expected_results && scenario.expected_results.length > 0 && (
                          <div className="mt-3">
                            <div className="text-xs text-gray-500 font-medium">Expected Results:</div>
                            <ul className="mt-1 space-y-1">
                              {scenario.expected_results.slice(0, 2).map((result, idx) => (
                                <li key={idx} className="text-xs text-gray-500 flex items-start">
                                  <CheckCircle size={10} className="text-green-500 mr-1 mt-0.5 flex-shrink-0" />
                                  <span>{result}</span>
                                </li>
                              ))}
                            </ul>
                          </div>
                        )}
                      </div>
                      <CheckCircle className="text-green-500 flex-shrink-0 ml-2" size={20} />
                    </div>
                  </div>
                ))
              ) : (
                <div className="text-center py-12 bg-gray-50 rounded-lg">
                  <FileText className="mx-auto text-gray-400 mb-3" size={48} />
                  <p className="text-gray-500 font-medium">No test scenarios generated yet</p>
                  <p className="text-gray-400 text-sm mt-1">Analysis may still be in progress</p>
                </div>
              )}
            </div>

{/* ========== NEW: ENHANCED TESTING SECTION ========== */}
{/* Add this entire block right here, before the Quick Start Instructions */}

{/* Enhanced Testing Section */}
{blueprint.enhanced_testing && (
  <div className="mt-8">
    
    {/* Exploratory Charters */}
    {blueprint.enhanced_testing.exploratory_charters && 
     blueprint.enhanced_testing.exploratory_charters.length > 0 && (
      <div className="mb-8">
        <h3 className="font-semibold text-gray-900 mb-4 flex items-center">
          <span className="text-xl mr-2">🔍</span>
          Exploratory Testing Charters
        </h3>
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          {blueprint.enhanced_testing.exploratory_charters.map((charter: ExploratoryCharter) => (
            <div key={charter.charter_id} className="border border-purple-200 rounded-lg p-4 bg-purple-50">
              <div className="flex items-start justify-between mb-2">
                <h4 className="font-semibold text-purple-900">{charter.title}</h4>
                <span className="text-xs bg-purple-200 text-purple-800 px-2 py-1 rounded">
                  {charter.duration}
                </span>
              </div>
              <p className="text-sm text-gray-700 mb-2">{charter.objective}</p>
              <div className="mt-2">
                <p className="text-xs font-semibold text-gray-600">Areas to explore:</p>
                <ul className="text-xs text-gray-600 list-disc list-inside">
                  {charter.areas_to_explore?.slice(0, 2).map((area: string, idx: number) => (
                    <li key={idx}>{area}</li>
                  ))}
                </ul>
              </div>
            </div>
          ))}
        </div>
      </div>
    )}

    {/* Edge Case Scenarios */}
{blueprint.enhanced_testing.edge_case_scenarios && 
 blueprint.enhanced_testing.edge_case_scenarios.length > 0 && (
  <div className="mb-8">
    <h3 className="font-semibold text-gray-900 mb-4 flex items-center">
      <span className="text-xl mr-2">⚠️</span>
      Edge Case Scenarios
    </h3>
    <div className="grid grid-cols-1 md:grid-cols-2 gap-3">
      {blueprint.enhanced_testing.edge_case_scenarios.slice(0, 6).map((edge: EdgeCase) => (
        <div key={edge.id} className="border border-orange-200 rounded-lg p-3 bg-orange-50">
          <div className="flex items-start justify-between">
            <span className="text-xs font-mono text-orange-600">{edge.id}</span>
            <span className={`text-xs px-2 py-0.5 rounded ${
              edge.severity === 'High' ? 'bg-red-200 text-red-800' : 'bg-yellow-200 text-yellow-800'
            }`}>
              {edge.severity}
            </span>
          </div>
          <p className="text-sm font-medium mt-1">{edge.name}</p>
          <p className="text-xs text-gray-600 mt-1">{edge.description}</p>
          {edge.input && (
            <p className="text-xs font-mono text-gray-500 mt-1">Input: {String(edge.input)}</p>
          )}
        </div>
      ))}
    </div>
  </div>
)}

   {/* Negative Testing Scenarios */}
{blueprint.enhanced_testing.negative_testing_scenarios && 
 blueprint.enhanced_testing.negative_testing_scenarios.length > 0 && (
  <div className="mb-8">
    <h3 className="font-semibold text-gray-900 mb-4 flex items-center">
      <span className="text-xl mr-2">❌</span>
      Negative Testing Scenarios
    </h3>
    <div className="space-y-3">
      {blueprint.enhanced_testing.negative_testing_scenarios.slice(0, 5).map((neg: NegativeTest) => (
        <div key={neg.id} className="border border-red-200 rounded-lg p-3 bg-red-50">
          <div className="flex items-start justify-between">
            <span className="text-xs font-mono text-red-600">{neg.id}</span>
            <span className="text-xs text-red-600">{neg.severity}</span>
          </div>
          <p className="text-sm font-medium mt-1">{neg.name}</p>
          <p className="text-xs text-gray-600 mt-1">{neg.description}</p>
          <div className="mt-2">
            <p className="text-xs font-semibold text-gray-600">Test inputs:</p>
            <div className="flex flex-wrap gap-1 mt-1">
              {/* Safety check: ensure test_inputs is an array before using .map */}
              {Array.isArray(neg.test_inputs) && neg.test_inputs.length > 0 ? (
                neg.test_inputs.slice(0, 3).map((input: string | number, idx: number) => (
                  <code key={idx} className="text-xs bg-gray-100 px-1 rounded">{String(input)}</code>
                ))
              ) : (
                <span className="text-xs text-gray-500">No test inputs specified</span>
              )}
            </div>
          </div>
        </div>
      ))}
    </div>
  </div>
)}

    {/* Device/Browser Matrix */}
    {blueprint.enhanced_testing.device_browser_matrix && (
      <div className="mb-8">
        <h3 className="font-semibold text-gray-900 mb-4 flex items-center">
          <span className="text-xl mr-2">📱</span>
          Device & Browser Compatibility Matrix
        </h3>
        <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
          <div className="border rounded-lg p-3">
            <h4 className="font-semibold text-sm mb-2">Desktop Browsers</h4>
            <ul className="text-xs text-gray-600 space-y-1">
              {blueprint.enhanced_testing.device_browser_matrix.desktop_browsers?.slice(0, 3).map((browser: DesktopBrowser, idx: number) => (
                <li key={idx}>• {browser.browser} {browser.versions?.join(', ')}</li>
              ))}
            </ul>
          </div>
          <div className="border rounded-lg p-3">
            <h4 className="font-semibold text-sm mb-2">Mobile Devices</h4>
            <ul className="text-xs text-gray-600 space-y-1">
              {blueprint.enhanced_testing.device_browser_matrix.mobile_devices?.slice(0, 4).map((device: MobileDevice, idx: number) => (
                <li key={idx}>• {device.device} ({device.screen})</li>
              ))}
            </ul>
          </div>
          <div className="border rounded-lg p-3">
            <h4 className="font-semibold text-sm mb-2">Viewports to Test</h4>
            <ul className="text-xs text-gray-600 space-y-1">
              {blueprint.enhanced_testing.device_browser_matrix.responsive_viewports?.slice(0, 4).map((vp: ResponsiveViewport, idx: number) => (
                <li key={idx}>• {vp.name}: {vp.width}x{vp.height}</li>
              ))}
            </ul>
          </div>
        </div>
      </div>
    )}

    {/* Risk Assessment */}
    {blueprint.enhanced_testing.risk_assessment && (
      <div className="mb-8">
        <h3 className="font-semibold text-gray-900 mb-4 flex items-center">
          <span className="text-xl mr-2">🎯</span>
          Risk Assessment
        </h3>
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          {blueprint.enhanced_testing.risk_assessment.critical_risks?.slice(0, 3).map((risk: Risk, idx: number) => (
            <div key={idx} className="border border-red-300 rounded-lg p-3 bg-red-50">
              <div className="flex justify-between items-start">
                <h4 className="font-semibold text-red-800">{risk.risk}</h4>
                <span className="text-xs bg-red-200 px-2 py-0.5 rounded">{risk.impact}</span>
              </div>
              <p className="text-xs text-gray-600 mt-1">Likelihood: {risk.likelihood}</p>
              <p className="text-xs text-gray-700 mt-1">Mitigation: {risk.mitigation}</p>
            </div>
          ))}
        </div>
      </div>
    )}

    {/* High Defect Vectors */}
    {blueprint.enhanced_testing.high_defect_vectors && 
     blueprint.enhanced_testing.high_defect_vectors.length > 0 && (
      <div className="mb-8">
        <h3 className="font-semibold text-gray-900 mb-4 flex items-center">
          <span className="text-xl mr-2">🐛</span>
          Predicted High-Defect Vectors
        </h3>
        <div className="space-y-3">
          {blueprint.enhanced_testing.high_defect_vectors.map((vector: DefectVector, idx: number) => (
            <div key={idx} className="border border-yellow-300 rounded-lg p-3 bg-yellow-50">
              <div className="flex justify-between items-start">
                <h4 className="font-semibold text-yellow-800">{vector.vector}</h4>
                <span className="text-xs bg-yellow-200 px-2 py-0.5 rounded">{vector.predicted_defect_rate}</span>
              </div>
              <p className="text-xs text-gray-600 mt-1">{vector.reason}</p>
              <div className="mt-2">
                <p className="text-xs font-semibold text-gray-600">Test Focus:</p>
                <ul className="text-xs text-gray-600 list-disc list-inside">
                  {vector.test_focus?.slice(0, 3).map((focus: string, f_idx: number) => (
                    <li key={f_idx}>{focus}</li>
                  ))}
                </ul>
              </div>
            </div>
          ))}
        </div>
      </div>
    )}
  </div>
)}
            {/* Download Instructions */}
            {blueprint.scenarios && blueprint.scenarios.length > 0 && (
              <div className="mt-6 bg-gradient-to-r from-gray-50 to-gray-100 rounded-lg p-4 border border-gray-200">
                <h4 className="font-semibold text-gray-900 mb-2 flex items-center">
                  <Smartphone size={16} className="mr-2" />
                  Quick Start Instructions
                </h4>
                <div className="space-y-3 text-sm">
                  <div>
                    <p className="font-medium text-gray-700 mb-1">📦 Playwright:</p>
                    <code className="block bg-gray-900 text-green-400 p-2 rounded text-xs overflow-x-auto">
                      npm install -D @playwright/test &amp;&amp; npx playwright install
                    </code>
                  </div>
                  <div>
                    <p className="font-medium text-gray-700 mb-1">🐍 Selenium:</p>
                    <code className="block bg-gray-900 text-green-400 p-2 rounded text-xs overflow-x-auto">
                      pip install selenium pytest
                    </code>
                  </div>
                  <div className="text-xs text-gray-500 mt-2">
                    <strong>Note:</strong> Generated tests are ready to run. Some tests may need minor adjustments based on your specific application structure.
                  </div>
                </div>
              </div>
            )}
          </div>
        )}

        {/* Analysis in Progress Message */}
        {isPendingOrRunning && (
          <div className="text-center py-12">
            <div className="bg-white rounded-lg shadow-md p-8">
              <Loader2 className="animate-spin text-blue-600 mx-auto mb-4" size={40} />
              <p className="text-gray-600">Analyzing your application...</p>
              <p className="text-gray-400 text-sm mt-2">This typically takes 30-60 seconds</p>
            </div>
          </div>
        )}
      </div>
    </div>
  );
}