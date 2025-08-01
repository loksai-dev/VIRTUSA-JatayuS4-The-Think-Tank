import React, { useEffect, useState } from 'react';

interface ToolCard {
  id: string;
  title: string;
  description: string;
  icon: string;
  type: 'streamlit' | 'react' | 'html';
  port: number;
  url: string;
  gradient: string;
  iconGradient: string;
  status: 'active' | 'inactive';
}

const Dashboard: React.FC = () => {
  const [particles, setParticles] = useState<Array<{id: number; x: number; y: number; delay: number}>>([]);

  useEffect(() => {
    // Generate particles for background
    const newParticles = Array.from({ length: 50 }, (_, i) => ({
      id: i,
      x: Math.random() * 100,
      y: Math.random() * 100,
      delay: Math.random() * 6
    }));
    setParticles(newParticles);
  }, []);

  const tools: ToolCard[] = [
    {
      id: 'search-retrieval',
      title: 'DocuMind AI',
      description: 'Intelligent Document Search & Retrieval System with AI-powered insights and semantic analysis',
      icon: '🧠',
      type: 'streamlit',
      port: 8501,
      url: 'http://localhost:8501',
      gradient: 'from-cyan-400 via-blue-500 to-purple-600',
      iconGradient: 'from-cyan-300 to-blue-500',
      status: 'inactive'
    },
    {
      id: 'meeting-summarizer',
      title: 'AI Meeting Summarizer',
      description: 'Convert audio recordings to intelligent meeting summaries, action items, and key insights',
      icon: '🎤',
      type: 'html',
      port: 5500,
      url: '../MeetingSummarizer_OB3/meeting_summarizer.html',
      gradient: 'from-emerald-400 via-green-500 to-teal-600',
      iconGradient: 'from-emerald-300 to-green-500',
      status: 'inactive'
    },
    {
      id: 'nfr-analyzer',
      title: 'NFR Analysis Platform',
      description: 'AI-Powered Non-Functional Requirements Analysis, reporting, and performance optimization',
      icon: '📊',
      type: 'react',
      port: 3001,
      url: 'http://localhost:3001',
      gradient: 'from-purple-400 via-pink-500 to-rose-600',
      iconGradient: 'from-purple-300 to-pink-500',
      status: 'inactive'
    },
    {
      id: 'payload-generator',
      title: 'Payload Generator',
      description: 'Advanced API payload generation, testing tools, and automated workflow creation',
      icon: '⚡',
      type: 'react',
      port: 3002,
      url: 'http://localhost:3002',
      gradient: 'from-orange-400 via-red-500 to-pink-600',
      iconGradient: 'from-orange-300 to-red-500',
      status: 'inactive'
    }
  ];

  const features = [
    {
      icon: '🚀',
      title: 'AI-Powered Intelligence',
      description: 'Leverage cutting-edge AI technologies for intelligent automation, insights, and decision-making',
      gradient: 'from-blue-400 to-purple-600'
    },
    {
      icon: '🔮',
      title: 'Unified Ecosystem',
      description: 'Access all your productivity tools from a single, intuitive dashboard with seamless integration',
      gradient: 'from-emerald-400 to-cyan-600'
    },
    {
      icon: '💎',
      title: 'Document Intelligence',
      description: 'Extract insights and automate workflows from various document types with advanced NLP',
      gradient: 'from-purple-400 to-pink-600'
    }
  ];

  const quickStartSteps = [
    {
      number: 1,
      title: 'Choose Your Tool',
      description: 'Select the AI-powered tool that perfectly fits your current task and workflow',
      gradient: 'from-blue-400 to-cyan-500'
    },
    {
      number: 2,
      title: 'Launch & Execute',
      description: 'Click Launch Tool to open the application in a new tab and begin your enhanced productivity journey',
      gradient: 'from-emerald-400 to-green-500'
    },
    {
      number: 3,
      title: 'Get Results',
      description: 'Experience AI-powered insights and automation that transforms your workflow',
      gradient: 'from-purple-400 to-pink-500'
    }
  ];

  const handleLaunchTool = (tool: ToolCard) => {
    if (tool.type === 'html') {
      window.open(tool.url, '_blank');
    } else {
      window.open(tool.url, '_blank');
    }
  };

  return (
    <div className="min-h-screen relative">
      {/* Background Gradient */}
      <div className="fixed inset-0 bg-gradient-to-br from-slate-50 via-blue-50 to-indigo-100" />
      
      {/* Mesh Gradient Overlay */}
      <div className="fixed inset-0 opacity-30">
        <div className="absolute top-0 -left-4 w-72 h-72 bg-purple-300 rounded-full mix-blend-multiply filter blur-xl animate-blob"></div>
        <div className="absolute top-0 -right-4 w-72 h-72 bg-yellow-300 rounded-full mix-blend-multiply filter blur-xl animate-blob animation-delay-2000"></div>
        <div className="absolute -bottom-8 left-20 w-72 h-72 bg-pink-300 rounded-full mix-blend-multiply filter blur-xl animate-blob animation-delay-4000"></div>
      </div>

      {/* Header */}
      <header className="relative z-20 backdrop-blur-xl bg-white/80 shadow-sm border-b border-white/20">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex items-center justify-between h-20">
            {/* Logo Section */}
            <div className="flex items-center space-x-4">
              <div className="robot-logo">
                <div className="robot-head">
                  <div className="robot-antenna"></div>
                  <div className="robot-eyes">
                    <div className="robot-eye"></div>
                    <div className="robot-eye"></div>
                  </div>
                  <div className="robot-mouth"></div>
                </div>
                <div className="robot-body"></div>
                <div className="robot-arms">
                  <div className="robot-arm left"></div>
                  <div className="robot-arm right"></div>
                </div>
                <div className="robot-shadow"></div>
              </div>
              <div>
                <h1 className="text-3xl font-bold bg-gradient-to-r from-gray-900 via-blue-900 to-purple-900 bg-clip-text text-transparent">TeamFlow AI</h1>
                <p className="text-sm text-slate-600 font-medium">Intelligent Productivity Ecosystem</p>
              </div>
            </div>

            {/* Navigation */}
            <nav className="hidden md:flex items-center space-x-8">
              <a href="#dashboard" className="text-slate-700 hover:text-blue-700 transition-all duration-300 font-medium relative group">
                Dashboard
                <span className="absolute -bottom-1 left-0 w-0 h-0.5 bg-blue-600 transition-all duration-300 group-hover:w-full"></span>
              </a>
              <a href="#features" className="text-slate-700 hover:text-blue-700 transition-all duration-300 font-medium relative group">
                Features
                <span className="absolute -bottom-1 left-0 w-0 h-0.5 bg-blue-600 transition-all duration-300 group-hover:w-full"></span>
              </a>
              <a href="#docs" className="text-slate-700 hover:text-blue-700 transition-all duration-300 font-medium relative group">
                Docs
                <span className="absolute -bottom-1 left-0 w-0 h-0.5 bg-blue-600 transition-all duration-300 group-hover:w-full"></span>
              </a>
            </nav>

            {/* User Section */}
            <div className="flex items-center space-x-4">
              <button className="text-sm px-6 py-2.5 bg-gradient-to-r from-blue-600 to-blue-700 hover:from-blue-700 hover:to-blue-800 text-white font-medium transition-all duration-300 rounded-full shadow-lg hover:shadow-xl transform hover:-translate-y-0.5">
                Sign In
              </button>
              <div className="w-10 h-10 bg-gradient-to-r from-blue-600 to-purple-600 rounded-full flex items-center justify-center transition-all duration-300 shadow-lg hover:shadow-xl transform hover:scale-105">
                <span className="text-white font-medium text-sm">U</span>
              </div>
            </div>
          </div>
        </div>
      </header>

      {/* Main Content */}
      <main className="relative z-10 pt-12">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          
          {/* Hero Section */}
          <div className="text-center mb-16 animate-fadeInUp">
            <h1 className="text-7xl md:text-8xl font-black mb-6">
              <span className="bg-gradient-to-r from-blue-600 via-purple-600 to-blue-800 bg-clip-text text-transparent">
                TeamFlow
              </span>{' '}
              <span className="bg-gradient-to-r from-purple-600 via-pink-600 to-purple-800 bg-clip-text text-transparent">
                AI
              </span>
            </h1>
            
            <h2 className="text-3xl md:text-4xl font-bold text-slate-700 mb-6">
              Intelligent Productivity Ecosystem
            </h2>
            
            <p className="text-xl text-slate-600 max-w-4xl mx-auto leading-relaxed">
              Experience the future of productivity with our unified AI-powered platform. 
              Seamlessly integrate document analysis, meeting intelligence, requirement insights, 
              and workflow automation in one cutting-edge ecosystem.
            </p>
          </div>

          {/* Tools Grid */}
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-8 mb-20">
            {tools.map((tool, index) => (
              <div
                key={tool.id}
                className="group relative animate-fadeInUp hover-lift"
                style={{ animationDelay: `${index * 0.1}s` }}
              >
                <div className="relative bg-white/90 backdrop-blur-xl rounded-3xl p-8 border border-white/20 hover:border-white/40 transition-all duration-500 min-h-[320px] flex flex-col card-shine robo-glow scan-line scan-border shadow-xl hover:shadow-2xl transform hover:-translate-y-2">
                  {/* Header */}
                  <div className="flex items-start justify-between mb-6">
                    <div className={`w-16 h-16 bg-gradient-to-r ${tool.iconGradient} rounded-2xl flex items-center justify-center text-2xl transition-all duration-300 robo-icon shadow-lg group-hover:shadow-xl transform group-hover:scale-110`}>
                      {tool.icon}
                    </div>
                    <div className="px-3 py-1 bg-gradient-to-r from-green-400 to-emerald-500 text-white text-xs font-bold rounded-full shadow-md">
                      READY
                    </div>
                  </div>
                  
                  {/* Content */}
                  <h3 className="text-2xl font-bold text-slate-900 mb-3 transition-colors duration-300 robo-text">
                    {tool.title}
                  </h3>
                  
                  <p className="text-slate-600 mb-8 leading-relaxed flex-grow">
                    {tool.description}
                  </p>
                  
                  {/* Actions */}
                  <div className="flex justify-center mt-auto">
                    <button
                      onClick={() => handleLaunchTool(tool)}
                      className="w-full px-8 py-4 launch-gradient font-semibold rounded-xl transition-all duration-300 flex items-center justify-center space-x-3 robo-button transform hover:-translate-y-1 shadow-lg hover:shadow-xl"
                    >
                      <span className="text-2xl">🚀</span>
                      <span className="text-lg">Launch Tool</span>
                    </button>
                  </div>
                </div>
              </div>
            ))}
          </div>

          {/* Features Section */}
          <section id="features" className="mb-24">
            <div className="text-center mb-16">
              <h2 className="text-5xl font-black text-slate-900 mb-4">
                Platform <span className="bg-gradient-to-r from-blue-600 to-purple-600 bg-clip-text text-transparent">Features</span>
              </h2>
              <p className="text-xl text-slate-600 max-w-2xl mx-auto">
                Discover the powerful capabilities that make TeamFlow AI your ultimate productivity companion
              </p>
            </div>
            
            <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
              {features.map((feature, index) => (
                <div
                  key={index}
                  className="group relative animate-fadeInUp premium-hover"
                  style={{ animationDelay: `${index * 0.2}s` }}
                >
                  <div className="relative bg-white/90 backdrop-blur-xl rounded-3xl p-8 border border-white/20 shadow-xl hover:shadow-2xl transition-all duration-500">
                    <div className="absolute inset-0 bg-gradient-to-r from-blue-600/10 to-purple-600/10 rounded-3xl opacity-0 group-hover:opacity-100 transition-all duration-500"></div>
                    
                    <div className="relative z-10">
                      <div className={`w-20 h-20 bg-gradient-to-r ${feature.gradient} rounded-3xl flex items-center justify-center mx-auto mb-6 text-4xl shadow-lg group-hover:shadow-xl transform group-hover:scale-110 transition-all duration-500 animate-float`}>
                        {feature.icon}
                      </div>
                      <h3 className="text-2xl font-bold text-slate-900 mb-4 text-center">
                        {feature.title}
                      </h3>
                      <p className="text-slate-600 leading-relaxed text-center">
                        {feature.description}
                      </p>
                    </div>
                  </div>
                </div>
              ))}
            </div>
          </section>

          {/* Quick Start Guide */}
          <section className="mb-20">
            <div className="text-center mb-12">
              <h2 className="text-4xl font-bold mb-4">
                <span className="bg-gradient-to-r from-gray-800 to-gray-900 bg-clip-text text-transparent">Quick Start Guide</span>
              </h2>
              <p className="text-gray-700 text-lg">Get started with TeamFlow AI in just a few simple steps</p>
            </div>
            
            <div className="grid grid-cols-1 md:grid-cols-3 gap-8 max-w-5xl mx-auto">
              {quickStartSteps.map((step, index) => (
                <div
                  key={index}
                  className="relative timeline-connector animate-fadeInUp hover-lift"
                  style={{ animationDelay: `${index * 0.15}s` }}
                >
                  <div className="bg-white/70 backdrop-blur-lg rounded-2xl p-8 text-center border border-blue-200/60 shadow-sm">
                    <div className={`w-16 h-16 bg-gradient-to-r ${step.gradient} rounded-xl flex items-center justify-center mx-auto mb-6 text-white font-bold text-xl shadow-md`}>
                      {step.number}
                    </div>
                    <h3 className="text-lg font-bold text-gray-900 mb-3">
                      {step.title}
                    </h3>
                    <p className="text-gray-700 text-sm leading-relaxed">
                      {step.description}
                    </p>
                  </div>
                </div>
              ))}
            </div>
          </section>
        </div>
      </main>

      {/* Footer */}
      <footer className="relative z-10 bg-white/70 backdrop-blur-lg border-t border-blue-200/60 mt-20">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
          <div className="flex items-center justify-between">
            <p className="text-gray-600 text-sm">
              © 2025 TeamFlow AI. Engineered for the future.
            </p>
            <div className="flex items-center space-x-6">
              <a href="#" className="text-gray-600 hover:text-gray-800 transition-colors duration-300">
                Privacy
              </a>
              <a href="#" className="text-gray-600 hover:text-gray-800 transition-colors duration-300">
                Terms
              </a>
            </div>
          </div>
        </div>
      </footer>
    </div>
  );
};

export default Dashboard;
