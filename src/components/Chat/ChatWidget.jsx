/**
 * Protected ChatWidget component for the Better Auth integration.
 * Only allows access to authenticated users.
 */
import React, { useState, useEffect } from 'react';
import { auth } from '../../auth/better-auth-config';

const ChatWidget = () => {
  const [isAuthenticated, setIsAuthenticated] = useState(false);
  const [checkingAuth, setCheckingAuth] = useState(true);
  const [showChat, setShowChat] = useState(false);

  useEffect(() => {
    const checkAuth = async () => {
      try {
        const session = await auth.getSession();
        setIsAuthenticated(!!session);
      } catch (error) {
        console.error('Error checking authentication:', error);
        setIsAuthenticated(false);
      } finally {
        setCheckingAuth(false);
      }
    };

    checkAuth();
  }, []);

  const handleLogin = async () => {
    try {
      // Redirect to login page or open login modal
      window.location.href = '/login'; // or however you handle login routing
    } catch (error) {
      console.error('Error during login:', error);
    }
  };

  if (checkingAuth) {
    return (
      <div className="fixed bottom-5 right-5">
        <div className="bg-gray-200 border-2 border-dashed rounded-xl w-16 h-16" />
      </div>
    );
  }

  if (!isAuthenticated) {
    return (
      <div className="fixed bottom-5 right-5">
        <button
          onClick={handleLogin}
          className="bg-blue-600 text-white p-3 rounded-full shadow-lg hover:bg-blue-700 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:ring-offset-2"
          title="Login to access chat"
        >
          <svg xmlns="http://www.w3.org/2000/svg" className="h-6 w-6" fill="none" viewBox="0 0 24 24" stroke="currentColor">
            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M8 10h.01M12 10h.01M16 10h.01M9 16H5a2 2 0 01-2-2V6a2 2 0 012-2h14a2 2 0 012 2v8a2 2 0 01-2 2h-5l-5 5v-5z" />
          </svg>
        </button>
      </div>
    );
  }

  // If authenticated, render the actual chat widget
  // This would be integrated with the existing chatbot functionality
  return (
    <div className="fixed bottom-5 right-5">
      <button
        onClick={() => setShowChat(!showChat)}
        className="bg-blue-600 text-white p-3 rounded-full shadow-lg hover:bg-blue-700 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:ring-offset-2"
      >
        <svg xmlns="http://www.w3.org/2000/svg" className="h-6 w-6" fill="none" viewBox="0 0 24 24" stroke="currentColor">
          <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M8 10h.01M12 10h.01M16 10h.01M9 16H5a2 2 0 01-2-2V6a2 2 0 012-2h14a2 2 0 012 2v8a2 2 0 01-2 2h-5l-5 5v-5z" />
        </svg>
      </button>

      {showChat && (
        <div className="absolute bottom-16 right-0 w-80 h-96 bg-white rounded-lg shadow-xl flex flex-col z-10">
          <div className="bg-blue-600 text-white p-3 rounded-t-lg flex justify-between items-center">
            <h3 className="font-bold">Chat with AI</h3>
            <button
              onClick={() => setShowChat(false)}
              className="text-white hover:text-gray-200"
            >
              ✕
            </button>
          </div>

          {/* Chat messages container - would be connected to actual chat functionality */}
          <div className="flex-1 p-4 overflow-y-auto bg-gray-50">
            <div className="space-y-3">
              <div className="bg-blue-100 text-gray-800 p-3 rounded-lg max-w-xs">
                Hello! I'm your AI assistant. How can I help you with Physical AI & Humanoid Robotics today?
              </div>
            </div>
          </div>

          {/* Input area - would be connected to actual chat functionality */}
          <div className="p-3 border-t border-gray-200">
            <div className="flex">
              <input
                type="text"
                placeholder="Type your message..."
                className="flex-1 border border-gray-300 rounded-l-md px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500"
              />
              <button className="bg-blue-600 text-white px-4 py-2 rounded-r-md hover:bg-blue-700">
                Send
              </button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};

export default ChatWidget;