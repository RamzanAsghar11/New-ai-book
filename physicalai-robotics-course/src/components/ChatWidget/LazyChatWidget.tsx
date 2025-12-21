import React, { useState, useEffect } from 'react';

const LazyChatWidget: React.FC = () => {
  const [isChatLoaded, setIsChatLoaded] = useState(false);
  const [ChatWidget, setChatWidget] = useState<React.ComponentType | null>(null);

  const loadChatWidget = async () => {
    if (!isChatLoaded) {
      // Dynamically import the ChatWidget component only when needed
      const { default: ChatWidgetModule } = await import('./ChatWidget');
      setChatWidget(() => ChatWidgetModule);
      setIsChatLoaded(true);
    }
  };

  // Load the chat widget when the component mounts (or you could load on demand)
  useEffect(() => {
    // Optionally, you could load only when user interacts with the page
    // For now, loading after a short delay to avoid blocking initial page load
    const timer = setTimeout(() => {
      loadChatWidget();
    }, 1000); // Load after 1 second to not block initial page rendering

    return () => clearTimeout(timer);
  }, []);

  if (ChatWidget) {
    return <ChatWidget />;
  }

  // If not loaded yet, we still need to show the button to trigger loading
  // Let's create a minimal button that triggers loading when clicked
  return (
    <button
      className="chat-widget-button"
      onClick={loadChatWidget}
      aria-label="Open chat"
      style={{
        position: 'fixed',
        bottom: '20px',
        right: '20px',
        width: '60px',
        height: '60px',
        borderRadius: '50%',
        backgroundColor: '#2563eb',
        color: 'white',
        border: 'none',
        cursor: 'pointer',
        boxShadow: '0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -1px rgba(0, 0, 0, 0.06)',
        display: 'flex',
        alignItems: 'center',
        justifyContent: 'center',
        zIndex: 1000,
        fontSize: '24px',
        transition: 'all 0.3s ease'
      }}
    >
      <svg
        xmlns="http://www.w3.org/2000/svg"
        width="24"
        height="24"
        viewBox="0 0 24 24"
        fill="none"
        stroke="currentColor"
        strokeWidth="2"
        strokeLinecap="round"
        strokeLinejoin="round"
      >
        <path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"></path>
      </svg>
    </button>
  );
};

export default LazyChatWidget;