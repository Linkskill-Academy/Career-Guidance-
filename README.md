import React, { useState } from 'react';
import { Compass, ArrowRight, ArrowLeft, CheckCircle, Briefcase, Target, TrendingUp, BookOpen } from 'lucide-react';

export default function CareerCompass() {
  const [step, setStep] = useState(0);
  const [loading, setLoading] = useState(false);
  const [results, setResults] = useState(null);
  
  const [profile, setProfile] = useState({
    education: '',
    stream: '',
    likedSubjects: [],
    dislikedSubjects: []
  });
  
  const [interests, setInterests] = useState([]);
  
  const [skills, setSkills] = useState({
    logical: 3,
    creativity: 3,
    communication: 3,
    analytical: 3,
    execution: 3,
    leadership: 3,
    learning: 3
  });
  
  const [workPrefs, setWorkPrefs] = useState({
    orgType: [],
    environment: '',
    routine: '',
    risk: ''
  });

  const educationLevels = ['12th Grade', 'Diploma', 'Undergraduate', 'Graduate', 'Postgraduate'];
  const streams = ['Science', 'Commerce', 'Arts/Humanities', 'Engineering', 'Medical', 'Management', 'Other'];
  const subjects = ['Mathematics', 'Physics', 'Chemistry', 'Biology', 'Computer Science', 'Economics', 'Accounting', 'History', 'Literature', 'Psychology', 'Statistics', 'Marketing', 'Finance'];
  
  const interestOptions = ['Technology', 'Problem Solving', 'Teaching', 'Design', 'Communication', 'Data & Numbers', 'Business & Sales', 'Research', 'People Management', 'Hands-on Work'];
  
  const skillLabels = {
    logical: 'Logical Thinking',
    creativity: 'Creativity',
    communication: 'Communication',
    analytical: 'Analytical Ability',
    execution: 'Execution Speed',
    leadership: 'Leadership Tendency',
    learning: 'Learning Speed'
  };

  const toggleInterest = (interest) => {
    if (interests.includes(interest)) {
      setInterests(interests.filter(i => i !== interest));
    } else {
      setInterests([...interests, interest]);
    }
  };

  const toggleSubject = (subject, type) => {
    const key = type === 'liked' ? 'likedSubjects' : 'dislikedSubjects';
    const current = profile[key];
    
    if (current.includes(subject)) {
      setProfile({ ...profile, [key]: current.filter(s => s !== subject) });
    } else {
      setProfile({ ...profile, [key]: [...current, subject] });
    }
  };

  const toggleWorkPref = (value, key) => {
    if (key === 'orgType') {
      const current = workPrefs.orgType;
      if (current.includes(value)) {
        setWorkPrefs({ ...workPrefs, orgType: current.filter(v => v !== value) });
      } else {
        setWorkPrefs({ ...workPrefs, orgType: [...current, value] });
      }
    } else {
      setWorkPrefs({ ...workPrefs, [key]: value });
    }
  };

  const canProceed = () => {
    switch(step) {
      case 1:
        return profile.education && profile.stream && profile.likedSubjects.length > 0;
      case 2:
        return interests.length >= 5 && interests.length <= 7;
      case 3:
        return true;
      case 4:
        return workPrefs.orgType.length > 0 && workPrefs.environment && workPrefs.routine && workPrefs.risk;
      default:
        return true;
    }
  };

  const generateCareerMap = async () => {
    setLoading(true);
    
    const prompt = `You are a career counselor for Indian college students. Based on the following student profile, provide realistic career guidance.

STUDENT PROFILE:
- Education: ${profile.education}
- Stream: ${profile.stream}
- Liked Subjects: ${profile.likedSubjects.join(', ')}
- Disliked Subjects: ${profile.dislikedSubjects.join(', ')}
- Interests: ${interests.join(', ')}
- Skill Ratings (1-5 scale):
  ${Object.entries(skills).map(([k, v]) => `${skillLabels[k]}: ${v}`).join('\n  ')}
- Work Preferences:
  Organization Type: ${workPrefs.orgType.join(', ')}
  Environment: ${workPrefs.environment}
  Routine: ${workPrefs.routine}
  Risk Tolerance: ${workPrefs.risk}

Provide career guidance in the following JSON format (respond ONLY with valid JSON, no preamble):
{
  "industries": ["Industry 1", "Industry 2", "Industry 3"],
  "jobRoles": [
    {"title": "Job Title 1", "description": "Brief description"},
    {"title": "Job Title 2", "description": "Brief description"},
    {"title": "Job Title 3", "description": "Brief description"},
    {"title": "Job Title 4", "description": "Brief description"},
    {"title": "Job Title 5", "description": "Brief description"}
  ],
  "searchKeywords": ["Keyword 1", "Keyword 2", "Keyword 3", "Keyword 4", "Keyword 5"],
  "missingSkills": ["Skill 1", "Skill 2", "Skill 3"],
  "ninetyDayPlan": "Concise 90-day focus recommendation in 2-3 sentences"
}`;

    try {
      const response = await fetch("https://api.anthropic.com/v1/messages", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          model: "claude-sonnet-4-20250514",
          max_tokens: 1000,
          messages: [{ role: "user", content: prompt }],
        })
      });

      const data = await response.json();
      const text = data.content.find(c => c.type === "text")?.text || "";
      const cleanText = text.replace(/```json|```/g, "").trim();
      const parsed = JSON.parse(cleanText);
      
      setResults(parsed);
      setStep(5);
    } catch (error) {
      console.error("Error generating career map:", error);
      alert("Failed to generate career map. Please try again.");
    } finally {
      setLoading(false);
    }
  };

  const reset = () => {
    setStep(0);
    setResults(null);
    setProfile({ education: '', stream: '', likedSubjects: [], dislikedSubjects: [] });
    setInterests([]);
    setSkills({ logical: 3, creativity: 3, communication: 3, analytical: 3, execution: 3, leadership: 3, learning: 3 });
    setWorkPrefs({ orgType: [], environment: '', routine: '', risk: '' });
  };

  return (
    <div className="min-h-screen bg-gray-50">
      {/* Header */}
      <header className="bg-white border-b border-gray-200">
        <div className="max-w-4xl mx-auto px-6 py-4 flex items-center justify-between">
          <div className="flex items-center gap-2">
            <Compass className="w-6 h-6 text-blue-600" />
            <span className="text-xl font-semibold text-gray-900">Career Compass</span>
          </div>
          {step > 0 && step < 5 && (
            <div className="flex items-center gap-2 text-sm text-gray-600">
              <span>Step {step} of 4</span>
              <div className="w-32 h-2 bg-gray-200 rounded-full overflow-hidden">
                <div 
                  className="h-full bg-blue-600 transition-all duration-300"
                  style={{ width: `${(step / 4) * 100}%` }}
                />
              </div>
            </div>
          )}
        </div>
      </header>

      <main className="max-w-4xl mx-auto px-6 py-12">
        {/* Landing */}
        {step === 0 && (
          <div className="text-center max-w-2xl mx-auto">
            <div className="mb-8">
              <Compass className="w-20 h-20 text-blue-600 mx-auto mb-6" />
              <h1 className="text-4xl font-bold text-gray-900 mb-4">
                Find Careers That Fit You — Not Random Advice
              </h1>
              <p className="text-xl text-gray-600">
                Answer structured questions. Get industry & job role matches.
              </p>
            </div>
            
            <button
              onClick={() => setStep(1)}
              className="inline-flex items-center gap-2 bg-blue-600 text-white px-8 py-4 rounded-lg text-lg font-medium hover:bg-blue-700 transition-colors"
            >
              Start Career Mapping
              <ArrowRight className="w-5 h-5" />
            </button>
            
            <div className="mt-12 grid grid-cols-3 gap-6 text-left">
              <div className="bg-white p-6 rounded-lg border border-gray-200">
                <CheckCircle className="w-8 h-8 text-green-600 mb-3" />
                <h3 className="font-semibold text-gray-900 mb-2">Structured Process</h3>
                <p className="text-sm text-gray-600">Answer questions about your profile, interests, and preferences</p>
              </div>
              <div className="bg-white p-6 rounded-lg border border-gray-200">
                <Target className="w-8 h-8 text-blue-600 mb-3" />
                <h3 className="font-semibold text-gray-900 mb-2">AI-Powered Matching</h3>
                <p className="text-sm text-gray-600">Get personalized career paths based on your inputs</p>
              </div>
              <div className="bg-white p-6 rounded-lg border border-gray-200">
                <Briefcase className="w-8 h-8 text-purple-600 mb-3" />
                <h3 className="font-semibold text-gray-900 mb-2">Actionable Results</h3>
                <p className="text-sm text-gray-600">Receive job titles, skills, and a 90-day plan</p>
              </div>
            </div>
          </div>
        )}

        {/* Step 1: Student Profile */}
        {step === 1 && (
          <div className="bg-white rounded-lg border border-gray-200 p-8">
            <h2 className="text-2xl font-bold text-gray-900 mb-6">Student Profile</h2>
            
            <div className="space-y-6">
              <div>
                <label className="block text-sm font-medium text-gray-700 mb-2">Education Level</label>
                <select
                  value={profile.education}
                  onChange={(e) => setProfile({ ...profile, education: e.target.value })}
                  className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
                >
                  <option value="">Select education level</option>
                  {educationLevels.map(level => (
                    <option key={level} value={level}>{level}</option>
                  ))}
                </select>
              </div>

              <div>
                <label className="block text-sm font-medium text-gray-700 mb-2">Stream / Background</label>
                <select
                  value={profile.stream}
                  onChange={(e) => setProfile({ ...profile, stream: e.target.value })}
                  className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
                >
                  <option value="">Select stream</option>
                  {streams.map(stream => (
                    <option key={stream} value={stream}>{stream}</option>
                  ))}
                </select>
              </div>

              <div>
                <label className="block text-sm font-medium text-gray-700 mb-2">Subjects You Liked</label>
                <div className="grid grid-cols-3 gap-2">
                  {subjects.map(subject => (
                    <button
                      key={subject}
                      onClick={() => toggleSubject(subject, 'liked')}
                      className={`px-3 py-2 rounded-lg text-sm transition-colors ${
                        profile.likedSubjects.includes(subject)
                          ? 'bg-green-100 text-green-800 border-2 border-green-500'
                          : 'bg-gray-100 text-gray-700 border-2 border-transparent hover:bg-gray-200'
                      }`}
                    >
                      {subject}
                    </button>
                  ))}
                </div>
              </div>

              <div>
                <label className="block text-sm font-medium text-gray-700 mb-2">Subjects You Disliked (Optional)</label>
                <div className="grid grid-cols-3 gap-2">
                  {subjects.map(subject => (
                    <button
                      key={subject}
                      onClick={() => toggleSubject(subject, 'disliked')}
                      className={`px-3 py-2 rounded-lg text-sm transition-colors ${
                        profile.dislikedSubjects.includes(subject)
                          ? 'bg-red-100 text-red-800 border-2 border-red-500'
                          : 'bg-gray-100 text-gray-700 border-2 border-transparent hover:bg-gray-200'
                      }`}
                    >
                      {subject}
                    </button>
                  ))}
                </div>
              </div>
            </div>

            <div className="mt-8 flex justify-between">
              <button
                onClick={() => setStep(0)}
                className="inline-flex items-center gap-2 px-6 py-2 text-gray-700 hover:text-gray-900"
              >
                <ArrowLeft className="w-4 h-4" />
                Back
              </button>
              <button
                onClick={() => setStep(2)}
                disabled={!canProceed()}
                className="inline-flex items-center gap-2 bg-blue-600 text-white px-6 py-2 rounded-lg font-medium hover:bg-blue-700 disabled:bg-gray-300 disabled:cursor-not-allowed transition-colors"
              >
                Continue
                <ArrowRight className="w-4 h-4" />
              </button>
            </div>
          </div>
        )}

        {/* Step 2: Interest Selection */}
        {step === 2 && (
          <div className="bg-white rounded-lg border border-gray-200 p-8">
            <h2 className="text-2xl font-bold text-gray-900 mb-2">Select Your Interests</h2>
            <p className="text-gray-600 mb-6">Choose 5-7 areas that interest you the most</p>
            
            <div className="mb-4">
              <div className="flex justify-between items-center text-sm">
                <span className="text-gray-600">Selected: {interests.length}</span>
                <span className={`font-medium ${interests.length >= 5 && interests.length <= 7 ? 'text-green-600' : 'text-gray-400'}`}>
                  {interests.length >= 5 && interests.length <= 7 ? '✓ Ready' : 'Select 5-7'}
                </span>
              </div>
            </div>

            <div className="grid grid-cols-2 gap-4">
              {interestOptions.map(interest => (
                <button
                  key={interest}
                  onClick={() => toggleInterest(interest)}
                  className={`px-6 py-4 rounded-lg text-left transition-all ${
                    interests.includes(interest)
                      ? 'bg-blue-100 text-blue-900 border-2 border-blue-500 shadow-sm'
                      : 'bg-gray-50 text-gray-700 border-2 border-transparent hover:bg-gray-100'
                  }`}
                >
                  <span className="font-medium">{interest}</span>
                </button>
              ))}
            </div>

            <div className="mt-8 flex justify-between">
              <button
                onClick={() => setStep(1)}
                className="inline-flex items-center gap-2 px-6 py-2 text-gray-700 hover:text-gray-900"
              >
                <ArrowLeft className="w-4 h-4" />
                Back
              </button>
              <button
                onClick={() => setStep(3)}
                disabled={!canProceed()}
                className="inline-flex items-center gap-2 bg-blue-600 text-white px-6 py-2 rounded-lg font-medium hover:bg-blue-700 disabled:bg-gray-300 disabled:cursor-not-allowed transition-colors"
              >
                Continue
                <ArrowRight className="w-4 h-4" />
              </button>
            </div>
          </div>
        )}

        {/* Step 3: Skill Inclination */}
        {step === 3 && (
          <div className="bg-white rounded-lg border border-gray-200 p-8">
            <h2 className="text-2xl font-bold text-gray-900 mb-2">Rate Your Skills</h2>
            <p className="text-gray-600 mb-6">Rate yourself on a scale of 1-5 (1 = Weak, 5 = Strong)</p>
            
            <div className="space-y-6">
              {Object.entries(skillLabels).map(([key, label]) => (
                <div key={key}>
                  <div className="flex justify-between items-center mb-2">
                    <label className="text-sm font-medium text-gray-700">{label}</label>
                    <span className="text-lg font-semibold text-blue-600">{skills[key]}</span>
                  </div>
                  <input
                    type="range"
                    min="1"
                    max="5"
                    value={skills[key]}
                    onChange={(e) => setSkills({ ...skills, [key]: parseInt(e.target.value) })}
                    className="w-full h-2 bg-gray-200 rounded-lg appearance-none cursor-pointer"
                    style={{
                      background: `linear-gradient(to right, #2563eb 0%, #2563eb ${((skills[key] - 1) / 4) * 100}%, #e5e7eb ${((skills[key] - 1) / 4) * 100}%, #e5e7eb 100%)`
                    }}
                  />
                  <div className="flex justify-between text-xs text-gray-400 mt-1">
                    <span>1</span>
                    <span>2</span>
                    <span>3</span>
                    <span>4</span>
                    <span>5</span>
                  </div>
                </div>
              ))}
            </div>

            <div className="mt-8 flex justify-between">
              <button
                onClick={() => setStep(2)}
                className="inline-flex items-center gap-2 px-6 py-2 text-gray-700 hover:text-gray-900"
              >
                <ArrowLeft className="w-4 h-4" />
                Back
              </button>
              <button
                onClick={() => setStep(4)}
                className="inline-flex items-center gap-2 bg-blue-600 text-white px-6 py-2 rounded-lg font-medium hover:bg-blue-700 transition-colors"
              >
                Continue
                <ArrowRight className="w-4 h-4" />
              </button>
            </div>
          </div>
        )}

        {/* Step 4: Work Preferences */}
        {step === 4 && (
          <div className="bg-white rounded-lg border border-gray-200 p-8">
            <h2 className="text-2xl font-bold text-gray-900 mb-6">Work Preferences</h2>
            
            <div className="space-y-8">
              <div>
                <label className="block text-sm font-medium text-gray-700 mb-3">Organization Type (Select all that interest you)</label>
                <div className="grid grid-cols-2 gap-3">
                  {['Startup', 'Corporate', 'Government', 'Freelance'].map(type => (
                    <button
                      key={type}
                      onClick={() => toggleWorkPref(type, 'orgType')}
                      className={`px-4 py-3 rounded-lg text-sm font-medium transition-colors ${
                        workPrefs.orgType.includes(type)
                          ? 'bg-blue-100 text-blue-900 border-2 border-blue-500'
                          : 'bg-gray-50 text-gray-700 border-2 border-transparent hover:bg-gray-100'
                      }`}
                    >
                      {type}
                    </button>
                  ))}
                </div>
              </div>

              <div>
                <label className="block text-sm font-medium text-gray-700 mb-3">Work Environment</label>
                <div className="grid grid-cols-3 gap-3">
                  {['Indoor', 'Outdoor', 'Hybrid'].map(env => (
                    <button
                      key={env}
                      onClick={() => toggleWorkPref(env, 'environment')}
                      className={`px-4 py-3 rounded-lg text-sm font-medium transition-colors ${
                        workPrefs.environment === env
                          ? 'bg-blue-100 text-blue-900 border-2 border-blue-500'
                          : 'bg-gray-50 text-gray-700 border-2 border-transparent hover:bg-gray-100'
                      }`}
                    >
                      {env}
                    </button>
                  ))}
                </div>
              </div>

              <div>
                <label className="block text-sm font-medium text-gray-700 mb-3">Work Schedule</label>
                <div className="grid grid-cols-2 gap-3">
                  {['Fixed Routine', 'Flexible Work'].map(routine => (
                    <button
                      key={routine}
                      onClick={() => toggleWorkPref(routine, 'routine')}
                      className={`px-4 py-3 rounded-lg text-sm font-medium transition-colors ${
                        workPrefs.routine === routine
                          ? 'bg-blue-100 text-blue-900 border-2 border-blue-500'
                          : 'bg-gray-50 text-gray-700 border-2 border-transparent hover:bg-gray-100'
                      }`}
                    >
                      {routine}
                    </button>
                  ))}
                </div>
              </div>

              <div>
                <label className="block text-sm font-medium text-gray-700 mb-3">Risk Preference</label>
                <div className="grid grid-cols-3 gap-3">
                  {['Low', 'Medium', 'High'].map(risk => (
                    <button
                      key={risk}
                      onClick={() => toggleWorkPref(risk, 'risk')}
                      className={`px-4 py-3 rounded-lg text-sm font-medium transition-colors ${
                        workPrefs.risk === risk
                          ? 'bg-blue-100 text-blue-900 border-2 border-blue-500'
                          : 'bg-gray-50 text-gray-700 border-2 border-transparent hover:bg-gray-100'
                      }`}
                    >
                      {risk}
                    </button>
                  ))}
                </div>
              </div>
            </div>

            <div className="mt-8 flex justify-between">
              <button
                onClick={() => setStep(3)}
                className="inline-flex items-center gap-2 px-6 py-2 text-gray-700 hover:text-gray-900"
              >
                <ArrowLeft className="w-4 h-4" />
                Back
              </button>
              <button
                onClick={generateCareerMap}
                disabled={!canProceed() || loading}
                className="inline-flex items-center gap-2 bg-blue-600 text-white px-6 py-2 rounded-lg font-medium hover:bg-blue-700 disabled:bg-gray-300 disabled:cursor-not-allowed transition-colors"
              >
                {loading ? 'Generating...' : 'Generate Career Map'}
                <Target className="w-4 h-4" />
              </button>
            </div>
          </div>
        )}

        {/* Step 5: Results */}
        {step === 5 && results && (
          <div className="space-y-6">
            <div className="bg-white rounded-lg border border-gray-200 p-8">
              <div className="flex items-center gap-3 mb-6">
                <CheckCircle className="w-8 h-8 text-green-600" />
                <h2 className="text-2xl font-bold text-gray-900">Your Career Map</h2>
              </div>

              {/* Industries */}
              <div className="mb-8">
                <div className="flex items-center gap-2 mb-4">
                  <Briefcase className="w-5 h-5 text-blue-600" />
                  <h3 className="text-lg font-semibold text-gray-900">Top Industries for You</h3>
                </div>
                <div className="grid grid-cols-3 gap-3">
                  {results.industries.map((industry, idx) => (
                    <div key={idx} className="bg-blue-50 border border-blue-200 rounded-lg p-4">
                      <span className="font-medium text-blue-900">{industry}</span>
                    </div>
                  ))}
                </div>
              </div>

              {/* Job Roles */}
              <div className="mb-8">
                <div className="flex items-center gap-2 mb-4">
                  <Target className="w-5 h-5 text-purple-600" />
                  <h3 className="text-lg font-semibold text-gray-900">Entry-Level Job Roles</h3>
                </div>
                <div className="space-y-3">
                  {results.jobRoles.map((role, idx) => (
                    <div key={idx} className="bg-purple-50 border border-purple-200 rounded-lg p-4">
                      <h4 className="font-semibold text-purple-900 mb-1">{role.title}</h4>
                      <p className="text-sm text-purple-700">{role.description}</p>
                    </div>
                  ))}
                </div>
              </div>

              {/* Search Keywords */}
              <div className="mb-8">
                <div className="flex items-center gap-2 mb-4">
                  <TrendingUp className="w-5 h-5 text-green-600" />
                  <h3 className="text-lg font-semibold text-gray-900">Job Portal Search Keywords</h3>
                </div>
                <div className="flex flex-wrap gap-2">
                  {results.searchKeywords.map((keyword, idx) => (
                    <span key={idx} className="bg-green-100 text-green-800 px-4 py-2 rounded-full text-sm font-medium">
                      {keyword}
                    </span>
                  ))}
                </div>
              </div>

              {/* Missing Skills */}
              <div className="mb-8">
                <div className="flex items-center gap-2 mb-4">
                  <BookOpen className="w-5 h-5 text-orange-600" />
                  <h3 className="text-lg font-semibold text-gray-900">Skills to Build</h3>
                </div>
                <div className="flex flex-wrap gap-2">
                  {results.missingSkills.map((skill, idx) => (
                    <span key={idx} className="bg-orange-100 text-orange-800 px-4 py-2 rounded-full text-sm font-medium">
                      {skill}
                    </span>
                  ))}
                </div>
              </div>

              {/* 90-Day Plan */}
              <div className="bg-gradient-to-r from-blue-50 to-purple-50 border border-blue-200 rounded-lg p-6">
                <h3 className="text-lg font-semibold text-gray-900 mb-3">Your 90-Day Focus Plan</h3>
                <p className="text-gray-700 leading-relaxed">{results.ninetyDayPlan}</p>
              </div>
            </div>

            <div className="flex justify-center">
              <button
                onClick={reset}
                className="bg-gray-600 text-white px-8 py-3 rounded-lg font-medium hover:bg-gray-700 transition-colors"
              >
                Start New Career Mapping
              </button>
            </div>
          </div>
        )}
      </main>

      {/* Footer */}
      <footer className="bg-white border-t border-gray-200 mt-12">
        <div className="max-w-4xl mx-auto px-6 py-6 text-center text-sm text-gray-600">
          <p>Career Compass - AI-Powered Career Mapping for Students</p>
          <p className="mt-1">Built with React & Claude AI</p>
        </div>
      </footer>
    </div>
  );
}
