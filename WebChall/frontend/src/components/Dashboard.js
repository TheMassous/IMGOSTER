import React, { useState, useEffect } from 'react';
import axios from 'axios';
import './Dashboard.css';

function Dashboard({ user, onLogout }) {
  const [advice, setAdvice] = useState(null);
  const [summary, setSummary] = useState('');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const [view, setView] = useState('current'); // 'current', 'calendar', 'history'
  const [calendarData, setCalendarData] = useState(null);
  const [adviceHistory, setAdviceHistory] = useState([]);
  const [daysAnalyzed, setDaysAnalyzed] = useState(null);

  useEffect(() => {
    // Load calendar data on mount
    loadCalendarData();
  }, []);

  const loadCalendarData = async () => {
    try {
      const response = await axios.post('/api/advice-calendar', {
        email: user.email
      });
      if (response.data.success) {
        setCalendarData(response.data);
      }
    } catch (err) {
      console.error('Failed to load calendar data');
    }
  };

  const loadAdviceHistory = async () => {
    try {
      const response = await axios.post('/api/advice-history', {
        email: user.email
      });
      if (response.data.success) {
        setAdviceHistory(response.data.history);
      }
    } catch (err) {
      console.error('Failed to load advice history');
    }
  };

  const loadAdvice = async () => {
    setLoading(true);
    setError('');
    setDaysAnalyzed(null);

    try {
      const response = await axios.post('/api/generate-advice', {
        conversation: [], // Uses default example conversation
        email: user.email
      });

      if (response.data.success) {
        setSummary(response.data.summary);
        setAdvice(response.data.advice);
        await loadCalendarData();
      }
    } catch (err) {
      setError('Failed to generate advice. Please try again.');
    } finally {
      setLoading(false);
    }
  };

  const generateFromRecentData = async () => {
    setLoading(true);
    setError('');

    try {
      const response = await axios.post('/api/generate-advice-from-recent', {
        email: user.email
      });

      if (response.data.success) {
        setSummary(response.data.summary);
        setAdvice(response.data.advice);
        setDaysAnalyzed(response.data.days_analyzed);
        setView('current');
        await loadCalendarData();
      }
    } catch (err) {
      setError('Failed to generate advice from recent data. Please try again.');
    } finally {
      setLoading(false);
    }
  };

  const formatDate = (dateString) => {
    const date = new Date(dateString);
    return date.toLocaleDateString('en-US', { 
      year: 'numeric', 
      month: 'short', 
      day: 'numeric',
      hour: '2-digit',
      minute: '2-digit'
    });
  };

  const handleViewChange = (newView) => {
    setView(newView);
    if (newView === 'history') {
      loadAdviceHistory();
    }
  };

  return (
    <div className="dashboard-container">
      <div className="dashboard-header">
        <div>
          <h1>Welcome, {user.name}</h1>
          <p className="user-email">{user.email}</p>
        </div>
        <button onClick={onLogout} className="logout-btn">Logout</button>
      </div>

      <div className="nav-tabs">
        <button 
          className={`tab-btn ${view === 'current' ? 'active' : ''}`}
          onClick={() => handleViewChange('current')}
        >
          Current Advice
        </button>
        <button 
          className={`tab-btn ${view === 'calendar' ? 'active' : ''}`}
          onClick={() => handleViewChange('calendar')}
        >
          📅 Schedule
        </button>
        <button 
          className={`tab-btn ${view === 'history' ? 'active' : ''}`}
          onClick={() => handleViewChange('history')}
        >
          📚 History
        </button>
      </div>

      <div className="dashboard-content">
        {view === 'current' && (
          <>
            {loading ? (
              <div className="loading">
                <div className="spinner"></div>
                <p>Generating personalized advice...</p>
              </div>
            ) : error ? (
              <div className="error-box">
                <p>{error}</p>
                <button onClick={loadAdvice} className="retry-btn">Try Again</button>
              </div>
            ) : advice ? (
              <>
                {daysAnalyzed && (
                  <div className="info-banner">
                    ✨ Generated from {daysAnalyzed} days of collected child interactions
                  </div>
                )}

                <div className="advice-card main-advice">
                  <h2>Personalized Parenting Advice</h2>
                  <div className="advice-content">
                    {advice.split('\n').map((line, index) => (
                      line.trim() && <p key={index}>{line}</p>
                    ))}
                  </div>
                </div>

                <div className="action-buttons">
                  <button onClick={generateFromRecentData} className="action-btn primary">
                    📊 Generate from Last 3 Days
                  </button>
                </div>
              </>
            ) : (
              <div className="welcome-message">
                <h2>👋 Welcome to Parent Support AI</h2>
                <p>Click below to generate personalized parenting advice</p>
                <div className="action-buttons">
                  <button onClick={generateFromRecentData} className="action-btn primary">
                    📊 Generate from Last 3 Days
                  </button>
                </div>
              </div>
            )}
          </>
        )}

        {view === 'calendar' && calendarData && (
          <div className="calendar-view">
            <div className="advice-card">
              <h2>📅 Advice Schedule</h2>
              <p className="schedule-info">
                Automated advice generation every <strong>{calendarData.schedule_interval_days} days</strong> based on collected child interactions
              </p>
            </div>

            {calendarData.past_advice.length > 0 && (
              <div className="advice-card">
                <h3>Recent Advice Sessions</h3>
                <div className="timeline">
                  {calendarData.past_advice.slice().reverse().map((item, index) => (
                    <div key={index} className="timeline-item past">
                      <div className="timeline-marker">✓</div>
                      <div className="timeline-content">
                        <div className="timeline-date">{formatDate(item.date)}</div>
                        <div className="timeline-type">{item.type === 'scheduled' ? '🤖 Auto-generated' : '👤 Manual'}</div>
                      </div>
                    </div>
                  ))}
                </div>
              </div>
            )}

            <div className="advice-card">
              <h3>Upcoming Sessions</h3>
              <div className="timeline">
                {calendarData.upcoming_sessions.map((item, index) => (
                  <div key={index} className="timeline-item upcoming">
                    <div className="timeline-marker">📅</div>
                    <div className="timeline-content">
                      <div className="timeline-date">{formatDate(item.date)}</div>
                      <div className="timeline-type">Scheduled Auto-Generation</div>
                      <div className="timeline-note">Based on 3-day collected data</div>
                    </div>
                  </div>
                ))}
              </div>
            </div>
          </div>
        )}

        {view === 'history' && (
          <div className="history-view">
            <div className="advice-card">
              <h2>📚 Advice History</h2>
              <p>View all past parenting advice sessions</p>
            </div>

            {adviceHistory.length === 0 ? (
              <div className="empty-state">
                <p>No advice history yet. Generate your first advice to get started!</p>
              </div>
            ) : (
              <div className="history-list">
                {adviceHistory.slice().reverse().map((item, index) => (
                  <div key={index} className="history-item">
                    <div className="history-header">
                      <span className="history-date">{formatDate(item.date)}</span>
                      <span className={`history-badge ${item.type}`}>
                        {item.type === 'scheduled' ? '🤖 Auto' : '👤 Manual'}
                      </span>
                    </div>
                    <div className="history-summary">
                      <strong>Summary:</strong> {item.summary}
                    </div>
                    <div className="history-advice">
                      <strong>Advice:</strong>
                      <div className="advice-text">{item.advice}</div>
                    </div>
                  </div>
                ))}
              </div>
            )}
          </div>
        )}
      </div>
    </div>
  );
}

export default Dashboard;
