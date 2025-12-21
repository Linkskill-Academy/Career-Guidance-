const { useState } = React;
const { Compass, ArrowRight, ArrowLeft, CheckCircle, Briefcase, Target, TrendingUp, BookOpen } = lucide;

function CareerCompass() {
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

  return React.createElement('div', { className: "min-h-screen bg-gray-50" },
    React.createElement('header', { className: "bg-white border-b border-gray-200" },
      React.createElement('div', { className: "max-w-4xl mx-auto px-6 py-4 flex items-center justify-between" },
        React.createElement('div', { className: "flex items-center gap-2" },
          React.createElement(Compass, { className: "w-6 h-6 text-blue-600" }),
          React.createElement('span', { className: "text-xl font-semibold text-gray-900" }, 'Career Compass')
        ),
        step > 0 && step < 5 && React.createElement('div', { className: "flex items-center gap-2 text-sm text-gray-600" },
          React.createElement('span', null, `Step ${step} of 4`),
          React.createElement('div', { className: "w-32 h-2 bg-gray-200 rounded-full overflow-hidden" },
            React.createElement('div', { 
              className: "h-full bg-blue-600 transition-all duration-300",
              style: { width: `${(step / 4) * 100}%` }
            })
          )
        )
      )
    ),
    
    React.createElement('main', { className: "max-w-4xl mx-auto px-6 py-12" },
      step === 0 && React.createElement('div', { className: "text-center max-w-2xl mx-auto" },
        React.createElement('div', { className: "mb-8" },
          React.createElement(Compass, { className: "w-20 h-20 text-blue-600 mx-auto mb-6" }),
          React.createElement('h1', { className: "text-4xl font-bold text-gray-900 mb-4" },
            'Find Careers That Fit You — Not Random Advice'
          ),
          React.createElement('p', { className: "text-xl text-gray-600" },
            'Answer structured questions. Get industry & job role matches.'
          )
        ),
        React.createElement('button', {
          onClick: () => setStep(1),
          className: "inline-flex items-center gap-2 bg-blue-600 text-white px-8 py-4 rounded-lg text-lg font-medium hover:bg-blue-700 transition-colors"
        },
          'Start Career Mapping',
          React.createElement(ArrowRight, { className: "w-5 h-5" })
        ),
        React.createElement('div', { className: "mt-12 grid grid-cols-3 gap-6 text-left" },
          React.createElement('div', { className: "bg-white p-6 rounded-lg border border-gray-200" },
            React.createElement(CheckCircle, { className: "w-8 h-8 text-green-600 mb-3" }),
            React.createElement('h3', { className: "font-semibold text-gray-900 mb-2" }, 'Structured Process'),
            React.createElement('p', { className: "text-sm text-gray-600" }, 'Answer questions about your profile, interests, and preferences')
          ),
          React.createElement('div', { className: "bg-white p-6 rounded-lg border border-gray-200" },
            React.createElement(Target, { className: "w-8 h-8 text-blue-600 mb-3" }),
            React.createElement('h3', { className: "font-semibold text-gray-900 mb-2" }, 'AI-Powered Matching'),
            React.createElement('p', { className: "text-sm text-gray-600" }, 'Get personalized career paths based on your inputs')
          ),
          React.createElement('div', { className: "bg-white p-6 rounded-lg border border-gray-200" },
            React.createElement(Briefcase, { className: "w-8 h-8 text-purple-600 mb-3" }),
            React.createElement('h3', { className: "font-semibold text-gray-900 mb-2" }, 'Actionable Results'),
            React.createElement('p', { className: "text-sm text-gray-600" }, 'Receive job titles, skills, and a 90-day plan')
          )
        )
      )
    ),
    
    React.createElement('footer', { className: "bg-white border-t border-gray-200 mt-12" },
      React.createElement('div', { className: "max-w-4xl mx-auto px-6 py-6 text-center text-sm text-gray-600" },
        React.createElement('p', null, 'Career Compass - AI-Powered Career Mapping for Students'),
        React.createElement('p', { className: "mt-1" }, 'Built with React & Claude AI')
      )
    )
  );
}

// Add lucide icons
const script = document.createElement('script');
script.src = 'https://unpkg.com/lucide@latest';
document.head.appendChild(script);

script.onload = () => {
  lucide.createIcons();
  ReactDOM.render(React.createElement(CareerCompass), document.getElementById('root'));
};