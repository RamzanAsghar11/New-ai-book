import React from 'react';
import ChatWidgetModule from './ChatWidgetModule';

// Default wrapper for the site
const Root = ({ children }: { children: React.ReactNode }) => {
  return (
    <>
      {children}
      <ChatWidgetModule />
    </>
  );
};

export default Root;