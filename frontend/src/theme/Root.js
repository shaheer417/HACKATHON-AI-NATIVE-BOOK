import React from 'react';
import RAGChatbot from './RAGChatbot';

// Default implementation, that you can customize
export default function Root({children}) {
  return (
    <>
      {children}
      <RAGChatbot />
    </>
  );
}
